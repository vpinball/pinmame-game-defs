# Atlantis spatial blockers

Machine `bally.atlantis.1989`, coverage `partial`, missing `spatial_placement`.

Coordinates come from the retained v2.0 table (SHA-256 `50567f5b924e8e5c600b057a65083d7e19266090ef7b60c3e662995c22d07076`), whose objects are frozen in `tools/seeds/bally/atlantis-1989-spatial.json` (SHA-256 `f78717e06fae61d1e684148b1b1e0e353708cce72eb46c71f254f98e996b30e2`) and listed in `evidence/excerpts/bally.atlantis.1989/vpx-table.md`. Parts it does not model come from the manual's location drawings.

The drawings also check the table. They were measured before the table was available. The manual is SHA-256 `5fbee7fff133969ad30f594ed6cd4040a7dbd6ad1703127c75eafe454d0042b2`; the measured pixels are frozen in `tools/seeds/bally/atlantis-1989-drawing.json` (SHA-256 `c755bb993b8f6b65509e752ac95129488f35351c5fcf23bc5c0fd580536122d5`) and the crops are in `evidence/excerpts/bally.atlantis.1989/` (`switch-locations`, `lamp-locations`, `coil-locations`).

## Transformation

Table objects: x = raw x / 964, y = raw y / 2000, rounded to six places. Each location drawing is read in the pixels of the page's own embedded scan. The four corners of the outer board outline make the frame (the lower corners extend the side edges to the bottom edge, which the drawing notches). x is the distance from the left edge over the width at the point's height, y the distance from the top edge over the height at the point's x, rounded to three places.

| Drawing | PDF page | Scan size | Top left | Top right | Bottom left | Bottom right |
|---|---|---|---|---|---|---|
| switches | 126 (6-30) | 5072 x 3276 | 487, 273 | 1673, 266 | 456, 2757 | 1650, 2767 |
| lamps | 123 (6-27) | 5072 x 3276 | 3774, 433 | 4924, 417 | 3752, 2864 | 4926, 2858 |
| coils | 121 (6-25) | 5072 x 3276 | 2324, 984 | 3069, 977 | 2324, 2545 | 3058, 2545 |

The three drawings are separate tracings of one playfield. Parts that all three show agree this closely after normalization:

| Part | Largest x difference | Largest y difference |
|---|---|---|
| left bumper | 0.0013 | 0.0027 |
| right bumper | 0.0046 | 0.0021 |
| middle bumper | 0.0037 | 0.0014 |
| left flipper pivot | 0.0054 | 0.0004 |
| right flipper pivot | 0.0035 | 0.0009 |
| drain plug | 0.0015 | 0.0015 |
| popper | 0.0037 | 0.0023 |

## Photographs

Photographs of two undersides are fitted to the bare playfield scan over holes, slot ends and board corners that both show. The reads, taken without the table's coordinates, are in `tools/seeds/bally/atlantis-1989-photo-register.json` (SHA-256 `4de7dd8a5ceaf4a1a97549c86a5c6e8d1faab7a8b10639ec0ac11f45d440ce45`); the photographs are described in `evidence/excerpts/bally.atlantis.1989/photos-undersides.md`. A placement is `validated` when both photographs and its coordinate agree within 0.025 and the controls surround it. The coordinate itself stays the table's or the drawing's.

| Page | Controls | Largest residual | Largest leave-one-out error |
|---|---|---|---|
| underside-58706 | 16 | 0.0067 | 0.013 |
| underside-86514 | 16 | 0.0071 | 0.0134 |

| Placement | Photograph x | Photograph y | Offsets: second photograph, coordinate used |
|---|---|---|---|
| lamp.11.1 | 0.06 | 0.635 | 0.0005, 0.001 |
| lamp.17.1 | 0.061 | 0.567 | 0.0007, 0.0061 |
| lamp.17.10 | 0.407 | 0.154 | 0.0025, 0.0071 |
| lamp.17.16 | 0.888 | 0.402 | 0.0031, 0.0051 |
| lamp.17.17 | 0.863 | 0.44 | 0.0017, 0.0055 |
| lamp.17.18 | 0.875 | 0.501 | 0.0002, 0.0054 |
| lamp.17.19 | 0.875 | 0.535 | 0.0009, 0.0076 |
| lamp.17.20 | 0.849 | 0.584 | 0.002, 0.0009 |
| lamp.19.1 | 0.293 | 0.772 | 0.0034, 0.0012 |
| lamp.20.1 | 0.457 | 0.658 | 0.0005, 0.0032 |
| lamp.21.1 | 0.5 | 0.616 | 0.0062, 0.0081 |
| lamp.22.1 | 0.46 | 0.56 | 0.0021, 0.0046 |
| lamp.23.1 | 0.341 | 0.152 | 0.0017, 0.0148 |
| lamp.24.1 | 0.511 | 0.795 | 0.0071, 0.0129 |
| lamp.26.1 | 0.702 | 0.037 | 0.0004, 0.0134 |
| lamp.27.1 | 0.848 | 0.635 | 0.0014, 0.0072 |
| lamp.3.1 | 0.354 | 0.23 | 0.0015, 0.0114 |
| lamp.31.1 | 0.04 | 0.351 | 0.0086, 0.0183 |
| lamp.33.20 | 0.879 | 0.392 | 0.0042, 0.0054 |
| lamp.33.21 | 0.85 | 0.43 | 0.0053, 0.01 |
| lamp.33.22 | 0.863 | 0.489 | 0.0008, 0.0055 |
| lamp.33.23 | 0.859 | 0.524 | 0.0038, 0.0096 |
| lamp.33.24 | 0.842 | 0.568 | 0.0013, 0.0068 |
| lamp.33.5 | 0.065 | 0.583 | 0.0025, 0.0038 |
| lamp.34.1 | 0.091 | 0.403 | 0.0025, 0.0213 |
| lamp.35.1 | 0.453 | 0.519 | 0.0013, 0.0006 |
| lamp.36.1 | 0.315 | 0.602 | 0.0007, 0.0115 |
| lamp.37.1 | 0.422 | 0.616 | 0.003, 0.0026 |
| lamp.39.1 | 0.338 | 0.13 | 0.0017, 0.0178 |
| lamp.4.1 | 0.6 | 0.603 | 0.0008, 0.0008 |
| lamp.40.1 | 0.379 | 0.796 | 0.0034, 0.0031 |
| lamp.46.1 | 0.124 | 0.634 | 0.0013, 0.002 |
| lamp.46.2 | 0.782 | 0.635 | 0.0026, 0.0057 |
| lamp.5.1 | 0.519 | 0.582 | 0.0023, 0.0057 |
| lamp.51.1 | 0.221 | 0.43 | 0.0041, 0.0089 |
| lamp.52.1 | 0.124 | 0.497 | 0.002, 0.0059 |
| lamp.53.1 | 0.752 | 0.506 | 0.0027, 0.0079 |
| lamp.55.1 | 0.313 | 0.351 | 0.003, 0.0068 |
| lamp.56.1 | 0.519 | 0.416 | 0.0064, 0.0019 |
| lamp.6.1 | 0.4 | 0.581 | 0.0028, 0.0025 |
| lamp.66.1 | 0.43 | 0.428 | 0.0018, 0.0102 |
| lamp.67.1 | 0.3 | 0.462 | 0.0035, 0.0069 |
| lamp.68.1 | 0.12 | 0.529 | 0.0018, 0.0061 |
| lamp.69.1 | 0.754 | 0.537 | 0.0008, 0.0124 |
| lamp.7.1 | 0.347 | 0.178 | 0.0026, 0.0086 |
| lamp.70.1 | 0.351 | 0.29 | 0.0052, 0.0032 |
| lamp.71.1 | 0.411 | 0.398 | 0.0053, 0.0039 |
| lamp.72.1 | 0.572 | 0.437 | 0.0058, 0.0029 |
| lamp.8.1 | 0.515 | 0.825 | 0.0043, 0.0011 |
| lamp.82.1 | 0.238 | 0.382 | 0.0045, 0.0042 |
| lamp.83.1 | 0.124 | 0.471 | 0.0057, 0.015 |
| lamp.84.1 | 0.748 | 0.475 | 0.0024, 0.0063 |
| lamp.87.1 | 0.465 | 0.398 | 0.0053, 0.0016 |
| lamp.88.1 | 0.575 | 0.458 | 0.0027, 0.0038 |
| solenoid.7.1 | 0.191 | 0.709 | 0.0037, 0.0162 |
| solenoid.8.1 | 0.715 | 0.708 | 0.0035, 0.0139 |
| switch.20.2 | 0.234 | 0.728 | 0.0002, 0.0033 |
| switch.21.1 | 0.707 | 0.677 | 0.002, 0.0064 |
| switch.21.2 | 0.674 | 0.73 | 0.0017, 0.01 |
| switch.31.1 | 0.084 | 0.552 | 0.0026, 0.0099 |

## Drawing check

A table placement is `validated` when the drawing marks the same part, by a symbol, slot, insert or leader, within 0.03 normalized. An insert or post light is the exception: the drawing confirms which insert or post is lit, not where the socket is, so it stays `observed` unless the photographs confirm it. The drawn position is taken through the board outline alone, so no table coordinate enters it. 88 placements were compared; all agree, with a median offset of 0.0037 and a largest of 0.0221. Switch 32 is left out: the drawing's slot for it is not on the production playfield, as its device note explains.

A number without a leader, or an insert shared by two bulbs, checks nothing.

Placements: 3 candidate, 74 observed, 95 validated. Not applicable: cabinet_or_service 28, internal_nonvisual 4, no_physical_device 9, unused 7, virtual 2.

## Projections and drawing marks

- leader_end: end of the callout's leader or arrow on the part (observed): `solenoid.3`, `solenoid.7`, `solenoid.8`, `solenoid.10`, `solenoid.14`, `solenoid.18`, `switch.20`, `switch.21`
- number_in_channel: number printed along the trough channel at that ball position (candidate): `switch.8`
- mechanism: projection onto the drawn mechanism the device belongs to (candidate): `switch.37`
- table light under an insert, with no socket read on two photographs: `lamp.2`, `lamp.9`, `lamp.10`, `lamp.12`, `lamp.15`, `lamp.18`, `lamp.25`, `lamp.30`, `lamp.38`, `lamp.41`, `lamp.42`, `lamp.47`, `lamp.60`, `lamp.86`
- insert or slot whose socket, contact or coil two underside photographs show within the register's limit; the coordinate stays the table's or the drawing's: `lamp.3`, `lamp.4`, `lamp.5`, `lamp.6`, `lamp.7`, `lamp.8`, `lamp.11`, `lamp.17`, `lamp.19`, `lamp.20`, `lamp.21`, `lamp.22`, `lamp.23`, `lamp.24`, `lamp.26`, `lamp.27`, `lamp.31`, `lamp.33`, `lamp.34`, `lamp.35`, `lamp.36`, `lamp.37`, `lamp.39`, `lamp.40`, `lamp.46`, `lamp.51`, `lamp.52`, `lamp.53`, `lamp.55`, `lamp.56`, `lamp.66`, `lamp.67`, `lamp.68`, `lamp.69`, `lamp.70`, `lamp.71`, `lamp.72`, `lamp.82`, `lamp.83`, `lamp.84`, `lamp.87`, `lamp.88`, `solenoid.7`, `solenoid.8`, `switch.20`, `switch.21`, `switch.31`
- coil seen on two underside photographs, well below the board, so shifted by the camera's angle: `solenoid.12`
- back-panel lamp just behind the playfield's rear edge, y clamped to 0 where the object lies outside: `lamp.45`, `lamp.62`, `lamp.77`
- middle of the lit back-panel sign, not a measured socket: `lamp.85`
- table light at the drain post it lights, not a measured socket: `lamp.78`
- drain post: the coil sits below it on the same axis, the switch beside it: `solenoid.9`, `switch.22`
- flipper pivot; the coil sits beside it: `solenoid.46`, `solenoid.48`
- middle of the four drop targets: `solenoid.2`

## Placements not validated

- From the drawing: `solenoid.3`, `solenoid.10`, `solenoid.14`, `solenoid.18`, `switch.8`, `switch.20`, `switch.37`
- From the photographs: `solenoid.12`
- From the table: `lamp.2`, `lamp.9`, `lamp.10`, `lamp.12`, `lamp.13`, `lamp.15`, `lamp.17`, `lamp.18`, `lamp.25`, `lamp.30`, `lamp.33`, `lamp.38`, `lamp.41`, `lamp.42`, `lamp.43`, `lamp.45`, `lamp.47`, `lamp.60`, `lamp.62`, `lamp.77`, `lamp.78`, `lamp.85`, `lamp.86`, `lamp.91`, `solenoid.2`, `solenoid.46`, `solenoid.48`, `switch.22`, `switch.31`, `switch.32`, `switch.42`, `switch.43`, `switch.44`, `switch.45`, `switch.46`, `switch.47`, `switch.48`

## Decision

Not promotable. Every device has a position, but not every position is confirmed. Photographs of two undersides confirm most insert sockets, the slingshot coils and three of their contacts, and thirteen G.I. sockets; colours on four undersides correct five pairs of red and white bulbs. The remaining G.I. bulbs lie under the wiring harness, a bracket or the drop-target plate in every photograph found, or their wires cannot be followed. The bumper caps stay lit in photographs of either string, so it apparently has bulbs on a circuit that no source names, and the slingshot bulbs' string is unsettled. The coils and switches that hang well below the board need a fit that knows their depth. An underside photographed with the harness lifted and the drop-target bank removed, or an owner's continuity check of the G.I. sockets against the two relay boards, would settle the G.I. circuits.
