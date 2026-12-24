# Elektra (Bally 1981) spatial audit

Coverage: **author ready**. Promoted: photographs of real boards confirm or give every placement, and no used playfield device is unplaced.

The machine definition is `76f2ebf7b37e02d0dc14d8494e430e0f476918a2a19bec9afb0839fda83cce84`, the spatial seed `3c6adddab3363446d2d802c3b4175812aaef3519f7b228e806cd24a45f24c4b9`, the retained table 2.0.7 `afb592403488be0dd5ba6bfdd14f382885d86ed19180d54f704343c64a4a0677` and the manual `ae0fea456560acc9147b6f056aa82a13a76b6ab4f752f03c32ef318adc34fd5a`. The folders of the photographs, of their readings and of the table have the manifests `63a4213d63a1f585f5af61e0ca7a174b206506f2456f151ac292164bda5f5f1a`, `f24b5e0f084aed2ca744c61f50080ecfc7bcb69227afb134e2080d283a318272` and `2da28d71c5ca6a859cb5e786df49bb0cfc868f5090d6dd1a62725b2dd90723f9`.

The table's playfield picture covers its bounds of 952 by 1974 units edge to edge, so a hole's pixel over the picture's size is its normalized place. Measured positions are rounded to three decimals.

Placements: 186 validated. Not applicable: cabinet_or_service 38, dip_switch 32, internal_nonvisual 2, unused 56, virtual 2.

Elektra has three boards. The main one lies in the frame of the playfield picture. The raised rear board and the lower level stand 69 units above and 79 units below it and were photographed out of the machine. The manual's Figure V, which draws all three in place, puts them into the main board's frame.

## Figure V, the frame of the raised and lower boards

The drawing (PDF page 23 of the manual, rendered at 400 dpi) is fitted on 30 symbols whose openings the photographs of the main board measure; the fit puts each within 0.0033 of its opening, with a limit of 0.012. It gives 69 positions, nearly all on the raised rear board and on the lower level: `lamp.100.1`, `lamp.101.1`, `lamp.113.1`, `lamp.114.1`, `lamp.115.1`, `lamp.14.1`, `lamp.15.1`, `lamp.20.1`, `lamp.21.1`, `lamp.30.1`, `lamp.31.1`, `lamp.36.1`, `lamp.37.1`, `lamp.4.1`, `lamp.46.1`, `lamp.5.1`, `lamp.52.1`, `lamp.53.1`, `lamp.56.1`, `lamp.62.1`, `lamp.65.1`, `lamp.66.1`, `lamp.67.1`, `lamp.68.1`, `lamp.69.1`, `lamp.70.1`, `lamp.81.1`, `lamp.82.1`, `lamp.83.1`, `lamp.84.1`, `lamp.85.1`, `lamp.86.1`, `lamp.97.1`, `lamp.98.1`, `lamp.99.1`, `solenoid.10.1`, `solenoid.13.1`, `solenoid.46.3`, `solenoid.48.3`, `switch.17.1`, `switch.17.2`, `switch.18.1`, `switch.19.1`, `switch.20.1`, `switch.21.1`, `switch.21.2`, `switch.22.1`, `switch.22.2`, `switch.23.1`, `switch.23.2`, `switch.24.1`, `switch.25.2`, `switch.26.2`, `switch.27.1`, `switch.27.2`, `switch.27.3`, `switch.28.1`, `switch.28.2`, `switch.28.3`, `switch.29.1`, `switch.29.2`, `switch.30.1`, `switch.30.2`, `switch.31.1`, `switch.31.2`, `switch.38.1`, `switch.38.2`, `switch.4.1`, `switch.8.1`. Each is confirmed by photographs of its board or, with its height, by the cameras below; the photographs of one board also fix the boards' other holes and sockets against these positions.

## Photographs of the boards

`tools/seeds/bally/elektra-1981-photo-register.json` registers photographs of real boards to the openings of the table's own playfield picture, and `tools/bally_board_register.py` checks every position against them with a limit of 0.02. The photographs are front-l (10 controls, leave-one-out error at most 0.0114), lower-c (30 controls, leave-one-out error at most 0.0048), lower-g-front (13 controls, leave-one-out error at most 0.0044), lower-g-middle (15 controls, leave-one-out error at most 0.0038), lower-g-rear (12 controls, leave-one-out error at most 0.0056), lower-h (30 controls, leave-one-out error at most 0.0053), lower-picture (26 controls, leave-one-out error at most 0.0089), main-a (62 controls, leave-one-out error at most 0.0115), main-a-front (64 controls, leave-one-out error at most 0.0111), main-b (61 controls, leave-one-out error at most 0.0058), main-c (59 controls, leave-one-out error at most 0.009), main-m (50 controls, leave-one-out error at most 0.0085), main-m-front (52 controls, leave-one-out error at most 0.0088), under-d (32 controls, leave-one-out error at most 0.0174), under-e (20 controls, leave-one-out error at most 0.0442), upper-a (22 controls, leave-one-out error at most 0.0055), upper-c (22 controls, leave-one-out error at most 0.0067), upper-f (22 controls, leave-one-out error at most 0.0078), upper-picture (22 controls, leave-one-out error at most 0.0069). They confirm 57 of the positions that Figure V gives and measure 106 more. A measured position is rounded to three decimals.

These positions lie outside the controls of a photograph and are accepted by the extrapolation rule of `docs/SPATIAL.md`:

- `placement.lamp.113.1`: lower-c: 0 beyond its controls, largest leave-one-out error 0.0049; lower-g-middle: 0.0162 beyond its controls, 2 controls held out over 0.0608, worst error 0.0023; the two boards agree within 0.0019.
- `placement.lamp.118.1`: lower-c: 0.0973 beyond its controls, 18 controls held out over 0.217, worst error 0.0077; lower-h: 0.0977 beyond its controls, 18 controls held out over 0.217, worst error 0.0179; the two boards agree within 0.0023.
- `placement.lamp.118.10`: lower-c: 0.061 beyond its controls, 11 controls held out over 0.1404, worst error 0.0061; lower-h: 0.0639 beyond its controls, 11 controls held out over 0.1404, worst error 0.004; the two boards agree within 0.0029.
- `placement.lamp.118.11`: lower-c: 0.0609 beyond its controls, 12 controls held out over 0.151, worst error 0.0043; lower-h: 0.0618 beyond its controls, 12 controls held out over 0.151, worst error 0.0045; the two boards agree within 0.0009.
- `placement.lamp.118.12`: lower-c: 0.0434 beyond its controls, 2 controls held out over 0.0973, worst error 0.0039; lower-h: 0.0463 beyond its controls, 2 controls held out over 0.0973, worst error 0.0033; the two boards agree within 0.0033.
- `placement.lamp.118.13`: lower-c: 0.0581 beyond its controls, 8 controls held out over 0.143, worst error 0.0023; lower-h: 0.0581 beyond its controls, 8 controls held out over 0.143, worst error 0.0047; the two boards agree within 0.0004.
- `placement.lamp.118.14`: lower-c: 0.0541 beyond its controls, 8 controls held out over 0.1176, worst error 0.0029; lower-h: 0.0541 beyond its controls, 8 controls held out over 0.1176, worst error 0.0049; the two boards agree within 0.0008.
- `placement.lamp.118.2`: lower-c: 0.0774 beyond its controls, 12 controls held out over 0.1608, worst error 0.0058; lower-h: 0.0774 beyond its controls, 12 controls held out over 0.1608, worst error 0.006; the two boards agree within 0.0021.
- `placement.lamp.118.4`: lower-c: 0.0418 beyond its controls, 2 controls held out over 0.0976, worst error 0.0043; lower-h: 0.0418 beyond its controls, 2 controls held out over 0.0976, worst error 0.0043; the two boards agree within 0.0042.
- `placement.lamp.118.5`: lower-c: 0.0419 beyond its controls, 2 controls held out over 0.0973, worst error 0.0041; lower-h: 0.0447 beyond its controls, 2 controls held out over 0.0973, worst error 0.003; the two boards agree within 0.0028.
- `placement.lamp.118.6`: lower-c: 0.0265 beyond its controls, 2 controls held out over 0.0976, worst error 0.0043; lower-h: 0.0276 beyond its controls, 2 controls held out over 0.0976, worst error 0.0043; the two boards agree within 0.0026.
- `placement.lamp.118.7`: lower-c: 0.0513 beyond its controls, 9 controls held out over 0.1115, worst error 0.004; lower-h: 0.0524 beyond its controls, 9 controls held out over 0.1115, worst error 0.0043; the two boards agree within 0.0011.
- `placement.lamp.118.8`: lower-c: 0.0452 beyond its controls, 2 controls held out over 0.0976, worst error 0.0043; lower-h: 0.0456 beyond its controls, 2 controls held out over 0.0976, worst error 0.0043; the two boards agree within 0.0016.
- `placement.lamp.118.9`: lower-c: 0.0749 beyond its controls, 12 controls held out over 0.151, worst error 0.0043; lower-h: 0.0756 beyond its controls, 13 controls held out over 0.1856, worst error 0.0047; the two boards agree within 0.0008.
- `placement.lamp.14.1`: upper-a: 0.078 beyond its controls, 3 controls held out over 0.176, worst error 0.0021; upper-f: 0.0816 beyond its controls, 3 controls held out over 0.176, worst error 0.0059; the two boards agree within 0.0049.
- `placement.lamp.30.1`: upper-a: 0.0245 beyond its controls, 2 controls held out over 0.145, worst error 0.0039; upper-f: 0.0253 beyond its controls, 2 controls held out over 0.145, worst error 0.0109; the two boards agree within 0.001.
- `placement.lamp.46.1`: upper-a: 0.0217 beyond its controls, 2 controls held out over 0.0485, worst error 0.0033; upper-f: 0.0217 beyond its controls, 2 controls held out over 0.0485, worst error 0.0037; the two boards agree within 0.0031.
- `placement.lamp.53.1`: upper-a: 0.0213 beyond its controls, 2 controls held out over 0.0976, worst error 0.0024; upper-f: 0.0213 beyond its controls, 2 controls held out over 0.0976, worst error 0.0029; the two boards agree within 0.0025.
- `placement.lamp.59.1`: main-a: 0.0886 beyond its controls, 24 controls held out over 0.1844, worst error 0.0039; main-b: 0.0886 beyond its controls, 24 controls held out over 0.1844, worst error 0.0049; the two boards agree within 0.0026.
- `placement.lamp.62.1`: upper-a: 0.0016 beyond its controls, 2 controls held out over 0.0302, worst error 0.004; upper-f: 0.0016 beyond its controls, 2 controls held out over 0.0302, worst error 0.0038; the two boards agree within 0.0013.
- `placement.lamp.63.1`: main-a: 0.0202 beyond its controls, 2 controls held out over 0.0486, worst error 0.0026; main-b: 0.0198 beyond its controls, 2 controls held out over 0.0486, worst error 0.0018; the two boards agree within 0.0016.
- `placement.lamp.63.13`: main-a: 0.002 beyond its controls, 2 controls held out over 0.0042, worst error 0.0012; main-b: 0.0046 beyond its controls, 3 controls held out over 0.0482, worst error 0.0015; the two boards agree within 0.0035.
- `placement.lamp.63.16`: main-a: 0.0019 beyond its controls, 2 controls held out over 0.0482, worst error 0.0016; main-b: 0.0015 beyond its controls, 2 controls held out over 0.0482, worst error 0.0028; the two boards agree within 0.0018.
- `placement.lamp.63.2`: main-a: 0.0488 beyond its controls, 5 controls held out over 0.1103, worst error 0.0039; main-b: 0.0488 beyond its controls, 5 controls held out over 0.1103, worst error 0.002; the two boards agree within 0.0015.
- `placement.lamp.63.25`: upper-a: 0.0076 beyond its controls, 2 controls held out over 0.0478, worst error 0.0029; upper-f: 0.01 beyond its controls, 2 controls held out over 0.0478, worst error 0.0027; the two boards agree within 0.004.
- `placement.lamp.63.26`: upper-a: 0.041 beyond its controls, 3 controls held out over 0.145, worst error 0.0039; upper-f: 0.041 beyond its controls, 3 controls held out over 0.145, worst error 0.0109; the two boards agree within 0.0024.
- `placement.lamp.63.27`: upper-a: 0.0579 beyond its controls, 4 controls held out over 0.1183, worst error 0.0029; upper-c: 0.0579 beyond its controls, 4 controls held out over 0.1183, worst error 0.0048; the two boards agree within 0.0008.
- `placement.lamp.63.34`: upper-a: 0.0009 beyond its controls, 2 controls held out over 0.0976, worst error 0.0034; upper-f: 0.0017 beyond its controls, 2 controls held out over 0.0976, worst error 0.0027; the two boards agree within 0.0037.
- `placement.lamp.63.36`: upper-a: 0.0747 beyond its controls, 10 controls held out over 0.1997, worst error 0.0149; upper-f: 0.0733 beyond its controls, 10 controls held out over 0.1997, worst error 0.0134; the two boards agree within 0.0014.
- `placement.lamp.63.37`: upper-a: 0.075 beyond its controls, 10 controls held out over 0.1997, worst error 0.0149; upper-f: 0.0737 beyond its controls, 10 controls held out over 0.1997, worst error 0.0134; the two boards agree within 0.0027.
- `placement.lamp.63.38`: upper-a: 0.0971 beyond its controls, 3 controls held out over 0.1949, worst error 0.0042; upper-f: 0.0982 beyond its controls, 4 controls held out over 0.1997, worst error 0.0097; the two boards agree within 0.0011.
- `placement.lamp.63.39`: upper-a: 0.0695 beyond its controls, 2 controls held out over 0.145, worst error 0.0041; upper-f: 0.0713 beyond its controls, 2 controls held out over 0.145, worst error 0.0114; the two boards agree within 0.002.
- `placement.lamp.63.8`: main-a: 0.0364 beyond its controls, 4 controls held out over 0.0812, worst error 0.0019; main-b: 0.035 beyond its controls, 4 controls held out over 0.0812, worst error 0.0024; the two boards agree within 0.0017.
- `placement.lamp.97.1`: lower-c: 0 beyond its controls, largest leave-one-out error 0.0049; lower-g-middle: 0.0246 beyond its controls, 4 controls held out over 0.0577, worst error 0.0028; the two boards agree within 0.0005.
- `placement.solenoid.17.1`: main-a: 0 beyond its controls, largest leave-one-out error 0.0115; main-c: 0.0526 beyond its controls, 7 controls held out over 0.1073, worst error 0.002; the two boards agree within 0.002.
- `placement.solenoid.46.1`: main-a: 0 beyond its controls, largest leave-one-out error 0.0115; main-b: 0.011 beyond its controls, 2 controls held out over 0.0544, worst error 0.0058; the two boards agree within 0.0042.
- `placement.solenoid.46.2`: upper-a: 0.0349 beyond its controls, 2 controls held out over 0.0976, worst error 0.0024; upper-f: 0.0354 beyond its controls, 2 controls held out over 0.0976, worst error 0.0034; the two boards agree within 0.0013.
- `placement.solenoid.48.1`: main-a: 0.011 beyond its controls, 2 controls held out over 0.0482, worst error 0.0016; main-b: 0.011 beyond its controls, 2 controls held out over 0.0482, worst error 0.0017; the two boards agree within 0.0036.
- `placement.solenoid.48.2`: upper-a: 0.0147 beyond its controls, 2 controls held out over 0.0766, worst error 0.0035; upper-f: 0.0151 beyond its controls, 2 controls held out over 0.0766, worst error 0.0077; the two boards agree within 0.0013.
- `placement.solenoid.48.3`: lower-c: 0.0273 beyond its controls, 2 controls held out over 0.0982, worst error 0.0041; lower-h: 0.0287 beyond its controls, 2 controls held out over 0.0982, worst error 0.0028; the two boards agree within 0.0014.
- `placement.solenoid.7.1`: main-a: 0.1053 beyond its controls, 24 controls held out over 0.2119, worst error 0.0113; main-b: 0.1166 beyond its controls, 30 controls held out over 0.2586, worst error 0.0048; the two boards agree within 0.0039.
- `placement.switch.1.1`: main-a: 0.1053 beyond its controls, 24 controls held out over 0.2119, worst error 0.0113; main-b: 0.1166 beyond its controls, 30 controls held out over 0.2586, worst error 0.0048; the two boards agree within 0.0039.
- `placement.switch.12.1`: main-a: 0.1069 beyond its controls, 17 controls held out over 0.2211, worst error 0.0047; main-c: 0.1069 beyond its controls, 16 controls held out over 0.2211, worst error 0.0023; the two boards agree within 0.0049.
- `placement.switch.17.1`: lower-c: 0.0273 beyond its controls, 2 controls held out over 0.0982, worst error 0.0041; lower-h: 0.0287 beyond its controls, 2 controls held out over 0.0982, worst error 0.0028; the two boards agree within 0.0014.
- `placement.switch.2.1`: main-b: 0.1074 beyond its controls, 26 controls held out over 0.2231, worst error 0.0047; main-c: 0.1122 beyond its controls, 29 controls held out over 0.2352, worst error 0.0037; the two boards agree within 0.0056.
- `placement.switch.2.2`: main-b: 0.1158 beyond its controls, 29 controls held out over 0.2331, worst error 0.0067; front-l: 0.0538 beyond its controls, 2 controls held out over 0.1216, worst error 0.0061; the two boards agree within 0.0069.
- `placement.switch.20.1`: upper-a: 0.0513 beyond its controls, 3 controls held out over 0.1183, worst error 0.0024; upper-f: 0.0484 beyond its controls, 2 controls held out over 0.0976, worst error 0.005; the two boards agree within 0.003.
- `placement.switch.24.1`: upper-a: 0.0213 beyond its controls, 2 controls held out over 0.0976, worst error 0.0024; upper-f: 0.0213 beyond its controls, 2 controls held out over 0.0976, worst error 0.0029; the two boards agree within 0.0025.
- `placement.switch.25.2`: lower-c: 0.0188 beyond its controls, 2 controls held out over 0.0934, worst error 0.0034; lower-h: 0.0184 beyond its controls, 2 controls held out over 0.0934, worst error 0.004; the two boards agree within 0.0015.
- `placement.switch.26.2`: lower-c: 0.0183 beyond its controls, 2 controls held out over 0.0973, worst error 0.0049; lower-h: 0.0188 beyond its controls, 2 controls held out over 0.0973, worst error 0.0058; the two boards agree within 0.0006.
- `placement.switch.27.1`: upper-a: 0.0016 beyond its controls, 2 controls held out over 0.0302, worst error 0.004; upper-f: 0.0016 beyond its controls, 2 controls held out over 0.0302, worst error 0.0038; the two boards agree within 0.0013.
- `placement.switch.28.1`: upper-a: 0.078 beyond its controls, 3 controls held out over 0.176, worst error 0.0021; upper-f: 0.0816 beyond its controls, 3 controls held out over 0.176, worst error 0.0059; the two boards agree within 0.0049.
- `placement.switch.28.2`: upper-a: 0.0245 beyond its controls, 2 controls held out over 0.145, worst error 0.0039; upper-f: 0.0253 beyond its controls, 2 controls held out over 0.145, worst error 0.0109; the two boards agree within 0.001.
- `placement.switch.28.3`: upper-a: 0.0217 beyond its controls, 2 controls held out over 0.0485, worst error 0.0033; upper-f: 0.0217 beyond its controls, 2 controls held out over 0.0485, worst error 0.0037; the two boards agree within 0.0031.
- `placement.switch.32.1`: upper-a: 0.065 beyond its controls, 10 controls held out over 0.1997, worst error 0.0149; upper-f: 0.0657 beyond its controls, 10 controls held out over 0.1997, worst error 0.0134; the two boards agree within 0.0011.
- `placement.switch.32.2`: upper-a: 0.0672 beyond its controls, 10 controls held out over 0.1997, worst error 0.0149; upper-f: 0.0675 beyond its controls, 10 controls held out over 0.1997, worst error 0.0134; the two boards agree within 0.0018.
- `placement.switch.38.1`: upper-a: 0.0976 beyond its controls, 6 controls held out over 0.2099, worst error 0.0055; upper-f: 0.0991 beyond its controls, 6 controls held out over 0.2099, worst error 0.0059; the two boards agree within 0.0023.

Landmarks of the bare wood, measured by the same rules on at least two boards. Pages whose controls end too early use some of them as controls:

- `landmark.left-slot-front` (0.062, 0.559).
- `landmark.left-slot-rear` (0.087, 0.398): main-a: 0 beyond its controls, largest leave-one-out error 0.0115; main-m: 0.0582 beyond its controls, 10 controls held out over 0.1271, worst error 0.0069; the two boards agree within 0.0054.
- `landmark.left-step` (0.061, 0.921): main-a: 0.1558 beyond its controls, 37 controls held out over 0.3203, worst error 0.0119; main-m: 0.1639 beyond its controls, 36 controls held out over 0.3468, worst error 0.0167; the two boards agree within 0.0093.
- `landmark.left-wire-hole` (0.105, 0.933): main-a: 0.1557 beyond its controls, 37 controls held out over 0.3203, worst error 0.0119; main-m: 0.1612 beyond its controls, 35 controls held out over 0.327, worst error 0.015; the two boards agree within 0.0073.
- `landmark.right-wire-hole` (0.838, 0.973): main-a: 0.139 beyond its controls, 34 controls held out over 0.3168, worst error 0.0113; main-m: 0.2112 beyond its controls, 36 controls held out over 0.4336, worst error 0.0175; the two boards agree within 0.002.
- `landmark.front-right-corner` (0.909, 1.004): main-a-front: 0.0759 beyond its controls, 2 controls held out over 0.2018, worst error 0.0115; main-m-front: 0.0777 beyond its controls, 2 controls held out over 0.2109, worst error 0.0033; the two boards agree within 0.0029.
- `landmark.upper-slot-left` (0.36, 0.075).
- `landmark.upper-slot-right` (0.549, 0.044).

The page under-e owes its largest leave-one-out error to the step in the board's left edge, which lies far beyond the other controls once it is left out; no other control of that page misses by more than the limit.

## Parts that stand above a board, and the boards in place

`tools/seeds/bally/elektra-1981-cameras.json` solves the cameras of four photographs of assembled playfields from inserts, stars, slots and socket holes on all three levels. They show the raised and the lower board where they belong in the machine, so they also test the frame that Figure V gives. A fifth photograph, of a main board out of its machine, shows the five left targets. With a limit of 0.02:

| Part | Place | Height | From the recorded position | Read error (px) | Worst case | Worst mixture | Heights |
|---|---|---|---|---|---|---|---|
| spinner-plate-left | 0.13, 0.341 | 76 | gives the position | 2.9 | 0.008 | 0.006 | 65 to 82 |
| spinner-plate-right | 0.769, 0.38 | 62 | gives the position | 4.2 | 0.012 | 0.007 | 56 to 72 |
| target-left-1 | 0.069, 0.539 | 25 | 0.006 | 1.0 | 0.01 | 0.009 | 19 to 34 |
| target-left-2 | 0.073, 0.508 | 25 | 0.005 | 3.2 | 0.014 | 0.009 | 16 to 34 |
| target-left-3 | 0.08, 0.478 | 29 | 0.006 | 2.0 | 0.014 | 0.01 | 19 to 35 |
| target-left-4 | 0.081, 0.443 | 16 | 0.004 | 1.8 | 0.014 | 0.008 | 11 to 24 |
| target-left-5 | 0.084, 0.413 | 21 | 0.001 | 4.7 | 0.025 | 0.01 | 12 to 31 |
| target-lower-1 | 0.262, 0.528 | -63 | 0.005 | 20.2 | 0.018 | 0.009 | -67 to -52 |
| target-lower-2 | 0.281, 0.502 | -53 | 0.006 | 11.2 | 0.014 | 0.008 | -60 to -47 |
| target-lower-2x | 0.459, 0.437 | -71 | gives the position | 4.0 | 0.008 | 0.005 | -81 to -66 |
| target-lower-3 | 0.302, 0.47 | -57 | 0.007 | 7.6 | 0.012 | 0.008 | -64 to -55 |
| target-lower-4 | 0.612, 0.469 | -58 | 0.011 | 2.1 | 0.017 | 0.014 | -63 to -47 |
| target-lower-5 | 0.63, 0.497 | -56 | 0.008 | 4.1 | 0.016 | 0.013 | -63 to -46 |
| target-lower-6 | 0.65, 0.528 | -58 | 0.005 | 4.2 | 0.014 | 0.012 | -69 to -50 |
| target-middle-1 | 0.393, 0.298 | 16 | 0.013 | 2.0 | 0.018 | 0.016 | 8 to 23 |
| target-middle-2 | 0.456, 0.308 | 32 | 0.005 | 2.1 | 0.01 | 0.008 | 24 to 37 |
| target-middle-3 | 0.515, 0.307 | 27 | 0.009 | 6.1 | 0.018 | 0.011 | 17 to 33 |
| target-top-1 | 0.398, 0.08 | 104 | 0.006 | 2.8 | 0.017 | 0.013 | 98 to 116 |
| target-top-2 | 0.459, 0.062 | 92 | 0.006 | 6.1 | 0.024 | 0.009 | 88 to 107 |
| target-top-3 | 0.514, 0.057 | 99 | 0.007 | 3.2 | 0.018 | 0.012 | 95 to 108 |

The last four columns test how much a place owes to the lens and to the reads. Every camera is solved again with a focal length 5% shorter and longer than its best one, each with and without distortion, and every part is located with all combinations of these cameras. Every part was read twice on every photograph, the second time without knowledge of the first reads. The read error is the largest distance between the two reads of the part on one photograph, and at least one pixel. The worst case is the largest distance from the recorded position with all reads of the part moved by that error at once, in the worst directions. The worst mixture is the largest one over every mixture of the two sets of reads, and the heights are those of the mixtures. No part comes out more than 6 units below or 90 above its own board.

These parts fail the worst case, so no position rests on their cameras:

- target-left-5, up to 0.025 away: the slot of the bare board gives the position, and Figure V confirms it.
- target-top-2, up to 0.024 away: Figure V gives the position, and the slot of the bare board confirms it.
- The flipper shafts, which are therefore not in the table. The upper left one, which two photographs show, came out up to .091 away with reads moved by two pixels, and the heights of all five changed by 45 to 120 units with the lens alone. Each shaft is placed on photographs of two bare boards.

## Targets that share a slot

The five left targets stand in one long slot of the main board, and the three upper targets in one of the raised board. Bare boards show both slots. Their ends, measured on at least two boards each, are `landmark.left-slot-front` (0.062, 0.559), `landmark.left-slot-rear` (0.087, 0.398), `landmark.upper-slot-left` (0.36, 0.075), `landmark.upper-slot-right` (0.549, 0.044). The targets of a row are alike and Figure V draws them at even distances, so each stands in the middle of its share of the slot:

| Target | Its share of the slot | From Figure V's drawing |
|---|---|---|
| `switch.33.1` | 0.065, 0.543 | 0.0153 |
| `switch.34.1` | 0.069, 0.511 | 0.0148 |
| `switch.35.1` | 0.074, 0.479 | 0.0146 |
| `switch.36.1` | 0.079, 0.446 | 0.0137 |
| `switch.37.1` | 0.084, 0.414 | 0.0136 |
| `switch.21.1` | 0.392, 0.07 | 0.0144 |
| `switch.22.1` | 0.455, 0.059 | 0.0113 |
| `switch.23.1` | 0.518, 0.049 | 0.0086 |

The slot gives the positions of the left targets. Figure V draws all five about .015 further right, outside its own controls, while the cameras put them within .006 of the slot's shares. The upper targets keep the positions that Figure V gives. On the photographs used, separate readings of an end are at most 3 pixels apart. Both readings had a small, dark photograph of a third main board (playfield-c) without enlargement and put the left slot's front end there about 20 pixels too far to the rear, .026 of the board; those reads are not used. Enlarged and brightened, that photograph shows both ends within two pixels of where the register expects them. That look knew the expected place, so it is no measurement either.

## Which lamp is under which insert

The insert texts and the names on the manual's lamp sheets settle most lamps. As a check, all but two of the 66 lights that the known-working table binds to a playfield lamp number lie nearest that lamp's socket, at most 0.0184 away; the lights of lamps 69 and 101 lie at each other's sockets (next section). The table draws the parts on the raised board with one offset of (0.007, 0.027), which the check removes. Lamp 51 has no light in the table; its insert prints SPECIAL WHEN LIT and is the only bonus insert left over.

Lamps 9 and 25 (A and B ELEKTRA) are backbox lamps. Both scripts light the shooter-lane rollover stars with them, and the known-working script lights the lower-level stars with 102 and 118. Those are proxies and give no position.

The stars of the six rollover buttons on the raised board bear no numbers. The lamp sheet puts #1 (lamp 14) in the left lane, whose three buttons are switch 28. In every retained playing run the ROM moves one lit star around the closed ring #1 to #6 and back to #1, in either direction, and in the short animation that it plays after power-up and when a game starts it runs one light over #4, #5, #6 and another over #1, #2, #3, one step later, as two units of three. Two units of three with #1 in the left lane are the left lane for #1 to #3 and the right lane for #4 to #6, and a ring without jumps needs #3 beside #4 and #6 beside #1 at the ends of the lanes. That leaves one choice, whether #1 is at the front or at the rear of the left lane. Both scripts have it at the front, and the project takes runtime bindings from the known-working script; no photograph retained here shows the wires of these sockets well enough to read them.

## The right side of the lower level

The arrow inserts of the lower level print 1, 2, 3 from front to rear on the left and 4, 5, 6 from rear to front on the right. Figure V numbers the right targets 29, 30, 31 from front to rear instead, and both tables bind the right targets and arrows that way, which puts #4 and #6 at each other's places. Photographs of two real machines settle it. The wires at the sockets and at the targets are those that the manual's sheets give to the numbers printed on the inserts, and on the left side, where nothing is in doubt, they agree too:

| Photograph | Place | Wire seen | Code | Recorded there | Confidence |
|---|---|---|---|---|---|
| underside-d | socket of the rear left arrow | orange | 70 | `lamp.100.1` | medium |
| underside-d | socket of the front right arrow | dark with white bands | 25 | `lamp.101.1` | medium |
| underside-d | socket of the front left arrow | black | 80 | `lamp.68.1` | medium |
| underside-d | socket of the rear right arrow | white with green | 54 | `lamp.69.1` | medium |
| underside-d | socket of the middle left arrow | white with orange | 57 | `lamp.84.1` | medium |
| underside-d | socket of the middle right arrow | green with yellow | 43 | `lamp.85.1` | medium |
| underside-d | return at the front left target | plain brown | 60 | `switch.21.2` | low |
| underside-d | return at the middle left target | white with brown | 56 | `switch.22.2` | low |
| underside-d | return at the rear left target | brown with white bands | 65 | `switch.23.2` | low |
| underside-d | return at the rear right target | plain brown | 60 | `switch.29.2` | low |
| underside-d | return at the middle right target | white with brown | 56 | `switch.30.2` | medium |
| underside-d | return at the front right target | brown with white bands | 65 | `switch.31.2` | medium |
| lamps-lit-o-1 | return at the front right target | brown with white bands | 65 | `switch.31.2` | high |

A second reading of the same enlargements, made without the recorded wires, found the same colours at all six arrows and at the middle and front right targets, except that it left open whether the tracer at the middle right arrow is cream or yellow. It could not read the returns of the other four targets, so those rest on one reading; the front right target alone, with 65 and not 60, already excludes the order of Figure V.

The definition therefore has switch 29 and lamp 69 at the rear and switch 31 and lamp 101 at the front. The ROM lights 69, 85 and 101 for 29, 30 and 31. A table that exchanges both pairs therefore still lights the arrow beside the target that was hit, and only the printed numbers give the error away.

## General illumination

No sheet counts the bulbs. The 39 placements of lamp output 63 and the 14 of 118 are the sockets that belong to no lamp circuit: 24 on the main board, 15 on the raised rear board and 14 on the lower one. The register finds each on photographs of at least two boards.

## Projections

- one reset coil placed at the middle between the openings of its two in-line drop targets: `solenoid.12`
- slingshot coils placed at the middle between the slots of the slingshot's two switches, where the kicker arm works: `solenoid.8`, `solenoid.9`
- saucer coils placed at the holes of their saucers: `solenoid.10`, `solenoid.11`, `solenoid.13`
- outhole kicker placed at the low end of the ball trough, where its arm meets the ball: `solenoid.7`
- right outlane gate placed at the hole of the gate's shaft: `solenoid.17`
- flipper outputs placed at the shafts of their flippers; the end-of-stroke contacts of the lower pair at the same shafts: `solenoid.46`, `solenoid.48`, `switch.17`
- shared addresses: one placement per physical contact: `switch.2`, `switch.17`, `switch.21`, `switch.22`, `switch.23`, `switch.25`, `switch.26`, `switch.27`, `switch.28`, `switch.29`, `switch.30`, `switch.31`, `switch.32`, `switch.38`, `switch.39`, `switch.40`
- the credit indicator placed at the wire hole beside its bracket: `lamp.59`

Retained evidence: `manuals/by-machine/bally.elektra.1981/` for the manual and the photographs in `pinside/`; `vpx-sources/bally/elektra-1981/vpu-2.0.7/` for the table and its extraction; `review-artifacts/elektra-1981/photo-reads/` for the complete readings of the photographs with the readers' instructions, and `photo-reads-second/` beside it, with the manifest `53efea2b7864c87407b82b4495910f97ffa8e44af2a13ab567cb1e9f93679a4d`, for the second readings.
