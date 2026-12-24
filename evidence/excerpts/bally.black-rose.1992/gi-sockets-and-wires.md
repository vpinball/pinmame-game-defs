# Black Rose: general-illumination sockets and their wires

Read on the wired undersides in the sale advertisements 85965 (four pictures), 187738 (one) and 101395 (one). The holes are named as in
`tools/seeds/bally/black-rose-1992-photo-register.json`, whose frame is the retained table's playfield picture; in the pictures a hole shows
the metal socket or the white wedge-base block that fills it. The wire colours name the string: the ROM's T.6 test prints WHT-BRN and BRN
for public 0, WHT-ORN and ORN for public 1 and WHT-YEL and YEL for public 2. Short plain yellow jumpers join neighbouring sockets of any
string, so a yellow jumper alone names none.

| Hole | Emitter | Pictures that show the socket | Wires there |
| --- | --- | --- | --- |
| a1 | gi.string-1.emitter.3 | none: covered by the ramp lift and the harness | - |
| a2 | gi.string-1.emitter.4 | none: covered by the ramp lift and the harness | - |
| a3 | gi.string-1.emitter.2 | 85965 rear, 187738 | brown and white-brown, with jumpers to a4 |
| a4 | gi.string-1.emitter.1 | 85965 rear, 187738 | the jumpers from a3; on 187738 a white-brown wire |
| b1 | gi.string-3.emitter.15 | 85965 rear, 187738 | yellow |
| b2 | gi.string-2.emitter.8 | 187738 | orange and white-orange run to this pair; the socket of the pair that has no yellow wire |
| c1 | gi.string-2.emitter.5 | 85965 rear, 187738 | orange |
| c2 | gi.string-3.emitter.12 | 85965 rear, 187738 | yellow and white-yellow |
| d1 | gi.string-2.emitter.7 | 85965 upper, 187738 | orange and white-orange, with jumpers to d3 |
| d2 | gi.string-3.emitter.14 | 85965 upper | yellow and white-yellow, with jumpers to d4 |
| d3 | gi.string-2.emitter.6 | 85965 rear, outside that picture's controls | jumpers only |
| d4 | gi.string-3.emitter.13 | 85965 rear, 85965 upper, 187738 | jumpers; on 187738 yellow and white-yellow |
| e1 | gi.string-2.emitter.9 | 85965 upper, 187738 | orange |
| e2 | gi.string-3.emitter.16 | 85965 upper, 187738 | yellow and white-yellow |
| f1 | gi.string-2.emitter.15 | 85965 upper, 85965 middle, 187738 | orange; on 187738 an orange wire in the block's right slot |
| f2 | gi.string-3.emitter.22 | 85965 upper, 85965 middle, 187738 | yellow and white-yellow |
| g1 | gi.string-2.emitter.14 | 85965 upper, 85965 middle, 187738, 101395 | orange and white-orange |
| g3 | gi.string-3.emitter.21 | 85965 upper, 85965 middle, 187738, 101395 | yellow and white-yellow |
| h1 | gi.string-2.emitter.12 | 187738, 101395 | orange |
| h3 | gi.string-3.emitter.19 | 85965 middle, 187738, 101395 | yellow and white-yellow |
| i1 | gi.string-2.emitter.13 | 187738 | orange |
| i2 | gi.string-3.emitter.20 | 187738 | a light wire in the one slot that shows; i1 beside it has the orange ones |
| j1 | gi.string-2.emitter.16 | 85965 middle, 101395 | orange |
| j3 | gi.string-3.emitter.23 | 85965 middle, 85965 front, 187738, 101395 | yellow and white-yellow |
| k1 | gi.string-2.emitter.17 | 85965 middle, 85965 front, 187738, 101395 | orange and white-orange |
| k3 | gi.string-3.emitter.24 | 85965 middle, 85965 front, 187738, 101395 | yellow and white-yellow |

Eleven holes pair one socket of string 2 with one of string 3. The board has no hole at the table's string 2 light (.115,.345), nor at its
string 3 lights (.117,.415) and (.252,.236).

## The cannon

Yellow jumpers run from orange-wired sockets to bulbs on a ring that turns with the cannon, so those bulbs belong to string 2. Advertisement 87802
(front underside, not fitted) shows six of them; 85965 and 101395 show their places as follows.

| Bulb | Emitter | 85965 front | 101395 |
| --- | --- | --- | --- |
| right, in a holder | gi.string-2.emitter.18 | (.620,.790) | (.612,.790) |
| right, bare barrel | gi.string-2.emitter.19 | (.651,.766) | (.636,.768) |
| front left | gi.string-2.emitter.20 | (.400,.826) | (.416,.818) |
| front right | gi.string-2.emitter.21 | (.507,.825) | (.509,.819) |
| left, in a holder | gi.string-2.emitter.22 | hidden | (.258,.784) |
| left, bare barrel | none | hidden | hidden |

The two machines were photographed with the ring at slightly different angles, which moves the bulbs by up to .018.

## The jet bumpers

No socket under the board carries the three bumper bulbs. The manual's jet bumper pages (PDF 84) list one A-14271 socket assembly for each bumper, and
the ROM names string 1 JETS & BACK RAMP.
