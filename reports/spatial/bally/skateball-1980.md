# Skateball (Bally 1980) spatial audit

Coverage: **author ready**. Promoted: photographs of real boards confirm or give every placement, and no used playfield device is unplaced.

The retained VPX table SHA-256 is `ddbcae8cdc87ccdd7305f02ad853bd039d4b6489b25bcd2b82c0c8e03e07fb02`; script `79336a53246582251087cd3a0892fe0e228737ea9e626813e2010bdcd65928c7`; extraction manifest `974f9fa675b77a99956f9d048cf5e426abbbef56bf13590cfc03043de98bbc0b` (806 files, 30137552 bytes). The machine definition is `18438bd6f3d0b2bfddfb7ec90c08807915761bf53aacec16414b49ede69e2905` and spatial seed `2e11de47e49c6b49281b07abb3b4e346fb54416a9d51626498de4d3f9ce64304`.

VPX player view: x = raw_x / 952, y = raw_y / 1974, rounded to six decimals. Wall points use the arithmetic mean of all drag points; reset-coil points use the arithmetic mean of raw target centers. These are the retained table's own points. skateball-1980-photo-register.json and skateball-1980-cameras.json confirm them on photographs of real boards or replace them with measured points.

The seed holds 38 raw object anchors with their file hashes and drag points where applicable, and every derivation of a table position. There are 135 placements: 135 validated. Every used device on the playfield has one.

## Photographs of the boards

`tools/seeds/bally/skateball-1980-photo-register.json` registers photographs of real boards to the openings of the table's own playfield picture, and `tools/bally_board_register.py` checks every position against them with a limit of 0.02. The photographs are original-a-top (84 controls, leave-one-out error at most 0.0121), original-a-under (36 controls, leave-one-out error at most 0.0078), original-b-under (52 controls, leave-one-out error at most 0.0105), rebuilt-top (51 controls, leave-one-out error at most 0.0066), reproduction-top (114 controls, leave-one-out error at most 0.0078), reproduction-under (107 controls, leave-one-out error at most 0.0079). They confirm 42 of the table's positions and give 92 that the table does not have or has wrong. A measured position is rounded to three decimals.

These positions lie outside the controls of a photograph and are accepted by the extrapolation rule of `docs/SPATIAL.md`:

- `gi.general-illumination.left-lanes-3`: reproduction-top: 0.0366 beyond its controls, 2 controls held out over 0.0772, worst error 0.0067; original-a-top: 0.0367 beyond its controls, 2 controls held out over 0.0801, worst error 0.0047; the two boards agree within 0.0011.
- `gi.general-illumination.left-side-4`: reproduction-top: 0.0096 beyond its controls, 5 controls held out over 0.0318, worst error 0.0062; original-a-top: 0.0096 beyond its controls, 5 controls held out over 0.032, worst error 0.0056; the two boards agree within 0.0013.
- `gi.general-illumination.rear-left-1`: reproduction-top: 0.0289 beyond its controls, 2 controls held out over 0.0813, worst error 0.0053; original-b-under: 0.0303 beyond its controls, 2 controls held out over 0.1591, worst error 0.0083; the two boards agree within 0.0018.
- `gi.general-illumination.rear-left-2`: reproduction-top: 0.0599 beyond its controls, 5 controls held out over 0.1412, worst error 0.0048; original-a-top: 0.0887 beyond its controls, 11 controls held out over 0.1852, worst error 0.008; the two boards agree within 0.0075.
- `gi.general-illumination.rear-right`: reproduction-top: 0.0509 beyond its controls, 9 controls held out over 0.11, worst error 0.005; original-a-top: 0.0561 beyond its controls, 7 controls held out over 0.148, worst error 0.0039; the two boards agree within 0.0103.
- `gi.general-illumination.right-side-1`: reproduction-top: 0.027 beyond its controls, 2 controls held out over 0.1266, worst error 0.0021; original-a-top: 0.027 beyond its controls, 2 controls held out over 0.1361, worst error 0.011; the two boards agree within 0.0027.
- `gi.general-illumination.right-side-2`: reproduction-top: 0.0063 beyond its controls, 2 controls held out over 0.0415, worst error 0.0017; original-a-top: 0.0055 beyond its controls, 2 controls held out over 0.0415, worst error 0.003; the two boards agree within 0.0047.
- `gi.general-illumination.right-side-7`: reproduction-top: 0.0237 beyond its controls, 3 controls held out over 0.0592, worst error 0.0035; original-a-top: 0.0242 beyond its controls, 3 controls held out over 0.0592, worst error 0.0043; the two boards agree within 0.0009.
- `lamp.43.position-1`: reproduction-top: 0.0371 beyond its controls, 13 controls held out over 0.116, worst error 0.0082; original-a-top: 0.0369 beyond its controls, 7 controls held out over 0.1121, worst error 0.0071; the two boards agree within 0.0011.
- `lamp.59.position-1`: reproduction-top: 0.0668 beyond its controls, 16 controls held out over 0.1417, worst error 0.009; original-a-top: 0.0668 beyond its controls, 13 controls held out over 0.1535, worst error 0.0081; the two boards agree within 0.0009.
- `lamp.9.position-1`: reproduction-top: 0.0268 beyond its controls, 2 controls held out over 0.055, worst error 0.0042; original-a-top: 0.0341 beyond its controls, 3 controls held out over 0.0813, worst error 0.0127; the two boards agree within 0.0034.
- `solenoid.7.position-1`: reproduction-top: 0.098 beyond its controls, 27 controls held out over 0.1997, worst error 0.0087; original-a-top: 0.0988 beyond its controls, 24 controls held out over 0.1997, worst error 0.0067; the two boards agree within 0.0011.
- `switch.34.position-1`: reproduction-top: 0.0469 beyond its controls, 9 controls held out over 0.1175, worst error 0.0038; original-a-top: 0.048 beyond its controls, 8 controls held out over 0.1175, worst error 0.0039; the two boards agree within 0.0011.
- `switch.7.position-1`: original-a-under: 0.1082 beyond its controls, 13 controls held out over 0.2476, worst error 0.0085; original-b-under: 0.1127 beyond its controls, 9 controls held out over 0.2453, worst error 0.0063; the two boards agree within 0.0047.
- `switch.8.position-1`: reproduction-top: 0.098 beyond its controls, 27 controls held out over 0.1997, worst error 0.0087; original-a-top: 0.0988 beyond its controls, 24 controls held out over 0.1997, worst error 0.0067; the two boards agree within 0.0011.

## The spinner, above the board

`tools/seeds/bally/skateball-1980-cameras.json` solves the cameras of three photographs of two original boards from flat inserts and lane slots. The caps of the three bumpers, which also stand above the board, are the check: they land 0.005, 0.008, 0.007 from the bumpers. The middle of the spinner's plate lands at (0.857, 0.18), 55 table units above the wood and 0.004 from the table's Spinner object, whose place is kept.

Two photographs alone would not hold it: with the lenses named below and the reads off by one pixel they put the plate up to 0.04 from the object, over the limit of 0.02. So it was read on the third photograph too, and by a second reader on all three. With focal lengths up to 5 per cent shorter and longer, with and without distortion, and all reads off by the largest difference between the two readers, 8.0 pixels, in the worst directions, it stays within 0.009; over every mixture of the two readers' reads within 0.005.

## Decisions

- **Replaced table positions**: `solenoid.14.position-1`, `solenoid.15.position-1`, `switch.17.position-3`, `switch.17.position-4`, `switch.17.position-7`, `switch.36.position-1`, `switch.37.position-1`. The table has only the middle of a wall there. The three contacts of switch 17 at the drop-target banks stand in the stubs of the slots; the slingshot switches and kicker arms in their own slots and holes.
- **Drop targets and bank resets**: the plates divide a bank's slot evenly. The register reads the two ends of each slot on the playfield picture and on both sides of the reproduction board and works out the middle of each plate; the feet of standing targets on two photographs from above agree. Each reset coil is under its bank and is placed at the bank's middle target.
- **Coils**: bumper and saucer coils are placed at the bumper and the saucer's hole, the slingshot coils at the slot of the kicker's arm, the outhole kicker at the outhole, each flipper at the bushing of its shaft.
- **Lower flippers**: the ends of their shafts stand above the wood in the collars of the cranks, so an oblique view moves them. Those of original board A lie 0.013 and 0.017 from the bushings and are used; those of board B lie 0.022 and 0.024 away and are not.
- **Rear lanes**: The inserts of two original boards print 1 left, 2 in the middle and 3 right; the reproduction board and the table artwork agree. Switch 13 and lamp 24 are the right lane, switch 15 and lamp 56 the left lane; the table's swapped pairing is a defect of the table.
- **Lamps**: each controlled playfield lamp is one socket under its insert, measured on the drawn opening of the insert and on the boards. The schematic (SHA-256 `1a16295a490fb6b3b00c9a88e829dbe9ee0aa3577c3b050dd0159406e241c91c`) PDF 10 names the left, bottom and right thumper lamps; the retained table script swaps left and right for 25 and 57.
- **General illumination**: 29 sockets belong to no lamp circuit. The census of the register names what fills each of the 115 openings of the playfield picture. The table shows 27 lights with a bulb mesh, all of its general illumination, and no measured position comes from them.
- The VPW 1.0 recreation (table SHA-256 `7afc7026cfeb51b7346c8080dfc91a5d49e9ecb7ddd97a330b8139f0347b48fc`) is based on a mod of the same table and is not used for any position.

## Derivation of the table positions

- `assembly-projection`: `solenoid:11`, `solenoid:12`, `solenoid:13`, `solenoid:14`, `solenoid:15`, `solenoid:2`.
- `bank-centroid-projection`: `solenoid:10`, `solenoid:8`, `solenoid:9`.
- `direct`: `switch:14`, `switch:18`, `switch:19`, `switch:2`, `switch:20`, `switch:21`, `switch:22`, `switch:23`, `switch:24`, `switch:26`, `switch:27`, `switch:28`, `switch:3`, `switch:30`, `switch:31`, `switch:33`, `switch:34`, `switch:35`, `switch:38`, `switch:39`, `switch:4`, `switch:40`, `switch:5`.
- `flipper-pivot-projection`: `solenoid:46`, `solenoid:48`.
- `hidden-bulb-projection`: `lamp:25`, `lamp:41`, `lamp:57`.
- `physical-lane-override`: `switch:13`, `switch:15`.
- `wall-centroid`: `switch:36`, `switch:37`.
- `wall-contact-projection`: `switch:17`.

Retained evidence: `manuals/by-machine/bally.skateball.1980/` for the originals, rendered pages, OCR and the photographs in `pinside/`; `vpx-sources/bally/skateball-1980/` for the table and its extraction; `review-artifacts/skateball-1980/photo-reads/` for the complete readings of the photographs with the readers' instructions, and `photo-reads-second/` beside it for the two later readings of the spinner's plate.
