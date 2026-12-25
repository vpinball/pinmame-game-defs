# Corvette: general-illumination sockets and their wires

Read on the wired undersides in the closed Pinside advertisements 167047, 172814, 175014, 186698, 192390 and 205805 (named here as advertisement and picture number). The holes are named as in `tools/seeds/bally/corvette-1994-photo-register.json`, whose frame is the retained table's playfield picture (2048 x 4096 pixels). The solenoid table gives string 1 (public GI 0) the wire Wht-Brn, string 2 (public GI 1) Wht-Org, string 3 (public GI 2) Wht-Yel and string 4 (public GI 3) Wht-Grn, and the ROM's T.6 prints the same wires with the plain colour as the second of each pair. On the undersides the pairs that reach the sockets have these colours and are thicker than the lamp-matrix wires. Thin plain yellow jumpers join neighbouring sockets on every string. A jumper names no string by itself.

The pairs settle which part of the playfield each string lights. String 1 feeds the rear left with its two pairs, string 2 the right side and the rear right, string 3 the front left and string 4 the front right, as the manual and the ROM name them. The retained table drives its light collections the other way round, front for strings 1 and 2 and rear for strings 3 and 4.

## Sockets with a string

| Hole | Emitter | Pictures that show the socket | Wires there |
| --- | --- | --- | --- |
| G.I. 1 socket hole beside the engine, rear left | gi.string-1.emitter.1 | 172814-20, 186698-16, 192390-00, 205805-35 | 172814-20, 192390-00: brown and white-brown |
| G.I. 1 socket hole beside the engine, rear right | gi.string-1.emitter.2 | 167047-22, 172814-20, 186698-16, 192390-00, 205805-35 | plain yellow jumpers to the neighbouring sockets |
| G.I. 1 socket hole beside the engine, middle | gi.string-1.emitter.3 | 167047-22, 172814-20, 186698-16, 205805-35 | plain yellow jumpers to the neighbouring sockets |
| G.I. 1 socket hole beside the engine, front | gi.string-1.emitter.4 | 167047-22, 172814-20, 186698-16, 205805-35 | plain yellow jumpers to the neighbouring sockets |
| G.I. 1 socket hole behind the upper left flipper | gi.string-1.emitter.5 | 167047-22, 175014-26, 186698-16, 192390-00, 205805-35 | 205805-35, 175014-26, 167047-22: brown and white-brown |
| G.I. 1 socket at the front end of the oval slot | gi.string-1.emitter.6 | 167047-22, 186698-16, 192390-00, 205805-35 | plain yellow jumper from the socket behind it |
| G.I. 2 socket hole at the right standup target | gi.string-2.emitter.1 | 167047-22, 172814-21, 175014-26, 205805-35 | 205805-35, 175014-26, 167047-22, 172814-21: orange and white-orange |
| G.I. 2 socket hole at the right edge, middle | gi.string-2.emitter.2 | 167047-22, 175014-26, 205805-35 | plain yellow jumpers to the neighbouring sockets |
| G.I. 2 socket hole at the right edge, front | gi.string-2.emitter.3 | 167047-22, 167047-28, 175014-25, 192390-00, 205805-35 | 167047-28, 167047-22, 192390-00, 175014-25: orange and white-orange |
| G.I. 2 socket hole at the right rollover | gi.string-2.emitter.4 | 167047-22, 172814-20 | 172814-20, 167047-22: orange and white-orange |
| G.I. 2 socket hole left of the skid pad, rear | gi.string-2.emitter.5 | 167047-22, 172814-21, 175014-26, 175014-27 | 175014-26: white-orange. The other pictures show no wire of the string there |
| G.I. 2 socket hole left of the skid pad, front | gi.string-2.emitter.6 | 172814-21, 175014-26, 186698-16, 205805-35 | plain yellow jumpers to the neighbouring sockets |
| G.I. 2 socket hole at the middle rollover | gi.string-2.emitter.7 | 167047-22, 172814-20 | 172814-20: plain yellow jumper from the right rollover socket |
| G.I. 3 inlane socket hole, front | gi.string-3.emitter.1 | 167047-28, 175014-25, 186698-16, 205805-35 | 205805-35, 175014-25: yellow and white-yellow |
| G.I. 3 inlane socket hole, outer | gi.string-3.emitter.2 | 186698-16, 205805-35 | plain yellow jumpers to the neighbouring sockets |
| G.I. 3 socket hole at the left slingshot, front | gi.string-3.emitter.3 | 167047-28, 175014-25, 186698-16 | plain yellow jumpers to the neighbouring sockets |
| G.I. 3 socket hole at the left slingshot, rear | gi.string-3.emitter.4 | 167047-28, 175014-26, 205805-35 | plain yellow jumpers to the neighbouring sockets |
| G.I. 3 socket hole at the left standup bank, rear | gi.string-3.emitter.5 | 167047-22, 205805-35 | plain yellow jumpers to the neighbouring sockets |
| G.I. 3 socket hole at the left standup bank, front | gi.string-3.emitter.6 | 167047-22, 205805-35 | plain yellow jumpers to the neighbouring sockets |
| G.I. 4 inlane socket hole, outer | gi.string-4.emitter.1 | 175014-25, 192390-00, 205805-35 | 175014-25, 192390-00, 205805-35: green and white-green |
| G.I. 4 inlane socket hole, front | gi.string-4.emitter.2 | 167047-28, 175014-25, 192390-00 | plain yellow jumpers to the neighbouring sockets |
| G.I. 4 socket hole at the right slingshot, front | gi.string-4.emitter.3 | 167047-28, 175014-26, 205805-35 | plain yellow jumpers to the neighbouring sockets |
| G.I. 4 socket hole at the right slingshot, rear | gi.string-4.emitter.4 | 167047-28, 175014-26, 205805-35 | plain yellow jumpers to the neighbouring sockets |

## Sockets whose string no picture shows

Positions are pixels of the frame picture.

| Hole at | What the pictures show |
| --- | --- |
| (268, 612), (267, 885) | At the left rear edge beside the engine: a lit bulb in each on 186698-16 and a socket at the first on 167047-22, on yellow jumpers that cannot be followed to a string's pair |
| (1047, 362) | At the left rollover: 172814-20 shows a socket, on yellow jumpers that cannot be followed to a string's pair |
| (1628, 1284) | Behind the skid pad: 172814-21 and 175014-27 show a socket there; connectors and cables cover its wires |

The bulbs that stand above the playfield, on the plastics and ramps, are not in this list.
