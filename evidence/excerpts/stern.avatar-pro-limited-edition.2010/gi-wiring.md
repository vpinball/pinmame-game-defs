# Avatar Pro/LE G.I. wiring

Source: Avatar-Manual.pdf, PDF page 39 (printed y 5), General Illumination Circuit Detailed Wiring Diagram.

One relay on the I/O Power Driver board (`G.I. RELAY RLY1`, FRL264, driven by latch U21 output Q0 through R150 and Q44) switches the 5.7VAC feed of all four fused circuits.

| Circuit | Mark on the plan | Fuse | Connector | Wires | Location as printed | Bulbs drawn on the circuit |
| ---: | --- | --- | --- | --- | --- | --- |
| 1 | B | F1 5A | J15-P6 to J15-P1 | BRN-WHT to WHT-BRN | Upper Left/Middle Playfield X10 | #1, #2 ... #10, 10 ea. #44 Bulb; `Note: Various Colors, see Page 62 for Part Numbers.` |
| 2 | Y | F2 5A | J15-P7 to J15-P2 | YELLOW to WHT-YEL | Lower Left Playfield X7 | #1, #2 ... #7, 6 ea. #44 Bulb and 1 ea. #555 Bulb; `Note: GI above P/F is #555 Bulb.` |
| 3 | G | F3 5A | J15-P8 to J15-P3 | GREEN to WHT-GRN | Backpanel X10 + US Coin Door X2 (Euro X3) | 10 ea. #44 Bulb; through the coin door harness connector 2 ea. #555 Bulb, #3 ... #12 |
| 4 | V | F4 5A | J15-P9 to J15-P4 | VIOLET to WHT-VIO | Right Playfield X10 | #1, #2 ... #10, 9 ea. #44 Bulb and 1 ea. #555 Bulb; `Note: GI above P/F is #555 Bulb.` |

Footnote to the last bulb of every circuit: `* G.I. Bulb quantities may change during production.`

The `Backpanel X10` of circuit 3 disagrees with the panel's own assembly (PDF page 20) and with a photograph of a stripped Pro, which both show four bulbs. No other source counts the bulbs of circuits 1, 2 and 4 on the board.

The plan at the left of the page shows the playfield from below, mirrored left to right. Plain round sockets are general illumination; sockets drawn with arms are the nine flash lamps fitted in the board (Q20, Q22, Q23, Q25, Q26, Q28 twice, Q29 and Q32). The same plan draws the motors and brackets that hang below the board.
