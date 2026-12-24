# Monopoly — General Illumination Circuit

Transcribed from `manual.pdf` (Stern *Monopoly* game manual, 169-page scan), PDF page 110 (printed page 93), "General Illumination Circuit Detailed Wiring Diagram". The crop
`gi-wiring.webp` shows the page. The playfield is a `Bottom of Playfield Shown as if leaning up against the Backbox.`: the front edge is at the
top and left stays left.

- Relay drive on the I/O Power Driver board 520-5137-01: U206 74HCT273, R254 1K, Q200 2N3904 `RELAY DRIVER`, D229 1N4004, relay coil 20v DC.
- Supply: `G.I. 5.7v AC INPUT FROM XFRMR`, YEL on J14-P1 to P3 and YEL-WHT on J14-P4 to P6.
- The relay switches the YEL leg, which goes through the fuses to J15-P1 to P4. The YEL-WHT leg goes straight to J15-P6 to P9. Fuses `5A 250v SLO-BLO`.

| Circuit | Letter | Fuse | Common transformer leg | Switched, fused leg | Printed location and quantity |
| --- | --- | --- | --- | --- | --- |
| 1 | B | F24 | BRN-WHT J15-P6 | WHT-BRN J15-P1 | In Cabinet. (Light Bd. X10), 10 ea. #44 Bulb |
| 2 | Y | F25 | YEL J15-P7 | WHT-YEL J15-P2 | Right & Middle Playfield X9, 9 ea. #44 Bulb |
| 3 | G | F26 | GRN J15-P8 | WHT-GRN J15-P3 | Bottom Left Playfield X5, 5 ea. #44 Bulb + Coin Door X2, 2 ea. #555 Bulb |
| 4 | V | F27 | VIO J15-P9 | WHT-VIO J15-P4 | Upper Playfield X8, 8 ea. #44 Bulb |

- `* G.I. Bulb quantities may change during production.`
- `This Edge is "Upper Playfield". Bottom Assemblies Not Shown for clarity.`
