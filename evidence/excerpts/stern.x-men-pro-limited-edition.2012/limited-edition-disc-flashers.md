# X-Men Limited Edition: which disc flashers are 19 and which are 20

Four #89 flashers stand at the corners of the Magneto disc. Every drawing of the manual shows the same four sockets; places in the frame of the record:

| Socket | Place | Number on PDF page 61 |
| --- | --- | ---: |
| rear left | (.465, .374) | 19 |
| rear right | (.602, .379) | 20 |
| front left | (.459, .432) | 20 |
| front right | (.600, .430) | 19 |

## What names the outputs

| Source | 19 | 20 |
| --- | --- | --- |
| Coil chart, PDF page 60 | FLASH: DISC CLEAR (X2), VIO-ORG, J7-P4 | FLASH: DISC BLUE (X2), VIO-YEL, J7-P6 |
| V1.51 ROM, name table | FLASH: DISC (RED), 2 bulbs | FLASH: DISC (BLUE), 2 bulbs |

## What shows the bulbs

- Photograph `219568-25.jpg`, underside of one machine: the bulb at the front left has a red band, the one at the rear left a blue band.
- Photograph `226808-10.jpg`, underside of a second machine: the bulb at the front left has a red band.
- Video of tournament play on a third machine, 543.98 to 544.03 s: the front left and the rear right corner of the disc glow red together. No blue light can be seen at the disc in that video, not even when the ROM lights both pairs.

So the red pair is front left and rear right. If the ROM's word red means the same bulbs, output 19 is that pair, and the drawing has the two numbers the wrong way round. Nobody of these sources shows an output number and a lit bulb at once.

## What the ROM does with them

`runs/disc-flashers.json`, SHA-256 7d213fd20b4aed9bdb39c0c3aa587df20cd5dc9ef97154e538f105e6b31a01b5: V1.51, attract mode, then a game with shots at every playfield switch. 19 and 20 come on 33 times each. 31 times they come on in the same update. The two other times belong to a chase that starts 3.7 s after the fourth ball closes switch 40:

| Output | 17 | 18 | 19 | 20 | 21 | 22 | 25 | 28 | 29 | 31 | 32 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| first pass, s | 232.97 | 233.08 | 233.20 | 233.28 | 233.40 | 233.47 | 233.58 | 233.70 | 233.79 | 233.98 | 234.09 |
| second pass, s | 234.20 | 234.31 | 234.38 | 234.49 | 234.58 | 234.72 | 234.78 | 234.90 | 234.99 | 235.21 | 235.30 |

In a video of that moment, the corners that light first after the yellow dome 18 are output 19.

The tournament video was searched for that chase by the light of the blue domes 17 and the yellow dome 18, which come on a tenth of a second apart and do so again 1.2 s later. Its frames from 99 s to 4880 s were read, 73 minutes without the 7 minutes that the player skipped in short gaps, and the chase is not among them. The rest of the video, up to 6060 s, was not read.
