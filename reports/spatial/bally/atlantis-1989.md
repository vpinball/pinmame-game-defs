# Atlantis spatial blockers

Machine `bally.atlantis.1989`, coverage `partial`, missing `spatial_placement`.

No table is retained. Coordinates come from the manual (SHA-256 `5fbee7fff133969ad30f594ed6cd4040a7dbd6ad1703127c75eafe454d0042b2`); the measured pixels are frozen in `tools/seeds/bally/atlantis-1989-drawing.json` (SHA-256 `c755bb993b8f6b65509e752ac95129488f35351c5fcf23bc5c0fd580536122d5`) and the crops are in `evidence/excerpts/bally.atlantis.1989/` (`switch-locations`, `lamp-locations`, `coil-locations`).

## Transformation

Each location drawing is read in the pixels of the page's own embedded scan. The four corners of the outer board outline make the frame (the lower corners extend the side edges to the bottom edge, which the drawing notches). x is the distance from the left edge over the width at the point's height, y the distance from the top edge over the height at the point's x, rounded to three places.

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

That checks the frames against each other. It does not check them against a real playfield or a table.

Placements: 18 candidate, 100 observed. Not applicable: cabinet_or_service 28, internal_nonvisual 4, no_physical_device 9, unused 7, virtual 2.

## What each mark is

- symbol: centre of the drawn part (observed): `lamp.76`, `lamp.92`, `solenoid.1`, `solenoid.4`, `solenoid.5`, `solenoid.6`, `solenoid.9`, `solenoid.11`, `switch.1`, `switch.2`, `switch.3`, `switch.4`, `switch.17`, `switch.18`, `switch.19`, `switch.25`, `switch.26`, `switch.27`, `switch.28`, `switch.29`, `switch.30`, `switch.33`, `switch.34`, `switch.35`, `switch.36`, `switch.39`, `switch.40`
- slot: centre of the drawn rollover slot (observed): `switch.12`, `switch.13`, `switch.16`, `switch.23`, `switch.24`, `switch.32`, `switch.38`, `switch.45`
- insert: centre of the drawn, numbered insert; projects the bulb onto its insert (observed): `lamp.2`, `lamp.3`, `lamp.4`, `lamp.5`, `lamp.6`, `lamp.7`, `lamp.8`, `lamp.9`, `lamp.10`, `lamp.11`, `lamp.15`, `lamp.18`, `lamp.19`, `lamp.20`, `lamp.21`, `lamp.22`, `lamp.23`, `lamp.24`, `lamp.25`, `lamp.26`, `lamp.27`, `lamp.30`, `lamp.34`, `lamp.35`, `lamp.36`, `lamp.37`, `lamp.38`, `lamp.39`, `lamp.40`, `lamp.41`, `lamp.42`, `lamp.47`, `lamp.51`, `lamp.52`, `lamp.53`, `lamp.56`, `lamp.67`, `lamp.68`, `lamp.69`, `lamp.71`, `lamp.72`, `lamp.78`, `lamp.82`, `lamp.83`, `lamp.84`, `lamp.87`, `lamp.88`
- unnumbered_insert: centre of a drawn insert without a printed number, identified by the numbers on photograph image-27.jpg (observed): `lamp.55`, `lamp.70`, `lamp.86`
- leader_end: end of the callout's leader or arrow on the part (observed): `lamp.31`, `lamp.46`, `solenoid.3`, `solenoid.7`, `solenoid.8`, `solenoid.10`, `solenoid.12`, `solenoid.14`, `solenoid.18`, `switch.20`, `switch.21`
- number_on_part: number printed on or beside the part, without a leader (candidate): `lamp.43`, `lamp.60`, `lamp.91`, `switch.31`
- number_in_insert: number printed inside an insert shared by two bulbs (candidate): `lamp.12`, `lamp.66`
- number_in_channel: number printed along the trough channel at that ball position (candidate): `switch.8`, `switch.46`, `switch.47`, `switch.48`
- mechanism: projection onto the drawn mechanism the device belongs to (candidate): `solenoid.2`, `switch.37`, `switch.44`
- moving_part: projection onto the moving part the device drives or senses, the drain post (assembly drawing, PDF page 88) or the flipper pivot (PDF page 78); the coil or switch itself sits beside it under the playfield (candidate): `solenoid.46`, `solenoid.48`, `switch.22`

## Unplaced physical devices

- `switch.42`
- `switch.43`
- `lamp.13`
- `lamp.17`
- `lamp.33`
- `lamp.45`
- `lamp.62`
- `lamp.77`
- `lamp.85`

## Decision

Not promotable. No table is retained, so nothing checks the coordinates measured on the manual's location drawings, and an insert's centre only projects its bulb. The two submarine ramp switches, the left hold bonus flasher, the four back-panel lamps and the bulbs of both G.I. strings are unplaced. A retained copy of a table built on the real playfield would settle most of this.
