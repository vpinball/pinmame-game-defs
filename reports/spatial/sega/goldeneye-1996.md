# GoldenEye (Sega, 1996) spatial review

Status: observed. The placements come from a register of the playfield: 122 parts are measured on the board, a location drawing or an underside and found again on another, 29 keep the retained table's coordinate because a drawing or an underside puts the part at the same place, and 19 stay `observed` because nothing settles them. The record stays at `machines/partial/sega/goldeneye-1996.json`.

The retained known-working `Goldeneye (Sega 1996) VPW 1.2.1.vpx` (SHA-256 `4438e8e271d4593abc8b9faa5ef1a586b6b004692010fc8eaafbbf1ce0ef9310`) gives the frame: its playfield picture is a photograph of the board with the openings cut out, and its bounds are `left=0 top=0 right=952 bottom=2162`. Its embedded script (SHA-256 `b0f1e0d13ee5ca2729e01000d9205a4de75473e082be9338e429a01438f04a84`) is the runtime binding authority.

## Evidence decisions

- The embedded script is the runtime authority, cross-checked against the pinned VPW 1.2 script and the independent Dozer script; the operations manual is the physical inventory, construction and wiring authority; pinned PinMAME owns controller topology; hash-pinned harness runs settle the satellite home and VUK opto polarity and the ball-serve sequence; the retained table supplies geometry.
- The later revision of the manual has legible location drawings. All of them come from one manual and count as one source; the undersides of two machines and the board's openings are the others.
- A part counts as placed when two of these agree within 0.035 inside the page's controls. The number of a drawing without a leader confirms nothing. One place, that of the shooter lane, lies beyond the controls of every page with a fit; it rests on the undersides of two machines, whose held-out controls pass the rule for such places (figures under `sw-16`).
- Flash lamp wires on the undersides (orange supply, black with the circuit's tracer) tell the flash lamp sockets apart from the lamps beside them.
- The speaker-panel GOLDENEYE lamps (72-80), the start button lamp (57), the knocker and coin meter drive lines and the backbox insert flash lamps are cabinet or backbox devices and are not placed.

## Blockers

- Trough switches 10 to 14: the switch location drawing and the undersides put their row up to 0.021 apart along the trough. A photograph of the trough from straight below, or its measures, would settle them.
- Ramp switches 17, 19, 32, 40 and 54 sit on wire ramps above the board. The retained table's gates lie 0.046 to 0.070 from the drawing's numbers, and no photograph from above fixes them. Photographs of a machine from straight above, or of its ramps taken off, would.
- Satellite dish (switch 23, magnet 33): the dish swings, and the coil and switch drawings put its magnet 0.027 from the table's. A photograph from above with the dish at home would settle it.
- Lamps 34, 49, 58 and 69: 34 and 49 hang in a sign and in the helicopter, 58 is known from one number of the lamp drawing alone, and 69 is a spot light in a holder that can be turned. Photographs from above with the bulbs visible would settle the first three; 69 also needs the rule for lamps that can be aimed.
- The domes of flash lamps 31 and 32 on the back panel: the table and the drawing agree to within 0.035, but no photograph shows them.
- The lock-ball coil 17: the number's leader has two ends, one at each end of the trough.
- Second bulbs of flash lamps 29 and 32 (Lower Right Playfield, Upper Right) have no placement. A large socket at (0.879, 0.453) with the orange flash supply belongs to one of them; a photograph on which the tracer of its black wire is green or grey decides which. Nothing shows the other bulb.

## Explicit projections

- pinmame.input.switch 15: the opto pair is placed at the up-kicker whose ball it sees
- pinmame.input.switch 16: placed at the ball that rests on it
- pinmame.output.solenoid 2: placed at the ball that it launches
- pinmame.output.solenoid 14: placed at the ball that it kicks
- pinmame.output.solenoid 18: placed at the opening through which its plunger moves the ramp
- pinmame.output.solenoid 22: placed at the opening through which its plunger works the trap door wire
- pinmame.output.solenoid 31: the back panel stands upright; its lamps are put at the rear edge, y = 0
- pinmame.output.solenoid 32: the back panel stands upright; its lamps are put at the rear edge, y = 0

## Register

Seed `tools/seeds/sega/goldeneye-1996-register.json`; every page, read and check is in the JSON report under `playfield_register`.

| Placement that stays observed | x | y | Other views |
| --- | ---: | ---: | --- |
| coil-17 | 0.784 | 0.898 | 0.014 away |
| lamp-34 | 0.850927 | 0.355072 | 0.032 away |
| lamp-49 | 0.15 | 0.154 | 0.049 away |
| lamp-58 | 0.47 | 0.24 | none |
| lamp-69 | 0.309 | 0.094 | 0.044 away |
| magnet-23 | 0.669118 | 0.355227 | 0.027 away |
| panel-31-1 | 0.336258 | 8.1e-05 | 0.012 away |
| panel-31-2 | 0.09477 | 0.000421 | 0.016 away |
| panel-32 | 0.877586 | 5.8e-05 | 0.035 away |
| sw-10 | 0.585 | 0.955 | 0.021 away |
| sw-11 | 0.625 | 0.944 | 0.018 away |
| sw-12 | 0.665 | 0.934 | 0.009 away |
| sw-13 | 0.705 | 0.923 | 0.013 away |
| sw-14 | 0.745 | 0.913 | 0.019 away |
| sw-17 | 0.050705 | 0.52556 | 0.046 away |
| sw-19 | 0.853814 | 0.34681 | 0.056 away |
| sw-32 | 0.334554 | 0.20696 | 0.054 away |
| sw-40 | 0.117644 | 0.299756 | 0.064 away |
| sw-54 | 0.223658 | 0.237028 | 0.070 away |

## Counts

- Placements: 182
- Validated input addresses: 35
- Observed-only input addresses: 11
- Validated output bindings: 81
- Observed-only output bindings: 8
- Output bindings without a placement: 0
- Inputs with a controlled `cabinet_or_service` record: 14
- Inputs with a controlled `dip_switch` record: 8
- Inputs with a controlled `unused` record: 14
- Inputs with a controlled `virtual` record: 2
- Outputs with a controlled `cabinet_or_service` record: 13
- Outputs with a controlled `internal_nonvisual` record: 4
- Outputs with a controlled `unused` record: 11
- Outputs with a controlled `virtual` record: 14

## Promotion decision

Refused. `coverage.missing` is `["spatial_placement"]`: the blockers above leave placements observed or missing. Every address and its part are settled.

## Retained evidence

- Extraction manifest `external:pinmame-vpx-sources/sega/goldeneye-1996/extracted-vpxtool.manifest.json`, SHA-256 `d4d2fd649ab9a3b5b1ae9b9e8ad5c2ed720b7a1d1b637db5bb1edc3cff34ab69`, 4144 files, 483050999 bytes.
- Operations manual SHA-256 `0203f37a1342e9ecb0205a37a5d45fa695591904e1355d43291565605214470f`; later revision SHA-256 `d1714bd898365feaa75f6d74fe175e6fb2dce2f2c6ec2654637cb083a8588f4d`.
- `external:pinmame-review-artifacts/goldeneye-1996/photographs`, manifest SHA-256 `354d7069e2e2c04201ea093c8cca2529bec029f630a756bf6321bdd6b6ebcd9f`.
- `external:pinmame-review-artifacts/goldeneye-1996/placement-reads`, manifest SHA-256 `277df3e55bec1e90ed39817e295ffb656d1d36f69562dda1c6f8a7a5e224a1a7`.
