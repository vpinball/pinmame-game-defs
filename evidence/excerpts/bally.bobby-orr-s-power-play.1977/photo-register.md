# Power Play playfield positions from photographs

The retained table's playfield picture covers the whole table (952 × 1974 units). A pixel of its 2048 × 4096 divided by that size is a table coordinate. Eight photographs are fitted to it, each by one homography: a reproduction board and the boards of four original machines. The reads, controls and checks are in `tools/seeds/bally/bobby-orr-s-power-play-1977-photo-register.json`; `tools/playfield_register.py` evaluates them.

| Page | File | What it shows | Controls | Largest residual | Largest leave-one-out miss |
| --- | --- | --- | ---: | ---: | ---: |
| table-picture | `extracted/images/Playfield.png` | Artwork, inserts, lane slots, target slots, cut-outs and drilled holes | frame |  |  |
| bare-reproduction-board | `photos/ad203349_811d0ea599bf.jpg` | An unused bare reproduction board from above | 51 | 0.007 | 0.008 |
| stripped-top | `photos/pg-12.jpg` | The stripped top of an original board | 39 | 0.0032 | 0.0044 |
| stripped-rear | `photos/pg-04.jpg` | The rear third of the same board | 15 | 0.0012 | 0.0015 |
| stripped-middle | `photos/pg-10.jpg` | The middle third of the same board | 15 | 0.0015 | 0.0019 |
| assembled-top | `photos/ad215474_957926117cfd.jpg` | The assembled playfield of machine C | 34 | 0.0021 | 0.0032 |
| wired-underside-a | `photos/ad184512_490efc5b94f5.jpg` | The wired underside of machine A | 18 | 0.0041 | 0.0087 |
| wired-underside-b | `photos/ad214337_9e775b058e41.jpg` | The wired underside of machine B | 13 | 0.0033 | 0.0219 |
| wired-underside-c | `photos/ad215474_54f6fd21c884.jpg` | The wired underside of machine C | 17 | 0.0069 | 0.008 |

The register holds 96 positions. Each is read on one picture and confirmed on at least one other within 0.0125 normalized, and lies inside the controls of a picture that shows it. The largest check offset is 0.0091, between the left rebound contact (3) and the table's wall for it. The fit that measures or checks a position leaves out the controls within 0.02 of it. The leave-one-out miss of wired-underside-b is larger than the limit at one control on its edge; no position rests on that picture alone.

Eight places are covered on every picture of an original board: the pivots of the left flipper and of both upper flippers, the centres of the left and right thumper bumper, the outhole, and the openings of the two drop target banks. They are read on the table's picture and checked on the reproduction board.

## Lamps

- 27 inserts carry one lamp each. A lamp is placed on the centre of its insert. The table calls the same-player-shoots-again insert `l11`; it is lamp 43.
- The credit indicator (59) shines through a hole in the bare wood under the apron, at (0.159, 0.883). The table's `l59` stands off it.
- The Play-More post has a bulb at each side, (0.374, 0.849) and (0.512, 0.85). The wired undersides show both sockets on the wire 65 (brown and white) of output 26.
- The bulbs of the ten star buttons stand under the buttons. The colours of their wires on the undersides tell which output feeds which:

| button | switch | bulb |
| --- | ---: | --- |
| right alley, top and center | 29, 34 | lamp 20, wire 45, printed RT. ALLEY X2 |
| right alley, bottom | 4 | lamp 4, wire 56, printed RT. ALLEY |
| left alley, top and center | 30, 35 | lamp 52, wire 20, printed LT. ALLEY X2 |
| left alley, bottom | 5 | lamp 36, wire 27, printed LT. ALLEY |
| top rollover | 33 | general illumination |
| center rollover | 26 | general illumination |
| post down, left and right | 25 | general illumination |

## Contacts

- Each slingshot has a leaf contact toward each end of its rubber: (0.204, 0.689) and (0.246, 0.734) at the left, (0.687, 0.694) and (0.644, 0.739) at the right. The kicking arm works in the opening between them, (0.218, 0.717) and (0.678, 0.717).
- The two 10-point contacts stand behind the rubbers behind the drop target banks, (0.166, 0.388) and (0.734, 0.388).
- The 50-point contact stands behind the rubber at the right rear, (0.719, 0.125).
- The drop targets and the center target are placed on their slots. The reset coils are hidden under the banks; each is placed on the middle of its bank's opening, (0.202, 0.391) and (0.697, 0.391).
- The panel tilt hangs under the wood at the right front, (0.784, 0.857). The table does not model it.

## Lighting sockets

Twenty-one holes hold a bulb of the general illumination. The table has a light at twenty of them. The large hole at the right end of the rear arch has its bulb at (0.908, 0.066); the three wired undersides show the socket.

## Open holes

The openings of the bare board that are neither inserts, lane slots nor target slots were listed one by one: 49. 39 are places of this register. The other 10 are named with their part in the register. So no lamp hole is left over.
