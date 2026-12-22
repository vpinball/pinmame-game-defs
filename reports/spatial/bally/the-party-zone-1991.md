# Spatial Audit — The Party Zone (Bally 1991)

- Machine ID: `bally.the-party-zone.1991`
- Promotion decision: **keep_partial** (`coverage.status = partial`)
- Source VPX: `2090989069_PartyZone(1991)SG1bsoNMod.vpx` (SHA-256 `845c85bdbea1dbe526f992e17770da0d480d5a757a4ed090d16e9771bb67a649`)
- Embedded script SHA-256: `a9038a3385630233e873b8a35914545e3a261714babbd25d5dcf75b680bcff85`
- Extraction: `bally/the-party-zone-1991/2090989069_PartyZone(1991)SG1bsoNMod` (827 files, 140480443 bytes, manifest SHA-256 `6d94999ab4c5c5e3810008f54c641f55fda70a7790cdc60d878e3264e95db43e`)
- Playfield bounds: `left=0.0 top=0.0 right=952.0 bottom=2024.0`

## Placement Summary

- Switches placed: **43** (including projected Head Optos 51-53 at `Primitive.pDJHead`)
- Solenoids and flashers placed: **20** (including Flupper dome bases `Flasherbase2` for Sol 18 and `Flasherbase1` for Sol 21)
- Matrix lamps placed: **3** (jet bumper cap lamps 75-77)
- G.I. bulb-mesh placements: **22** (11 on Left Playfield G.I. string 1, 11 unique on Right Playfield G.I. string 2)
- Total playfield placements: **88** (all `observed`)
- Insert overlays documented for reference (not published as placements): **55**

## Remaining Spatial Blockers

- Trough switches 76-78 are modeled inside a virtual cvpmBallStack (bsTrough) with no individual VPX switch objects.
- 55 playfield matrix lamps (11-74, 81-82, 86) are insert overlays without bulb meshes in the retained VPX; Comic lamps 83-85 use parked Flasher sprites.
- 8 playfield flasher circuits (17, 19, 20, 22, 25, 26, 27, 28) use non-bulb-mesh glow Light objects only.
- Red Playfield G.I. (string 0, aGiRed) has no bulb-mesh lights, and playfield G.I. strings 1-2 have no factory G.I. location drawing to validate socket counts.
- All table placements remain observed pending a factory-drawing callout validation pass.

## Insert Overlays (Reference Only, Not Published)

| Lamp | Object | Raw x, y | Normalized x, y |
| --- | --- | --- | --- |
| 11 | `gameitems/Light.li11.json` | 265.54, 775.84 | 0.278931, 0.383322 |
| 12 | `gameitems/Light.li12.json` | 204.94, 874.80 | 0.215268, 0.432215 |
| 13 | `gameitems/Light.li13.json` | 433.35, 1766.06 | 0.455201, 0.872558 |
| 14 | `gameitems/Light.li14.json` | 169.62, 774.32 | 0.17817, 0.382569 |
| 15 | `gameitems/Light.li15.json` | 320.14, 1577.48 | 0.336287, 0.779386 |
| 16 | `gameitems/Light.li16.json` | 608.49, 453.25 | 0.639175, 0.223939 |
| 17 | `gameitems/Light.li17.json` | 618.55, 517.02 | 0.649734, 0.255445 |
| 18 | `gameitems/Light.li18.json` | 626.33, 577.04 | 0.657913, 0.285101 |
| 21 | `gameitems/Light.li21.json` | 798.64, 1039.90 | 0.838903, 0.513785 |
| 22 | `gameitems/Light.li22.json` | 725.05, 1148.33 | 0.761605, 0.567355 |
| 23 | `gameitems/Light.li23.json` | 676.07, 1221.67 | 0.710158, 0.603593 |
| 24 | `gameitems/Light.li24.json` | 625.00, 1302.14 | 0.656511, 0.643349 |
| 25 | `gameitems/Light.li25.json` | 413.08, 290.10 | 0.433904, 0.143328 |
| 26 | `gameitems/Light.li26.json` | 325.61, 122.16 | 0.342031, 0.060355 |
| 27 | `gameitems/Light.li27.json` | 412.83, 122.57 | 0.433648, 0.06056 |
| 28 | `gameitems/Light.li28.json` | 500.05, 122.37 | 0.525264, 0.060457 |
| 31 | `gameitems/Light.li31.json` | 679.21, 678.30 | 0.713459, 0.33513 |
| 32 | `gameitems/Light.li32.json` | 625.48, 793.28 | 0.657014, 0.391936 |
| 33 | `gameitems/Light.li33.json` | 568.32, 914.06 | 0.59697, 0.451612 |
| 34 | `gameitems/Light.li34.json` | 192.32, 972.13 | 0.202015, 0.480299 |
| 35 | `gameitems/Light.li35.json` | 186.47, 1024.10 | 0.19587, 0.50598 |
| 36 | `gameitems/Light.li36.json` | 180.32, 1075.19 | 0.189409, 0.53122 |
| 37 | `gameitems/Light.li37.json` | 173.94, 1128.20 | 0.182708, 0.557412 |
| 38 | `gameitems/Light.li38.json` | 168.77, 1177.19 | 0.177283, 0.581616 |
| 41 | `gameitems/Light.li41.json` | 302.23, 963.46 | 0.317473, 0.476017 |
| 42 | `gameitems/Light.li42.json` | 454.89, 1573.88 | 0.477828, 0.77761 |
| 43 | `gameitems/Light.li43.json` | 436.79, 1525.40 | 0.458811, 0.753654 |
| 44 | `gameitems/Light.li44.json` | 417.31, 1471.56 | 0.438351, 0.727056 |
| 45 | `gameitems/Light.li45.json` | 395.20, 1407.62 | 0.415129, 0.695466 |
| 46 | `gameitems/Light.li46.json` | 372.54, 1341.08 | 0.391327, 0.662588 |
| 47 | `gameitems/Light.li47.json` | 344.80, 1265.33 | 0.362181, 0.625163 |
| 48 | `gameitems/Light.li48.json` | 314.71, 1183.45 | 0.330575, 0.584707 |
| 51 | `gameitems/Light.li51.json` | 231.41, 492.80 | 0.243074, 0.243477 |
| 52 | `gameitems/Light.li52.json` | 255.35, 588.14 | 0.268228, 0.290584 |
| 53 | `gameitems/Light.li53.json` | 272.00, 647.65 | 0.285714, 0.319985 |
| 54 | `gameitems/Light.li54.json` | 284.91, 696.67 | 0.299275, 0.344206 |
| 55 | `gameitems/Light.li55.json` | 598.08, 1007.36 | 0.62824, 0.497708 |
| 56 | `gameitems/Light.li56.json` | 540.58, 1028.85 | 0.567838, 0.508327 |
| 57 | `gameitems/Light.li57.json` | 602.44, 1075.45 | 0.63282, 0.531348 |
| 58 | `gameitems/Light.li58.json` | 536.57, 1094.55 | 0.56362, 0.540785 |
| 61 | `gameitems/Light.li61.json` | 331.22, 796.43 | 0.347918, 0.393495 |
| 62 | `gameitems/Light.li62.json` | 492.81, 795.67 | 0.517657, 0.39312 |
| 63 | `gameitems/Light.li63.json` | 411.89, 893.54 | 0.432655, 0.441472 |
| 64 | `gameitems/Light.li64.json` | 411.09, 1004.79 | 0.431819, 0.496436 |
| 65 | `gameitems/Light.li65.json` | 530.70, 1358.76 | 0.557453, 0.671326 |
| 66 | `gameitems/Light.li66.json` | 524.26, 1315.50 | 0.550698, 0.649952 |
| 67 | `gameitems/Light.li67.json` | 515.93, 1264.06 | 0.541948, 0.624534 |
| 68 | `gameitems/Light.li68.json` | 506.73, 1204.57 | 0.532276, 0.595144 |
| 71 | `gameitems/Light.li71.json` | 566.99, 587.78 | 0.595573, 0.290405 |
| 72 | `gameitems/Light.li72.json` | 548.01, 649.91 | 0.57564, 0.321101 |
| 73 | `gameitems/Light.li73.json` | 535.66, 696.69 | 0.56267, 0.344214 |
| 74 | `gameitems/Light.li74.json` | 623.47, 370.13 | 0.654901, 0.182869 |
| 81 | `gameitems/Light.li81.json` | 60.26, 1357.41 | 0.063301, 0.670659 |
| 82 | `gameitems/Light.li82.json` | 804.47, 1353.57 | 0.845036, 0.668759 |
| 86 | `gameitems/Light.li86.json` | 412.76, 783.69 | 0.433573, 0.387198 |
