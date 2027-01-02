# SlugFest first-model spatial evidence

Status: **partial**. Coordinates use x left 0/right 1 and y rear 0/front 1.

Exact retained VPX SHA-256: `c75825c0c39fcd89cc9d6c7c60d18fe3257e2c0a07a6321f43306c6d8e244424`. Embedded script: `162f1067a1c0c1f72509b69cde2dc9381f26ccb425f56830e1c8792041fa1f25`.
Factory operations manual: `94d1bce9eaca3dd1b8df72d66050edba3310afdffd86a2a8927ceffb86b9820a`. Extraction manifest: `3e31614714de9b6d84f5817b5188c73ae1536f4165015f98329f12eda0c91730` (3636 files, 741886310 bytes).
Photographs and reads: `review-artifacts/williams.slugfest-l-1.1991/playfield-2027`, manifest `07a9cd670429483985f3f2c40bb0a9334693a306affe68a09f990da30d2caf0b`.

The manifests are reproducible with tools/build_external_evidence_manifest.py. It sorts every POSIX relative filename case-sensitively, records byte size and SHA-256, and hashes compact sorted-key UTF-8 JSON with a final LF. Only its own manifest pair is excluded.

Table objects are normalized as x=raw_x/1100, y=raw_y/2000, rounded to six places. Measured positions use the board of the factory drawing: its sides are x=0 and 1, its front edge y=1 and the corners of its curved rear edge y=0.175. `evidence/excerpts/williams.slugfest-l-1.1991/spatial-method.md` describes the method.

- The table's insert lights and flasher lights are reference candidates only. The photographs replace them: up to 0.049 apart, most at the outer ends of the third insert row.
- Home plate, lamp 68, rests on one picture that encloses it and on the factory drawing. Lamps 12-18 rest on two pictures of different machines fitted a little beyond their controls.
- GI strings 0, 1, 2 and 4, the bleachers, the control panel and the display are cabinet or backbox parts and have no playfield position; no cabinet object is clamped onto the playfield.
- No registration anchor, baked-mesh primitive origin, Flasher sprite or lightmap receiver is used as a physical placement.

## Inserts

Each insert is measured on one picture; the other columns give its distance there from the drawing and from the other pictures. The limit is 0.025.

| Lamp | x,y | Measured on | Distances | Rests on |
| --- | --- | --- | --- | --- |
| 12 | 0.112,0.182 | overlay-back | factory drawing 0.0019; underside-a 0.0119; underside-c 0.0135; front-a 0.0048; front-c 0.0034; lit-board 0.0051 | two pictures, extrapolated (overlay-back: 0.0525 beyond its controls, 4 controls held out over 0.1328, worst error 0.0057; front-c: 0.0537 beyond its controls, 4 controls held out over 0.1328, worst error 0.0086; the two pictures differ by 0.0034) |
| 13 | 0.241,0.168 | overlay-back | factory drawing 0.003; underside-b 0.0196; underside-c 0.0041; front-a 0.0007; front-c 0.0015; lit-board 0.0017 | two pictures, extrapolated (overlay-back: 0.003 beyond its controls, 2 controls held out over 0.0509, worst error 0.004; front-c: 0.0038 beyond its controls, 2 controls held out over 0.0509, worst error 0.0055; the two pictures differ by 0.0015) |
| 14 | 0.371,0.16 | overlay-back | factory drawing 0.0037; underside-a 0.0071; underside-b 0.0112; underside-c 0.0012; front-a 0.003; front-c 0.0014; lit-board 0.0009 | two pictures, extrapolated (overlay-back: 0.0039 beyond its controls, 2 controls held out over 0.0094, worst error 0.0047; front-c: 0.0039 beyond its controls, 2 controls held out over 0.0094, worst error 0.0027; the two pictures differ by 0.0014) |
| 15 | 0.499,0.157 | overlay-back | factory drawing 0.0042; underside-a 0.0043; underside-b 0.0049; underside-c 0.0014; front-a 0.003; front-c 0.0019; lit-board 0.002 | two pictures, extrapolated (overlay-back: 0.0022 beyond its controls, 2 controls held out over 0.0099, worst error 0.0043; front-c: 0.0022 beyond its controls, 2 controls held out over 0.0099, worst error 0.0027; the two pictures differ by 0.0019) |
| 16 | 0.628,0.16 | overlay-back | factory drawing 0.0036; underside-a 0.0202; underside-b 0.0093; front-a 0.0019; front-c 0.0019; lit-board 0.0011 | two pictures, extrapolated (overlay-back: 0.0036 beyond its controls, 2 controls held out over 0.0093, worst error 0.0045; front-c: 0.0036 beyond its controls, 2 controls held out over 0.0093, worst error 0.0025; the two pictures differ by 0.0019) |
| 17 | 0.756,0.168 | overlay-back | factory drawing 0.0019; underside-a 0.0077; underside-b 0.0112; underside-c 0.0089; front-a 0.0015; front-c 0.0028; lit-board 0.0006 | two pictures, extrapolated (overlay-back: 0.0032 beyond its controls, 2 controls held out over 0.0508, worst error 0.0038; front-c: 0.0043 beyond its controls, 2 controls held out over 0.0508, worst error 0.006; the two pictures differ by 0.0028) |
| 18 | 0.884,0.182 | overlay-back | factory drawing 0.0021; underside-a 0.0079; underside-b 0.0124; underside-c 0.0066; front-a 0.0017; front-c 0.0042; lit-board 0.0012 | two pictures, extrapolated (overlay-back: 0.0518 beyond its controls, 4 controls held out over 0.136, worst error 0.0061; front-c: 0.0559 beyond its controls, 4 controls held out over 0.1368, worst error 0.0068; the two pictures differ by 0.0042) |
| 22 | 0.135,0.225 | overlay-back | factory drawing 0.0041; underside-b 0.0156; underside-c 0.0078; front-a 0.0027; front-c 0.0012; lit-board 0.0019 | enclosed by controls |
| 23 | 0.257,0.213 | overlay-back | factory drawing 0.0009; underside-a 0.0081; underside-c 0.0024; front-a 0.0026; front-c 0.0023; lit-board 0.0014 | enclosed by controls |
| 24 | 0.377,0.204 | overlay-back | factory drawing 0.0008; underside-c 0.002; front-a 0.0009; front-c 0.002; lit-board 0.0005 | enclosed by controls |
| 25 | 0.499,0.202 | overlay-back | factory drawing 0.0039; underside-b 0.0123; underside-c 0.0115; front-a 0.0031; front-c 0.0032; lit-board 0.0008 | enclosed by controls |
| 26 | 0.619,0.204 | overlay-back | factory drawing 0.0012; underside-b 0.0041; front-a 0.0023; front-c 0.0035; lit-board 0.001 | enclosed by controls |
| 27 | 0.74,0.212 | overlay-back | factory drawing 0.001; underside-a 0.0095; underside-b 0.0057; underside-c 0.009; front-a 0.0019; front-c 0.003; lit-board 0.0019 | enclosed by controls |
| 28 | 0.859,0.224 | overlay-back | factory drawing 0.0026; underside-a 0.0044; underside-b 0.0067; front-a 0.0025; front-c 0.0021; lit-board 0.0022 | enclosed by controls |
| 32 | 0.16,0.269 | overlay-back | factory drawing 0.004; underside-c 0.0029; front-a 0.001; front-c 0.0018; lit-board 0.0019 | enclosed by controls |
| 33 | 0.272,0.257 | overlay-back | factory drawing 0.0016; underside-a 0.0074; underside-b 0.0068; front-a 0.0024; front-c 0.0018; lit-board 0.0025 | enclosed by controls |
| 34 | 0.385,0.249 | overlay-back | factory drawing 0.0017; underside-a 0.0022; underside-b 0.0051; front-a 0.0009; front-c 0.0027; lit-board 0.0021 | enclosed by controls |
| 35 | 0.499,0.247 | overlay-back | factory drawing 0.0025; underside-b 0.0145; front-a 0.0021; front-c 0.0029; lit-board 0.0006 | enclosed by controls |
| 36 | 0.611,0.249 | overlay-back | factory drawing 0.0012; front-a 0.0013; front-c 0.0029; lit-board 0.002 | enclosed by controls |
| 37 | 0.724,0.257 | overlay-back | factory drawing 0.0025; underside-b 0.0072; front-a 0.0026; front-c 0.0033; lit-board 0.004 | enclosed by controls |
| 38 | 0.836,0.268 | overlay-back | factory drawing 0.0042; underside-a 0.0072; underside-b 0.0121; front-a 0.0022; front-c 0.0038; lit-board 0.0034 | enclosed by controls |
| 41 | 0.374,0.815 | bare-board | factory drawing 0.0132; overlay-back 0.0065; underside-a 0.0065; underside-b 0.0023; underside-c 0.01; lit-board 0.0074 | enclosed by controls |
| 42 | 0.336,0.788 | bare-board | factory drawing 0.0121; overlay-back 0.0071; underside-a 0.0026; underside-b 0.0053; underside-c 0.0085; lit-board 0.002 | enclosed by controls |
| 43 | 0.297,0.761 | bare-board | factory drawing 0.0093; overlay-back 0.0062; underside-a 0.0031; underside-b 0.0043; underside-c 0.0064; lit-board 0.0022 | enclosed by controls |
| 44 | 0.259,0.734 | bare-board | factory drawing 0.0082; overlay-back 0.0103; underside-a 0.0024; underside-b 0.0021; underside-c 0.0064; lit-board 0.0072 | enclosed by controls |
| 45 | 0.219,0.707 | bare-board | factory drawing 0.0062; overlay-back 0.0007; underside-a 0.0032; underside-b 0.0037; underside-c 0.004; lit-board 0.0033 | enclosed by controls |
| 46 | 0.18,0.68 | bare-board | factory drawing 0.0062; overlay-back 0.0037; underside-a 0.0034; underside-b 0.0052; underside-c 0.0048; lit-board 0.002 | enclosed by controls |
| 47 | 0.14,0.654 | bare-board | factory drawing 0.006; overlay-back 0.0078; underside-a 0.0069; underside-c 0.0086; lit-board 0.0083 | enclosed by controls |
| 48 | 0.093,0.622 | underside-a | factory drawing 0.0091; bare-board 0.0026; overlay-back 0.0069; underside-b 0.006; underside-c 0.0034; front-a 0.0142; front-c 0.0099; lit-board 0.0044 | enclosed by controls |
| 51 | 0.12,0.58 | overlay-back | factory drawing 0.0075; bare-board 0.004; underside-a 0.0053; underside-b 0.0144; underside-c 0.0049; lit-board 0.0041 | enclosed by controls |
| 52 | 0.166,0.553 | overlay-back | factory drawing 0.0061; bare-board 0.009; underside-a 0.0101; underside-b 0.0073; underside-c 0.0076; lit-board 0.0076 | enclosed by controls |
| 53 | 0.201,0.526 | overlay-back | factory drawing 0.0016; bare-board 0.0061; underside-a 0.0103; underside-b 0.0133; underside-c 0.0048; lit-board 0.0029 | enclosed by controls |
| 54 | 0.241,0.511 | overlay-back | factory drawing 0.0078; bare-board 0.0046; underside-c 0.0038; lit-board 0.0023 | enclosed by controls |
| 55 | 0.296,0.495 | overlay-back | factory drawing 0.0063; bare-board 0.0018; lit-board 0.0013 | enclosed by controls |
| 56 | 0.355,0.48 | overlay-back | factory drawing 0.0032; bare-board 0.0023; underside-a 0.0133; lit-board 0.0082 | enclosed by controls |
| 57 | 0.416,0.472 | overlay-back | factory drawing 0.0054; bare-board 0.0049; lit-board 0.0036 | enclosed by controls |
| 58 | 0.496,0.464 | overlay-back | factory drawing 0.001; bare-board 0.0066; front-a 0.0109; front-c 0.0127; lit-board 0.0077 | enclosed by controls |
| 61 | 0.58,0.469 | overlay-back | factory drawing 0.0055; bare-board 0.0095; underside-a 0.0159; underside-b 0.0143; lit-board 0.0074 | enclosed by controls |
| 62 | 0.641,0.481 | overlay-back | factory drawing 0.0088; bare-board 0.0075; underside-a 0.0062; underside-b 0.008; underside-c 0.0052; lit-board 0.0015 | enclosed by controls |
| 63 | 0.699,0.489 | overlay-back | factory drawing 0.009; bare-board 0.0086; underside-a 0.0109; underside-b 0.0103; underside-c 0.0073; lit-board 0.0071 | enclosed by controls |
| 64 | 0.748,0.503 | overlay-back | factory drawing 0.0145; bare-board 0.0124; underside-a 0.0124; underside-b 0.0131; underside-c 0.0097; lit-board 0.0061 | enclosed by controls |
| 65 | 0.792,0.524 | overlay-back | factory drawing 0.0166; bare-board 0.0131; underside-b 0.0152; underside-c 0.0152; lit-board 0.0045 | enclosed by controls |
| 66 | 0.835,0.55 | overlay-back | factory drawing 0.0138; bare-board 0.0109; underside-a 0.0104; underside-b 0.0097; underside-c 0.0123; lit-board 0.0037 | enclosed by controls |
| 67 | 0.868,0.579 | overlay-back | factory drawing 0.0142; bare-board 0.0101; underside-a 0.0116; underside-b 0.0054; underside-c 0.0036; lit-board 0.0056 | enclosed by controls |
| 68 | 0.498,0.901 | bare-board | factory drawing 0.0107; lit-board 0.0138 | one picture and the factory drawing |
| 71 | 0.861,0.653 | bare-board | factory drawing 0.0128; overlay-back 0.0063; underside-a 0.0055; underside-b 0.0096; underside-c 0.0022; lit-board 0.004 | enclosed by controls |
| 72 | 0.82,0.681 | bare-board | factory drawing 0.008; overlay-back 0.0064; underside-a 0.0053; underside-b 0.0108; underside-c 0.0041; lit-board 0.0033 | enclosed by controls |
| 73 | 0.78,0.708 | bare-board | factory drawing 0.0046; overlay-back 0.0033; underside-a 0.0066; underside-b 0.0067; underside-c 0.0061; lit-board 0.0029 | enclosed by controls |
| 74 | 0.741,0.735 | bare-board | factory drawing 0.0036; overlay-back 0.0072; underside-a 0.0069; underside-b 0.0082; underside-c 0.0063; lit-board 0.0036 | enclosed by controls |
| 75 | 0.702,0.762 | bare-board | factory drawing 0.0046; overlay-back 0.0079; underside-a 0.008; underside-b 0.0081; underside-c 0.0057; lit-board 0.0035 | enclosed by controls |
| 76 | 0.662,0.789 | bare-board | factory drawing 0.0087; overlay-back 0.0137; underside-a 0.0077; underside-b 0.0078; underside-c 0.0069; lit-board 0.0073 | enclosed by controls |
| 77 | 0.622,0.815 | bare-board | factory drawing 0.0111; overlay-back 0.0176; underside-a 0.0043; underside-b 0.0054; underside-c 0.0109; lit-board 0.0127 | enclosed by controls |
| 78 | 0.896,0.623 | underside-a | factory drawing 0.0028; bare-board 0.0153; overlay-back 0.0156; underside-b 0.003; underside-c 0.0053; front-a 0.0095; front-c 0.012; lit-board 0.0165 | enclosed by controls |

| Picture | Controls | Largest residual | Largest leave-one-out error |
| --- | --- | --- | --- |
| bare-board | 36 | 0.0158 | 0.0181 |
| overlay-back | 56 | 0.0172 | 0.0189 |
| underside-a | 42 | 0.0214 | 0.0496 |
| underside-b | 45 | 0.0192 | 0.0584 |
| underside-c | 38 | 0.0171 | 0.0183 |
| front-a | 24 | 0.0095 | 0.0113 |
| front-c | 24 | 0.011 | 0.0131 |
| lit-board | 53 | 0.02 | 0.0245 |

## Parts below the board

Mixed is the distance over the lenses and both readers, which decides; the limit is 0.03. Worst is the largest single difference. Height is in table units, negative below the board.

| Part | x,y | Height | Pictures | Mixed | Worst | Inside the controls | Confirmed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bat-coil | 0.193,0.912 | -49 | 3 | 0.013 | 0.034 | yes | yes |
| pitch-motor | 0.374,0.566 | -110 | 3 | 0.007 | 0.02 | yes | yes |
| ramp-motor | 0.272,0.355 | -66 | 3 | 0.011 | 0.069 | yes | yes |
| front-switch | 0.548,0.969 | -78 | 3 | 0.014 | 0.021 | yes | yes |
| rear-switch | 0.616,0.154 | -123 | 3 | 0.017 | 0.036 | no | no |
| tilt-front | 0.171,0.97 | -19 | 3 | 0.019 | 0.03 | yes | yes |
| tilt-side | 0.075,0.801 | -20 | 2 | 0.009 | 0.017 | yes | yes |
| magnet | 0.498,0.744 | 16 | 2 | 0.018 | 0.041 | yes | yes |
| pitch-opto | 0.367,0.624 | -53 | 3 | 0.008 | 0.017 | yes | yes |
| ramp-opto | 0.495,0.378 | -68 | 2 | 0.031 | 0.051 | yes | no |

## Target board drawing on the table's contacts

| Switch | Drawing | Table |
| --- | --- | --- |
| 41 | 0.119,0.171 | 0.117106,0.159426 |
| 42 | 0.244,0.154 | 0.244591,0.155535 |
| 43 | 0.371,0.148 | 0.372295,0.154143 |
| 44 | 0.5,0.146 | 0.5,0.15375 |
| 45 | 0.63,0.147 | 0.627705,0.154143 |
| 46 | 0.761,0.157 | 0.755409,0.155535 |
| 47 | 0.875,0.171 | 0.882894,0.161176 |

## Positions that stay observed

- switch.41: Left Target Panel. The position is the table's card face. Pictures of the raised panel agree with it only to 0.02-0.03, and the switch wire behind the card is not visible.
- switch.42: Target Panel 2 Left. The position is the table's card face. Pictures of the raised panel agree with it only to 0.02-0.03, and the switch wire behind the card is not visible.
- switch.43: Target Panel 3 Left. The position is the table's card face. Pictures of the raised panel agree with it only to 0.02-0.03, and the switch wire behind the card is not visible.
- switch.44: Center Target Panel. The position is the table's card face. Pictures of the raised panel agree with it only to 0.02-0.03, and the switch wire behind the card is not visible.
- switch.45: Target Panel 3 Right. The position is the table's card face. Pictures of the raised panel agree with it only to 0.02-0.03, and the switch wire behind the card is not visible.
- switch.46: Target Panel 2 Right. The position is the table's card face. Pictures of the raised panel agree with it only to 0.02-0.03, and the switch wire behind the card is not visible.
- switch.47: Right Target Panel. The position is the table's card face. Pictures of the raised panel agree with it only to 0.02-0.03, and the switch wire behind the card is not visible.
- switch.51: Back Row Trough. Seen on three undersides that agree, but it lies just outside the controls, so nothing bounds the error there.
- switch.55: Ramp Timing Opto. Seen on two undersides, but the result moves by more than the limit of 0.03 with the lens.
- switch.61: Left Grandstand Return. Laid on the table's target contacts from the assembly drawing; no picture shows the part together with enough known points to confirm it.
- switch.62: Middle Grandstand Return. Laid on the table's target contacts from the assembly drawing; no picture shows the part together with enough known points to confirm it.
- switch.63: Right Grandstand Return. Laid on the table's target contacts from the assembly drawing; no picture shows the part together with enough known points to confirm it.
- solenoid.20: Left Ramp Flasher. One picture of one machine shows the lamp; the undersides of three others hide the socket.
- solenoid.25: Center Ramp Flasher. One picture of one machine shows the lamp; the undersides of three others hide the socket.
- solenoid.26: Right Ramp Flasher. One picture of one machine shows the lamp; the undersides of three others hide the socket.
- gi.3: GI Outfield. Laid on the table's target contacts from the assembly drawing; no picture shows the part together with enough known points to confirm it.

## Table objects

The insert lights follow script bindings (AllLamps plus TimerInterval), not names alone.

| Device | Object | Raw x,y | Normalized x,y | Evidence role |
| --- | --- | --- | --- | --- |
| pinmame.output.lamp 12 | L12 | 128.34807,411.8434 | 0.11668,0.205922 | candidate insert reference (not bulb) |
| pinmame.output.lamp 13 | L13 | 268.36258,377.8383 | 0.243966,0.188919 | candidate insert reference (not bulb) |
| pinmame.output.lamp 14 | L14 | 408.84988,361.83655 | 0.371682,0.180918 | candidate insert reference (not bulb) |
| pinmame.output.lamp 15 | L15 | 549.84064,347.3418 | 0.499855,0.173671 | candidate insert reference (not bulb) |
| pinmame.output.lamp 16 | L16 | 689.36066,361.8449 | 0.626692,0.180922 | candidate insert reference (not bulb) |
| pinmame.output.lamp 17 | L17 | 829.8746,386.33853 | 0.754431,0.193169 | candidate insert reference (not bulb) |
| pinmame.output.lamp 18 | L18 | 970.35,416.836 | 0.882136,0.208418 | candidate insert reference (not bulb) |
| pinmame.output.lamp 22 | L22 | 129.05472,490.32263 | 0.117322,0.245161 | candidate insert reference (not bulb) |
| pinmame.output.lamp 23 | L23 | 268.6066,464.914 | 0.244188,0.232457 | candidate insert reference (not bulb) |
| pinmame.output.lamp 24 | L24 | 409.56232,438.8287 | 0.372329,0.219414 | candidate insert reference (not bulb) |
| pinmame.output.lamp 25 | L25 | 549.8379,423.11588 | 0.499853,0.211558 | candidate insert reference (not bulb) |
| pinmame.output.lamp 26 | L26 | 690.0738,438.8332 | 0.62734,0.219417 | candidate insert reference (not bulb) |
| pinmame.output.lamp 27 | L27 | 830.10614,464.92065 | 0.754642,0.23246 | candidate insert reference (not bulb) |
| pinmame.output.lamp 28 | L28 | 971.06354,490.33072 | 0.882785,0.245165 | candidate insert reference (not bulb) |
| pinmame.output.lamp 32 | L32 | 128.60995,569.4217 | 0.116918,0.284711 | candidate insert reference (not bulb) |
| pinmame.output.lamp 33 | L33 | 270.05002,541.8272 | 0.2455,0.270914 | candidate insert reference (not bulb) |
| pinmame.output.lamp 34 | L34 | 409.1689,515.1429 | 0.371972,0.257571 | candidate insert reference (not bulb) |
| pinmame.output.lamp 35 | L35 | 549.84467,505.6144 | 0.499859,0.252807 | candidate insert reference (not bulb) |
| pinmame.output.lamp 36 | L36 | 689.6662,515.14307 | 0.626969,0.257572 | candidate insert reference (not bulb) |
| pinmame.output.lamp 37 | L37 | 830.55945,541.8229 | 0.755054,0.270911 | candidate insert reference (not bulb) |
| pinmame.output.lamp 38 | L38 | 970.10944,569.41815 | 0.881918,0.284709 | candidate insert reference (not bulb) |
| pinmame.output.lamp 41 | L41 | 397.75,1614 | 0.361591,0.807 | candidate insert reference (not bulb) |
| pinmame.output.lamp 42 | L42 | 357.9,1540 | 0.325364,0.77 | candidate insert reference (not bulb) |
| pinmame.output.lamp 43 | L43 | 304.775,1481.25 | 0.277068,0.740625 | candidate insert reference (not bulb) |
| pinmame.output.lamp 44 | L44 | 261.375,1429.75 | 0.237614,0.714875 | candidate insert reference (not bulb) |
| pinmame.output.lamp 45 | L45 | 236.42499,1390.5 | 0.214932,0.69525 | candidate insert reference (not bulb) |
| pinmame.output.lamp 46 | L46 | 194.75,1338 | 0.177045,0.669 | candidate insert reference (not bulb) |
| pinmame.output.lamp 47 | L47 | 164.075,1293 | 0.149159,0.6465 | candidate insert reference (not bulb) |
| pinmame.output.lamp 48 | L48 | 103.175,1236.5 | 0.093795,0.61825 | candidate insert reference (not bulb) |
| pinmame.output.lamp 51 | L51 | 162.325,1163.5 | 0.147568,0.58175 | candidate insert reference (not bulb) |
| pinmame.output.lamp 52 | L52 | 190.625,1112.75 | 0.173295,0.556375 | candidate insert reference (not bulb) |
| pinmame.output.lamp 53 | L53 | 238.875,1084.75 | 0.217159,0.542375 | candidate insert reference (not bulb) |
| pinmame.output.lamp 54 | L54 | 285.7,1050 | 0.259727,0.525 | candidate insert reference (not bulb) |
| pinmame.output.lamp 55 | L55 | 350.025,1001 | 0.318205,0.5005 | candidate insert reference (not bulb) |
| pinmame.output.lamp 56 | L56 | 403.375,989.75 | 0.366705,0.494875 | candidate insert reference (not bulb) |
| pinmame.output.lamp 57 | L57 | 456.875,967 | 0.415341,0.4835 | candidate insert reference (not bulb) |
| pinmame.output.lamp 58 | L58 | 551.475,975 | 0.501341,0.4875 | candidate insert reference (not bulb) |
| pinmame.output.lamp 61 | L61 | 641.25,973.25 | 0.582955,0.486625 | candidate insert reference (not bulb) |
| pinmame.output.lamp 62 | L62 | 712.825,985.5 | 0.648023,0.49275 | candidate insert reference (not bulb) |
| pinmame.output.lamp 63 | L63 | 754.175,1007.5 | 0.685614,0.50375 | candidate insert reference (not bulb) |
| pinmame.output.lamp 64 | L64 | 817.10004,1026 | 0.742818,0.513 | candidate insert reference (not bulb) |
| pinmame.output.lamp 65 | L65 | 853.025,1069.75 | 0.775477,0.534875 | candidate insert reference (not bulb) |
| pinmame.output.lamp 66 | L66 | 904.275,1115.5 | 0.822068,0.55775 | candidate insert reference (not bulb) |
| pinmame.output.lamp 67 | L67 | 947.025,1167 | 0.860932,0.5835 | candidate insert reference (not bulb) |
| pinmame.output.lamp 68 | L68 | 549.675,1762.25 | 0.499705,0.881125 | candidate insert reference (not bulb) |
| pinmame.output.lamp 71 | L71 | 946.47504,1308 | 0.860432,0.654 | candidate insert reference (not bulb) |
| pinmame.output.lamp 72 | L72 | 895.97504,1343 | 0.814523,0.6715 | candidate insert reference (not bulb) |
| pinmame.output.lamp 73 | L73 | 861.47504,1395 | 0.783159,0.6975 | candidate insert reference (not bulb) |
| pinmame.output.lamp 74 | L74 | 817.97504,1447.5 | 0.743614,0.72375 | candidate insert reference (not bulb) |
| pinmame.output.lamp 75 | L75 | 783.75,1489.75 | 0.7125,0.744875 | candidate insert reference (not bulb) |
| pinmame.output.lamp 76 | L76 | 747.875,1531.5 | 0.679886,0.76575 | candidate insert reference (not bulb) |
| pinmame.output.lamp 77 | L77 | 701.75,1591.25 | 0.637955,0.795625 | candidate insert reference (not bulb) |
| pinmame.output.lamp 78 | L78 | 994.55,1236.75 | 0.904136,0.618375 | candidate insert reference (not bulb) |
| pinmame.input.switch 41 | CardFaceContact1 | 128.817,318.8519 | 0.117106,0.159426 | target-face projection |
| pinmame.input.switch 42 | CardFaceContact2 | 269.05,311.06952 | 0.244591,0.155535 | target-face projection |
| pinmame.input.switch 43 | CardFaceContact3 | 409.525,308.28525 | 0.372295,0.154143 | target-face projection |
| pinmame.input.switch 44 | CardFaceContact4 | 550,307.5 | 0.5,0.15375 | target-face projection |
| pinmame.input.switch 45 | CardFaceContact5 | 690.475,308.28525 | 0.627705,0.154143 | target-face projection |
| pinmame.input.switch 46 | CardFaceContact6 | 830.95,311.06952 | 0.755409,0.155535 | target-face projection |
| pinmame.input.switch 47 | CardFaceContact7 | 971.183,322.3519 | 0.882894,0.161176 | target-face projection |
| pinmame.output.solenoid 20 | Flasher20 | 346,798 | 0.314545,0.399 | candidate flasher Light center |
| pinmame.output.solenoid 25 | Flasher25 | 551,634 | 0.500909,0.317 | candidate flasher Light center |
| pinmame.output.solenoid 26 | Flasher26 | 761,798 | 0.691818,0.399 | candidate flasher Light center |
