# Transformers general illumination wiring

Source: Transformers-Manual.pdf, PDF page 102 (printed Y3), "Playfield Wiring", "General Illumination Circuit Detailed Wiring Diagram". The page stands in the section that both editions share. The image is its left half: the playfield from below ("Bottom of Playfield shown as if leaning up against the Backbox") and the rear view of the back panel. Heavy lines divide the playfield into the areas Y, V and B.

## Circuits

| Letter | Circuit | Common | Fused | Fuse | Wires (common to fused) | Location, as printed | Bulbs, as printed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| B | 1 | J15-P6 | J15-P1 | F1 | BRN-WHT to WHT-BRN | Upper Left/Middle Playfield X10 | 10 ea. #44 Bulb; "Note: Various Colors, see Page 62 for Part Numbers." |
| Y | 2 | J15-P7 | J15-P2 | F2 | YELLOW to WHT-YEL | Lower Left Playfield X7 | 6 ea. #44 Bulb, 1 ea. #555 Bulb; "Note: GI above P/F is #555 Bulb." |
| G | 3 | J15-P8 | J15-P3 | F3 | GREEN to WHT-GRN | Backpanel X10 + US Coin Door X2 (Euro X3) | 10 ea. #44 Bulb, 2 ea. #555 Bulb (On Coin Door, YEL-WHT and YEL past the wiring harness connector) |
| V | 4 | J15-P9 | J15-P4 | F4 | VIOLET to WHT-VIO | Right Playfield X10 | 9 ea. #44 Bulb, 1 ea. #555 Bulb; "Note: GI above P/F is #555 Bulb." |

"* G.I. Bulb quantities may change during production."

J15 pin 5 is the key. Pins 6 to 9 are joined on the board and go straight to J14 pins 4 to 6 (YEL-WHT). Pins 1 to 4 each come from their own fuse, and the relay feeds the four fuses from J14 pins 1 to 3 (YEL).

## Supply and switching, "Partial View I/O Power Driver PCB (520-5249-00)"

- Transformer PRI-103.5-115-207-230V 50/60Hz 750VA CLASS 130 EPBO; secondary 5.7V AC to J14: pins 1, 2, 3 YEL; pins 4, 5, 6 YEL-WHT.
- G.I. RELAY RLY1 (FRL264), coil on +20VDC, driven by Q44 (MMBT3904) through R150 (1K) from output Q0 of the data latch U21 (74HCT273).
- Fuses F1 to F4, each 5A 250V SLO-BLO, each with an indicator: L9 to L12 (AP2012EC LED), D50 to D53 (1N4148), R14 to R17 (680).
