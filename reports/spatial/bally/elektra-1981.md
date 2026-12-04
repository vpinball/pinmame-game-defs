# Elektra spatial blockers

Machine `bally.elektra.1981`, coverage `partial`, missing `output_semantics`, `spatial_placement`.

The retained table is `vpx-sources/bally/elektra-1981/local-2020/Elektra (Bally 1981).vpx`, SHA-256 `e9aa906861dc732eefed539aa659bdfa7188c0c34b60d4e4def8fd1b1b9c1987`; its vpxtool extraction has canonical manifest `db8ad14063c4b5f121a39996c5982fd881da611a841cb72e3138cdc3fc77748e` (867 files, 40515267 bytes). Object centres are frozen in `tools/seeds/bally/elektra-1981-spatial.json` (SHA-256 `9d6a32ecc14ba6b3529e155ae2a37afb8e3e330fbcf5790f19c76a57ce23390b`).

## Transformation

x = (raw_x - 0) / 952, y = (raw_y - 0) / 1974, rounded to six places. Kicker, Trigger, Light, Spinner and Flipper objects use their stored centre, HitTarget objects their stored position, Wall objects the mean of their drag points, and a Wall name suffixed /edge-n the midpoint of that wall's n-th slingshot-flagged edge.

Placements: 2 candidate, 62 observed. Not applicable: cabinet_or_service 29, dip_switch 32, internal_nonvisual 1, no_physical_device 35, unused 18, virtual 2.

## Projections

- one reset coil projected to the midpoint of the two in-line drop targets SW18 and SW19: `solenoid.12`
- outhole kicker projected to the table's BallRelease kicker, where Figure V draws solenoid 07: `solenoid.7`
- right outlane gate coil projected to the table's invisible OutGate flipper: `solenoid.17`
- lower-level flipper E.O.S. input projected to both lower-level flipper centres (candidate): `switch.17`
- two rebound contacts placed at the midpoints of the retained wall's two slingshot-flagged edges: `switch.32`
- shared addresses: one placement per physical contact on the upper and lower levels: `switch.21`, `switch.22`, `switch.23`, `switch.25`, `switch.26`, `switch.29`, `switch.30`, `switch.31`
- middle-target lamps placed at the table's lights that show a bulb mesh (L7, L23, L39); no factory lamp drawing was checked against them: `lamp.7`, `lamp.23`, `lamp.39`

Lamps 9 and 25 (A and B ELEKTRA) are backbox run-up lamps; both scripts light the shooter-lane rollover stars with them, so the table's L9 and L25 are proxies and are not placed. The same holds for 102 and 118, which the known-working script shows on the lower-level rollover stars.

## Unplaced physical devices

- `switch.2`
- `switch.15`
- `lamp.1`
- `lamp.2`
- `lamp.3`
- `lamp.4`
- `lamp.5`
- `lamp.6`
- `lamp.8`
- `lamp.10`
- `lamp.12`
- `lamp.14`
- `lamp.15`
- `lamp.17`
- `lamp.18`
- `lamp.19`
- `lamp.20`
- `lamp.21`
- `lamp.22`
- `lamp.24`
- `lamp.26`
- `lamp.28`
- `lamp.30`
- `lamp.31`
- `lamp.33`
- `lamp.34`
- `lamp.35`
- `lamp.36`
- `lamp.37`
- `lamp.38`
- `lamp.40`
- `lamp.42`
- `lamp.43`
- `lamp.44`
- `lamp.46`
- `lamp.47`
- `lamp.49`
- `lamp.50`
- `lamp.51`
- `lamp.52`
- `lamp.53`
- `lamp.54`
- `lamp.55`
- `lamp.56`
- `lamp.58`
- `lamp.59`
- `lamp.60`
- `lamp.62`
- `lamp.63`
- `lamp.65`
- `lamp.66`
- `lamp.67`
- `lamp.68`
- `lamp.69`
- `lamp.70`
- `lamp.81`
- `lamp.82`
- `lamp.83`
- `lamp.84`
- `lamp.85`
- `lamp.86`
- `lamp.97`
- `lamp.98`
- `lamp.99`
- `lamp.100`
- `lamp.101`
- `lamp.102`
- `lamp.113`
- `lamp.114`
- `lamp.115`
- `lamp.116`
- `lamp.118`

## Insert overlays, not published as placements (64)

The 2020 script binds these lamps to Light objects that draw the insert on the playfield image without a bulb (L59 is a bulb light with no bulb drawn). They mark the insert, not the socket below it, so the lamps stay unplaced. A table that models the insert bulbs, or a factory lamp drawing measured against table controls, would place them.

| Lamp | Object | Image | Bulb light | Normalized x, y |
|---|---|---|---|---|
| lamp.1 | `Light.L1` | Playfield | no | 0.272584, 0.767879 |
| lamp.2 | `Light.L2` | Playfield | no | 0.455095, 0.812104 |
| lamp.3 | `Light.L3` | Playfield | no | 0.635767, 0.770004 |
| lamp.4 | `Light.L4` | Playfield | no | 0.425289, 0.134764 |
| lamp.5 | `Light.L5` | Playfield | no | 0.44244, 0.173786 |
| lamp.6 | `Light.L6` | Playfield | no | 0.116071, 0.542456 |
| lamp.8 | `Light.L8` | Playfield | no | 0.736236, 0.409229 |
| lamp.10 | `Light.L10` | Playfield | no | 0.19761, 0.646767 |
| lamp.12 | `Light.L12` | Playfield | no | 0.840336, 0.638361 |
| lamp.14 | `Light.L14` | Playfield | no | 0.076155, 0.145037 |
| lamp.15 | `Light.L15` | Playfield | no | 0.288997, 0.093195 |
| lamp.17 | `Light.L17` | Playfield | no | 0.308561, 0.786169 |
| lamp.18 | `Light.L18` | Playfield | no | 0.505252, 0.809221 |
| lamp.19 | `Light.L19` | Playfield | no | 0.418592, 0.833902 |
| lamp.20 | `Light.L20` | Playfield | no | 0.483325, 0.125431 |
| lamp.21 | `Light.L21` | Playfield | no | 0.497726, 0.163727 |
| lamp.22 | `Light.L22` | Playfield | no | 0.123424, 0.511876 |
| lamp.24 | `Light.L24` | Playfield | no | 0.160977, 0.360783 |
| lamp.26 | `Light.L26` | Playfield | no | 0.172794, 0.612324 |
| lamp.28 | `Light.L28` | Playfield | no | 0.058298, 0.632676 |
| lamp.30 | `Light.L30` | Playfield | no | 0.125, 0.089882 |
| lamp.31 | `Light.L31` | Playfield | no | 0.217306, 0.145211 |
| lamp.33 | `Light.L33` | Playfield | no | 0.351891, 0.800201 |
| lamp.34 | `Light.L34` | Playfield | no | 0.554359, 0.800705 |
| lamp.35 | `Light.L35` | Playfield | no | 0.489758, 0.834029 |
| lamp.36 | `Light.L36` | Playfield | no | 0.538997, 0.116788 |
| lamp.37 | `Light.L37` | Playfield | no | 0.552678, 0.15536 |
| lamp.38 | `Light.L38` | Playfield | no | 0.129333, 0.482367 |
| lamp.40 | `Light.L40` | Playfield | no | 0.777705, 0.55531 |
| lamp.42 | `Light.L42` | Playfield | no | 0.729386, 0.61547 |
| lamp.43 | `Light.L43` | Playfield | no | 0.704963, 0.650013 |
| lamp.44 | `Light.L44` | Playfield | no | 0.061187, 0.749818 |
| lamp.46 | `Light.L46` | Playfield | no | 0.220194, 0.049288 |
| lamp.49 | `Light.L49` | Playfield | no | 0.403361, 0.809097 |
| lamp.50 | `Light.L50` | Playfield | no | 0.597426, 0.787922 |
| lamp.52 | `Light.L52` | Playfield | no | 0.647453, 0.177861 |
| lamp.53 | `Light.L53` | Playfield | no | 0.795299, 0.221893 |
| lamp.53 | `Light.L53a` | Playfield | no | 0.454307, 0.858142 |
| lamp.54 | `Light.L54` | Playfield | no | 0.135504, 0.453742 |
| lamp.55 | `Light.L55` | Playfield | no | 0.14115, 0.424935 |
| lamp.56 | `Light.L56` | Playfield | no | 0.612718, 0.072876 |
| lamp.59 | `Light.L59` | (none) | yes | 0.183298, 0.897923 |
| lamp.60 | `Light.L60` | Playfield | no | 0.852772, 0.755312 |
| lamp.62 | `Light.L62` | Playfield | no | 0.353072, 0.043778 |
| lamp.65 | `Light.L65` | Lower Playfield | no | 0.420431, 0.688725 |
| lamp.66 | `Light.L66` | Lower Playfield | no | 0.404543, 0.574687 |
| lamp.67 | `Light.L67` | Lower Playfield | no | 0.514443, 0.654877 |
| lamp.68 | `Light.L68` | Lower Playfield | no | 0.323771, 0.542116 |
| lamp.69 | `Light.L69` | Lower Playfield | no | 0.572255, 0.542539 |
| lamp.70 | `Light.L70` | Lower Playfield | no | 0.53697, 0.426626 |
| lamp.81 | `Light.L81` | Lower Playfield | no | 0.39312, 0.656027 |
| lamp.82 | `Light.L82` | Lower Playfield | no | 0.5, 0.574312 |
| lamp.83 | `Light.L83` | Lower Playfield | no | 0.482931, 0.688471 |
| lamp.84 | `Light.L84` | Lower Playfield | no | 0.343483, 0.518164 |
| lamp.85 | `Light.L85` | Lower Playfield | no | 0.556877, 0.518161 |
| lamp.86 | `Light.L86` | Lower Playfield | no | 0.365961, 0.427833 |
| lamp.97 | `Light.L97` | Lower Playfield | no | 0.366203, 0.623948 |
| lamp.98 | `Light.L98` | Lower Playfield | no | 0.570509, 0.590845 |
| lamp.99 | `Light.L99` | Lower Playfield | no | 0.451681, 0.623431 |
| lamp.100 | `Light.L100` | Lower Playfield | no | 0.36309, 0.492125 |
| lamp.101 | `Light.L101` | Lower Playfield | no | 0.538057, 0.494072 |
| lamp.113 | `Light.L113` | Lower Playfield | no | 0.338892, 0.590156 |
| lamp.114 | `Light.L114` | Lower Playfield | no | 0.5474, 0.622924 |
| lamp.115 | `Light.L115` | Lower Playfield | no | 0.453388, 0.493015 |

## Decision

Not promotable: every placement is an observed object of the retained 2020 table, which is not the known-working table, and no factory drawing has been fitted to it (Figure V on PDF page 23 is the drawing a callout check would use); every playfield lamp except 7, 23 and 39 is unplaced, because the table draws only insert overlays for them; the G.I. controls 63 and 118, the expander relay's bulb on 102, the outhole contacts of switch 2 and the panel tilt on switch 15 are unplaced; and outputs 47, 58 and 116 have unsettled fitment.
