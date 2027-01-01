# Gold Wings playfield positions from photographs

The retained table stretches a picture of the playfield over the table (952 x 1974 units). A pixel of its 1975 x 4096 divided by that size is a table coordinate. Ten photographs of seven boards and machines and the location drawing of the manual are fitted to it, each by one homography. The reads, controls and checks are in `tools/seeds/gottlieb/gold-wings-1986-photo-register.json`; `tools/playfield_register.py` evaluates them.

| page | file | what it shows | controls | largest residual | largest leave-one-out miss |
| --- | --- | --- | --- | --- | --- |
| table-picture | `Playfield.png` | The table's picture of the playfield: artwork, inserts, slots and holes | frame |  |  |
| stripped-top-1 | `forum_8290236_1_389369943323.jpg` | A board taken apart, from above | 107 | 0.0085 | 0.0086 |
| stripped-top-2 | `forum_8290236_6541d6b131b3.jpg` | The same board, rear half | 54 | 0.0033 | 0.004 |
| bare-board | `forum_8290613_4_84b1394aff15.jpg` | A second board without parts, left rear | 21 | 0.0012 | 0.0019 |
| assembled-top-1 | `market_188620_1_12f80e677bcb.jpg` | A machine without its plastics | 59 | 0.0108 | 0.0111 |
| assembled-top-2 | `market_202388_1_1f89730c6c5a.jpg` | A complete machine | 34 | 0.0011 | 0.0015 |
| underside-1 | `market_164170_8_d36f0e98bf98.jpg` | Whole wired underside | 52 | 0.0071 | 0.008 |
| underside-2 | `forum_9333149_e3a380eb5e38.png` | Middle of a wired underside | 10 | 0.0038 | 0.0279 |
| underside-3 | `market_155687_8_9b0fd7b7df49.jpg` | Wired underside, front | 36 | 0.0046 | 0.0055 |
| underside-4 | `market_155687_9_5c537c16e893.jpg` | The same underside, rear | 26 | 0.0056 | 0.0061 |
| underside-5 | `market_202388_11_c773fba10fb0.jpg` | Wired underside of the machine of assembled-top-2 | 11 | 0.0058 | 0.0143 |
| manual-drawing | `page-54-300dpi.png` | The location drawing of the manual, printed page 48, at 300 dpi | 54 | 0.0046 | 0.0057 |

The controls are inserts, slots, holes and crisp corners of the artwork. The register holds 111 positions; the three domes come on top. 104 are read on the table's picture, 3 on undersides, 2 on an underside where the window shows no socket from above, and 2 on the manual's drawing. Each has at least one check on a photograph of another board, inside that photograph's controls. The largest difference between two pictures is 0.012, at `lamp-17-2`, within the limit of 0.0125. The fit that measures or checks a position leaves out the controls closest to it.

One photograph alone confirms 12 of them: `gi-right-kicking-rubber`, `kicking-target`, `left-bottom-flipper`, `center-bottom-flipper`, `right-bottom-flipper`, `pop-bumper-bottom`, `shooter-lane-rollover`, `kicking-rubber`, `ball-release`, `lamp-19-1`, `lamp-19-2`, `tilt`.

On `underside-2` the read of `lamp-51a` lies at the edge of the picture. The other nine controls of that picture miss it by 0.0279; it is kept because it closes the field around the tilt, and the tilt is confirmed on `underside-3` within 0.003. On `underside-5` the far control `lamp-3` is missed by 0.0143; that picture only adds checks of the outhole and the trough.

67 positions are also compared with the table's own object; the largest difference is 0.0095, at `ramp-flasher-front`. The others have none at their exact place: the table has one light for each oblong window, and its gates stand above the lanes, not at the holes of their wires.

## Lamps

A lamp is placed on the centre of its insert. Lamps 47 and 51 have two inserts each, one at the left loop and one at the right loop.

Lamps 16 and 17 and the chaser lamps AL1 to AL5 have two bulbs behind one oblong window. Their places are the centres of the window's two round ends. The undersides show two sockets for each window.

Lamp 18 is placed on its two sockets on `underside-1`; on `underside-3` they lie outside the controls or 0.0131 away and are not used. Lamp 19 is placed on the two round ends of its window in the manual's drawing. The sockets on `underside-4` confirm them within 0.0094; on `underside-1` they stand askew, more than 0.0125 away, and are not used.

## Contacts and coils

- A rollunder is placed on the hole of its wire, not on the gate.
- The spot targets share three slots: 1 and 2, 3 to 5, 6 to 8. Each target stands in the middle of its share. The table's objects, one for each target, agree within 0.0064.
- The kicking rubber is the opening of its arm. The two holes beside it hold the contacts that fire its coil. The kicking target is the mean of its opening's corners.
- The outhole is the centre of its cut-out. The ball release is the centre of the cut-out at the trough's end; on `underside-3` a part covers it in places, and the centre follows from the visible corner and edges.
- The trough contacts are read on `underside-3`, the tilt's bracket on `underside-2`.

## Domes

The red domes and the blue dome stand on plastics, so no homography of the board places them. They are read on the manual's location drawing, as the centres of the circles marked SOL. 5 and SOL. 6: dome red left (0.071, 0.047), dome red right (0.168, 0.045), dome blue (0.935, 0.05). Six photographs of three machines check the drawing. Each was solved as a camera; the controls are points of the printed artwork, matched to the table's picture, one in each cell of the board. Every dome was read twice by eye. The seed is `tools/seeds/gottlieb/gold-wings-1986-photo-cameras.json`, its evaluation `tools/photo_cameras.py`.

| photograph | file | machine | controls | largest miss in pixels | focal lengths tried |
| --- | --- | --- | --- | --- | --- |
| assembled-top-2 | `market_202388_1_1f89730c6c5a.jpg` | sale ad 202388 | 73 | 1.9 | 0.749 to 0.76 |
| assembled-top-3 | `market_213440_2_70e21eb9ddff.jpg` | sale ad 213440 | 64 | 2.0 | 0.818 to 0.824 |
| assembled-top-4 | `market_187035_1_f831bfd631e9.jpg` | sale ad 187035 | 75 | 1.9 | 0.738 to 0.748 |
| rear-1 | `market_202388_4_ecc92857049a.jpg` | sale ad 202388 | 40 | 1.6 | 0.754 to 0.764 |
| rear-2 | `market_213440_5_0978690d2cbe.jpg` | sale ad 213440 | 19 | 2.1 | 0.818 to 0.836 |
| rear-3 | `market_187035_5_871864ac9500.jpg` | sale ad 187035 | 20 | 1.6 | 0.745 to 0.757 |

| dome | sale ad | measured | height | from the drawing | worst case | with the two readings |
| --- | --- | --- | --- | --- | --- | --- |
| dome-blue | 187035 | (0.928, 0.049) | 108 | 0.008 | 0.015 | 0.009 |
| dome-blue | 202388 | (0.929, 0.056) | 121 | 0.009 | 0.029 | 0.012 |
| dome-blue | 213440 | (0.931, 0.05) | 111 | 0.004 | 0.018 | 0.009 |
| dome-red-left | 202388 | (0.074, 0.046) | 105 | 0.003 | 0.009 | 0.007 |
| dome-red-left | 213440 | (0.069, 0.034) | 93 | 0.013 | 0.025 | 0.015 |
| dome-red-right | 202388 | (0.172, 0.047) | 108 | 0.004 | 0.016 | 0.006 |
| dome-red-right | 213440 | (0.166, 0.042) | 103 | 0.004 | 0.018 | 0.008 |

The height is in table units. The focal lengths are in lengths of the picture's long side and end where the residual of the controls has grown by 10 %. The worst case moves all reads the worst way at once, over every lens in that range.

## Open holes

Openings of the boards that are no place of this register:

- (0.123, 0.04), `stripped-top-1`: hole beside the red domes, through which their wires pass
- (0.903, 0.046), `stripped-top-1`: hole beside the blue dome, through which its wires pass
- (0.76, 0.095), `stripped-top-1`: disc of bare wood in the artwork, closed
- (0.049, 0.331), `stripped-top-1`: disc of bare wood in the artwork, closed; one owner has put a lamp there
- (0.101, 0.52), `stripped-top-1`: disc of bare wood in the artwork, closed
- (0.047, 0.023), `stripped-top-1`: small hole in the rear left corner
- (0.954, 0.022), `stripped-top-1`: small hole in the rear right corner
- (0.899, 0.429), `stripped-top-1`: hole at the right edge, closed from below by a plate with three screws
- (0.1, 0.929), `underside-3`: round hole under the left card of the apron
- (0.442, 0.977), `underside-5`: oval hole at the front edge
- (0.859, 0.624), `stripped-top-1`: hole of the rear switch that fires the kicking rubber
- (0.83, 0.678), `stripped-top-1`: hole of the front switch that fires the kicking rubber

No lamp hole is left over.
