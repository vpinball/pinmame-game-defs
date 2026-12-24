# Quicksilver general illumination

## Circuits

The [transformer schematic](transformer-connectors.md) feeds four strings from the 7.3 VAC winding behind F5 (20 A):

| String | Bus | Return |
| --- | --- | --- |
| Playfield | A2J1-8, W | A2J1-1, R |
| Back box | A2J3-11, R | A2J3-2, W |
| Back box | A2J3-10, O | A2J3-1, G |
| Coin door | A2J2-1, Y-B | A2J2-5, G-R |

The schematic does not pair the two back-box buses with the two returns. Red with white and orange with green is the pairing used here.

The [playfield sheet](playfield-switch-matrix.md) draws one lamp symbol `GEN. ILLUM` between `A2J1-8 (W)` and `A2J1-1 (R)`, marked `6 VAC`. The cabinet sheet (PDF page 22) prints `FRONT DOOR LITES` between `A2J2-1 (Y-B)` and `A2J2-5 (G-R)`. No sheet prints a number of bulbs.

## Playfield: 26 bulbs

| Place | Bulbs | Seen on |
| --- | ---: | --- |
| Drilled holes under the plastics | 21 | The original playfield's underside (`6216169_1e95fa8fbc2b`), sockets on two reproduction playfields (`6216209_6059c6819c94`, `9427281_1a19e8932db5`), holes in the stripped original (`4002454_0f18e887de86`) |
| Thumper-bumper bodies | 3 | Original underside: the red and white wires end at a lug strip between the bumpers, and thin leads run to each bumper body |
| Below the two star roll-over buttons | 2 | Original underside: a bracket socket at each star, the one at the right star lit; the same brackets on the scratch build |

- The scratch build has no socket at the hole under the top-right plastic (0.737, 0.112). The original and the other reproduction playfield have one.
- The scratch build has a socket beside the kick-out hole. No original has it, and it is not counted.
- The five sockets between and beside the four top lanes hang on lamp-driver outputs. The lamp lists name them `TOP R.O. DIVIDERS`. The retained table draws them as general-illumination lights gi015 to gi019.

## Back box

`4442414_1e7686d1d49c` and `6043750_4ca3840bd4af` show the light panels of two machines. Each has two chains of sockets and separate sockets for the switched caption lamps. The bulbs were not counted, and nothing shows which feed lights which chain.
