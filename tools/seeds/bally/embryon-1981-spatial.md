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

{{PAGES}}

The first machine's four underside pictures and three pictures from above are of one board. The second and third machine
are different boards, so where they appear a position rests on more than one machine. The photographs from Pinside are in
`by-machine/bally.embryon.1981/pinside` (manifest SHA-256 `30709d1b951270bc2b1c3486d4e6fee7461cd3f0aa0ac17fbe63283e595c7eec`);
the third machine's picture is IPDB's.

The eight `screw-` controls of the two pictures from above are drilled holes that a program measured as the middle of a
dark spot, so that the controls reach the edges of the board.

## What the photographs do not surround

A fit is safest inside its controls. For these openings no photograph has controls all around the point:
{{SCAN_ONLY}}. They are clear openings on the scan itself, which is what gives their position; the photographs confirm
only that the part is there, at the distances in the last table.

`gi-22` is a clear round opening on the scan as well and needs no fit. The controls do not surround it either, but its photographs
pass the test below too. `outhole-switch` hangs under the wood and shows in no opening of its own, so its position does rest on fits outside
their controls. The register accepts such a point only when photographs of two machines put it at the same place, and when each fit, made again
without its outermost controls on that side, predicts them within 0.020 over at least twice the point's distance beyond the controls:

{{EXTRAPOLATED}}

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

The older table gives its devices as objects and the newer one models 65 bulbs. {{NEAR}} points lie within {{NEAR_LARGEST}} of
the measured opening. The others:

{{TABLE}}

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

{{POSITIONS}}
