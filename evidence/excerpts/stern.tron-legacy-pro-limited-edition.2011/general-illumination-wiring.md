# TRON Legacy general illumination wiring

Source: Tron-Manual.pdf, PDF page 94, handwritten page mark `Y3`, Playfield Wiring, General Illumination Circuit Detailed Wiring Diagram. The page names no edition.

| Circuit | Map mark | Connector (fuse) | Wires | Location | Bulbs |
| --- | --- | --- | --- | --- | --- |
| 1 | B | J15-P6 to J15-P1 (Fuse F1) | BRN-WHT to WHT-BRN | Upper Left/Middle Playfield X10 | 10 ea. #44 Bulb. `Note: Various Colors, see Page 62 for Part Numbers` |
| 2 | Y | J15-P7 to J15-P2 (Fuse F2) | YELLOW to WHT-YEL | Lower Left Playfield X7 | 6 ea. #44 Bulb, 1 ea. #555 Bulb |
| 3 | G | J15-P8 to J15-P3 (Fuse F3) | GREEN to WHT-GRN | Backpanel X10 + US Coin Door X2 (Euro X3) | 10 ea. #44 Bulb, 2 ea. #555 Bulb |
| 4 | V | J15-P9 to J15-P4 (Fuse F4) | VIOLET to WHT-VIO | Right Playfield X10 | 9 ea. #44 Bulb, 1 ea. #555 Bulb |

Printed notes: `* G.I. Bulb quantities may change during production.` `Note: GI above P/F is #555 Bulb` beside circuits 2 and 4.

Fuses F1 to F4 are each `5A 250V SLO-BLO`. The four circuits share `G.I. RELAY RLY1` (`FRL264`) on `I/O Power Driver PCB (520-5249-00)`. Its `RELAY DRIVER` is `Q44` (`MMBT3904`), fed by `U21` (`74HCT273 DATA LATCH`). J14 pins 1-3 are `YEL` and pins 4-6 `YEL-WHT`, from the transformer's 5.7 VAC secondary.

The drawing shows the underside with the apron end at the top. Heavy lines divide it into a lower left area Y, an upper left and middle area B, and a right area V that reaches the rear right corner. Two boxes point at the slingshots: `Above Playfield: G.I. In Light Reflector on Left Slingshot Plastic.` with mark Y, and `Above Playfield: G.I. In Light Reflector on Right Slingshot Plastic.` with mark V. Circled Y and V marks stand at bulbs of both lower areas, and two V marks stand near the rear right corner; area B carries none. A rear view of the back panel shows a row of ten G marks, `GIs on rear Back Panel (X10)`.

The Pro's own back panel assembly (PDF page 28) has six of these sockets, not ten.
