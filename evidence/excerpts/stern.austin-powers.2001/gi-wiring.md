# Austin Powers — General Illumination Circuit Detailed Wiring Diagram

Transcribed from `Stern_2001_Austin_Powers_Manual_with_paginated_schematics.pdf`, PDF page 107 (printed page 93,
"General Illumination Circuit Detailed Wiring Diagram"). Accompanied by `gi-wiring.webp` (born-digital 158 dpi
colour crop; colour is preserved because the four GI circuits are colour-coded B, Y, G, V on the playfield map).

## Relay and Power Supply

- I/O Power Driver Board `520-5137-01`: `U206` (`74HCT273`, D0 -> 1Q pin 2) drives `R254` (1K) -> `Q200` (`2N3904`) -> G.I. Relay (`FRL264D024/02CK`, diode `D229` `1N4004`).
- Transformer secondary 5.7v AC feeds `J14` pins 1-3 (`YEL`) and pins 4-6 (`YEL-WHT`).
- Four 5A 250v Slo-Blo fuses (`F24`-`F27`) feed `J15` output strings.

## Four General Illumination Circuits

| Circuit | Badge | Wires & Connector | Fuse | Location as printed | Bulbs as printed |
| --- | --- | --- | --- | --- | --- |
| Circuit 1 | `B` | `BRN-WHT` (`J15-P6`) to `WHT-BRN` (`J15-P1`) | F24 | In Cabinet. (Light Bd. X10) | 10 ea. `#44 Bulb` (Various Colors) |
| Circuit 2 | `Y` | `YEL` (`J15-P7`) to `WHT-YEL` (`J15-P2`) | F25 | Upper Left Playfield X14 | 14 ea. `#44 Bulb` |
| Circuit 3 | `G` | `GRN` (`J15-P8`) to `WHT-GRN` (`J15-P3`) | F26 | Bottom Playfield X10 + Coin Door X2 | 10 ea. `#44 Bulb` (playfield) + 2 ea. `#555 Bulb` (Coin Door, `YEL-WHT`/`YEL`) |
| Circuit 4 | `V` | `VIO` (`J15-P9`) to `WHT-VIO` (`J15-P4`) | F27 | Upr. & Mid. Right Playfield X12, Above Playfield Spotlight X1 | 12 ea. `#44 Bulb` + 1 ea. `#555 Bulb` (Above Playfield Spotlight on Rt. Ramp) |

Total physical GI bulbs printed on diagram: 10 (backbox/light board) + 14 (upper-left playfield) + 10 (bottom playfield) + 2 (coin door) + 12 (upper/mid right playfield) + 1 (above-playfield spotlight on right ramp) = **49 bulbs** (37 playfield, 10 backbox light board, 2 coin door). Note printed at bottom: `* G.I. Bulb quantities may change during production. Note: GI above P/F is #555 Bulb`.

Orientation note on the diagram: "Bottom of Playfield Shown as if leaning up against the Backbox" and "This Edge is 'Upper Playfield'. Bottom Assemblies Not Shown for clarity." (vertically inverted relative to player view).
