# Atlantis spatial blockers

Machine `bally.atlantis.1989`, coverage `partial`, missing `spatial_placement`.

Coordinates come from the retained v2.0 table (SHA-256 `50567f5b924e8e5c600b057a65083d7e19266090ef7b60c3e662995c22d07076`), whose objects are frozen in `tools/seeds/bally/atlantis-1989-spatial.json` (SHA-256 `cf391d906a76e529209ae0948bf0fcdb5baf1426453da0b31e660b45325c61d3`) and listed in `evidence/excerpts/bally.atlantis.1989/vpx-table.md`. Parts it does not model come from the manual's location drawings.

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

## Drawing check

A table placement is `validated` when the drawing marks the same part, by a symbol, slot, insert or leader, within 0.03 normalized. An insert or post light is the exception: the drawing confirms which insert or post is lit, not where the socket is, so it stays `observed`. The drawn position is taken through the board outline alone, so no table coordinate enters it. 88 placements were compared; all agree, with a median offset of 0.0037 and a largest of 0.0221. Switch 32 is left out: the drawing's slot for it is not on the production playfield, as its device note explains.

A number without a leader, or an insert shared by two bulbs, checks nothing. Those placements stay `observed`.

Placements: 4 candidate, 133 observed, 35 validated. Not applicable: cabinet_or_service 28, internal_nonvisual 4, no_physical_device 9, unused 7, virtual 2.

## Projections and drawing marks

- leader_end: end of the callout's leader or arrow on the part (observed): `solenoid.3`, `solenoid.7`, `solenoid.8`, `solenoid.10`, `solenoid.12`, `solenoid.14`, `solenoid.18`, `switch.20`, `switch.21`
- number_on_part: number printed on or beside the part, without a leader (candidate): `lamp.60`
- number_in_channel: number printed along the trough channel at that ball position (candidate): `switch.8`
- mechanism: projection onto the drawn mechanism the device belongs to (candidate): `switch.37`
- table light under an insert: the insert's glow, not a measured socket: `lamp.2`, `lamp.3`, `lamp.4`, `lamp.5`, `lamp.6`, `lamp.7`, `lamp.8`, `lamp.9`, `lamp.10`, `lamp.11`, `lamp.12`, `lamp.15`, `lamp.18`, `lamp.19`, `lamp.20`, `lamp.21`, `lamp.22`, `lamp.23`, `lamp.24`, `lamp.25`, `lamp.26`, `lamp.27`, `lamp.30`, `lamp.31`, `lamp.34`, `lamp.35`, `lamp.36`, `lamp.37`, `lamp.38`, `lamp.39`, `lamp.40`, `lamp.41`, `lamp.42`, `lamp.46`, `lamp.47`, `lamp.51`, `lamp.52`, `lamp.53`, `lamp.55`, `lamp.56`, `lamp.66`, `lamp.67`, `lamp.68`, `lamp.69`, `lamp.70`, `lamp.71`, `lamp.72`, `lamp.82`, `lamp.83`, `lamp.84`, `lamp.86`, `lamp.87`, `lamp.88`
- back-panel lamp just behind the playfield's rear edge, y clamped to 0 where the object lies outside: `lamp.45`, `lamp.62`, `lamp.77`
- middle of the lit back-panel sign, not a measured socket: `lamp.85`
- table light at the drain post it lights, not a measured socket: `lamp.78`
- drain post: the coil sits below it on the same axis, the switch beside it: `solenoid.9`, `switch.22`
- flipper pivot; the coil sits beside it: `solenoid.46`, `solenoid.48`
- middle of the four drop targets: `solenoid.2`

## Placements not validated

- From the drawing: `lamp.60`, `solenoid.3`, `solenoid.7`, `solenoid.8`, `solenoid.10`, `solenoid.12`, `solenoid.14`, `solenoid.18`, `switch.8`, `switch.20`, `switch.21`, `switch.37`
- From the table: `lamp.2`, `lamp.3`, `lamp.4`, `lamp.5`, `lamp.6`, `lamp.7`, `lamp.8`, `lamp.9`, `lamp.10`, `lamp.11`, `lamp.12`, `lamp.13`, `lamp.15`, `lamp.17`, `lamp.18`, `lamp.19`, `lamp.20`, `lamp.21`, `lamp.22`, `lamp.23`, `lamp.24`, `lamp.25`, `lamp.26`, `lamp.27`, `lamp.30`, `lamp.31`, `lamp.33`, `lamp.34`, `lamp.35`, `lamp.36`, `lamp.37`, `lamp.38`, `lamp.39`, `lamp.40`, `lamp.41`, `lamp.42`, `lamp.43`, `lamp.45`, `lamp.46`, `lamp.47`, `lamp.51`, `lamp.52`, `lamp.53`, `lamp.55`, `lamp.56`, `lamp.62`, `lamp.66`, `lamp.67`, `lamp.68`, `lamp.69`, `lamp.70`, `lamp.71`, `lamp.72`, `lamp.77`, `lamp.78`, `lamp.82`, `lamp.83`, `lamp.84`, `lamp.85`, `lamp.86`, `lamp.87`, `lamp.88`, `lamp.91`, `solenoid.2`, `solenoid.46`, `solenoid.48`, `switch.22`, `switch.31`, `switch.32`, `switch.42`, `switch.43`, `switch.44`, `switch.45`, `switch.46`, `switch.47`, `switch.48`

## Decision

Not promotable. Every device has a position, but not every position is confirmed. The insert lamps stand at their inserts, not at measured sockets. The coils, slingshot contacts, ramp sensor and outhole that the table does not model rest on the location drawing alone. The jackpot flasher (60) has two positions, the drawing's behind the left targets and the table's at the jackpot insert. No source states how many bulbs each G.I. circuit has: the table's 46 all stand over routed cutouts, but the playfield has other cutouts that nothing explains. Photographs of a playfield's underside would settle these.
