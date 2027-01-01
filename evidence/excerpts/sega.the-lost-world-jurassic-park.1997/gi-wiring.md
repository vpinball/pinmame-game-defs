# The Lost World: Jurassic Park — General Illumination Wiring

Transcribed from `Sega_Jurassic_Park_The_Lost_World_manual.pdf` (Sega *The Lost World: Jurassic Park* game manual, 146 scanned pages), PDF page 104, printed page 89, "General Illumination Detailed Wiring Diagram". The crop `gi-wiring.webp` shows the page.

| Circuit | Fuse | Pins | Wires | Loc. | Qty. |
| --- | --- | --- | --- | --- | --- |
| 1 | F24 | J15-P6 to J15-P1 | BRN/WHT to WHT/BRN | Playfield Upper Rt. | 7 Ea. #44 Bulbs |
| 2 | F25 | J15-P7 to J15-P2 | YEL to WHT/YEL | Playfield Left Side | 9 Ea. #44 Bulbs |
| 3 | F26 | J15-P8 to J15-P3 | GRN to WHT/GRN | Playfield Lower Rt./ Slingshots/Coin Door | 13 Ea. #44 Bulbs |
| 4 | F27 | J15-P9 to J15-P4 | VIO to WHT/VIO | Playfield Upper Left | 9 Ea. #44 Bulbs |

- Relay drive: data latch U206 74HCT273, R254 1K, transistor Q200 `RELAY DRIVER`, diode D229 1N4004, `20 VDC`. `I/O POWER DRIVER BOARD 520-5137-01`.
- J14 pins 1 to 3 YEL, pins 4 to 6 YEL/WHT, `G.I. 6.3 VAC INPUT FROM TRANSFORMER`. The relay switches the YEL leg; the four fuses, `5A 250v SLO-BLOs`, follow it.
