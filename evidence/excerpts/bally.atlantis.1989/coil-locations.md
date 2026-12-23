# Atlantis coil location drawing

- Source: `Bally_1989_Atlantis_Manual.pdf` (SHA-256 `5fbee7fff133969ad30f594ed6cd4040a7dbd6ad1703127c75eafe454d0042b2`), PDF page 121 (printed 6-25).
- Region: the crop beside this file, `coil-locations.webp`, is the whole drawing at the scan's own resolution. Pixel positions are in the full page scan (5072 x 3276); the crop starts at 2200, 860.
- Frame corners: top left [2324, 984], top right [3069, 977], bottom left [2324, 2545], bottom right [3058, 2545].
- Callout numbers are the coil table's.

| Number | Mark | Scan pixel | Normalized x, y |
|---|---|---|---|
| 1 (public) | symbol | 2787, 1145 | 0.622, 0.106 |
| 3 (public) | leader_end | 2387, 1352 | 0.085, 0.236 |
| 4 (public) | symbol | 2708, 1338 | 0.517, 0.229 |
| 5 (public) | symbol | 2784, 1474 | 0.620, 0.316 |
| 6 (public) | symbol | 2863, 1337 | 0.726, 0.229 |
| 7 (public) | leader_end | 2473, 2072 | 0.202, 0.697 |
| 8 (public) | leader_end | 2853, 2066 | 0.717, 0.694 |
| 9 (public) | symbol | 2658, 2332 | 0.454, 0.864 |
| 10 (public) | leader_end | 2365, 1284 | 0.055, 0.192 |
| 11 (public) | symbol | 2584, 1135 | 0.350, 0.098 |
| 12 (public) | leader_end | 2975, 2378 | 0.886, 0.893 |
| 14 (public) | leader_end | 2795, 2510 | 0.641, 0.978 |
| 18 (public) | leader_end | 2484, 1185 | 0.215, 0.130 |
| 46 (public) | moving_part | 2782, 2275 | 0.622, 0.828 |
| 48 (public) | moving_part | 2529, 2275 | 0.279, 0.827 |

Coil 2, the drop target reset, takes the midpoint of the bank as the switch location drawing shows it:

| Number | Mark | Scan pixel | Normalized x, y |
|---|---|---|---|
| 2 (public) | mechanism | 1154, 1226 | 0.571, 0.384 |

Moving part: the points for 46 and 48 are the flipper pivots. The assembly drawings on PDF page 78 (printed 5-6) mount each coil beside its pivot.
