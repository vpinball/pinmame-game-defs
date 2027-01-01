# Gold Wings (Gottlieb 1986) spatial audit

Coverage is **author ready**. Promoted: a photograph measures or confirms every placement on the board inside its controls, the manual's drawing places the three domes and photographs solved as cameras confirm them, and no used playfield device is unplaced.

The definition holds 127 validated placements and 129 controlled not-applicable records.

## Frame and method

The frame is the retained table: 952 × 1974 units, SHA-256 `912a2fcddc6dc0a9394bed7649d1b7e50c99c87d211623eb83b4c0161f04db90`, extraction manifest `652fb67495e259ca7c7e6fdd43c434479e880624a65d0d05eea0f32ff1adb9e8` over 1886 files. Table objects: x=raw_x/952, y=raw_y/1974, rounded to six decimal places. Register positions: photographs fitted by homography to the table's playfield picture, rounded to three decimal places. 0 is left/rear, 1 is right/apron. The three domes are read on the manual's drawing, which is fitted to the same picture.
[Pictures, reads and fits](../../../evidence/excerpts/gottlieb.gold-wings.1986/photo-register.md)

| Picture | Source | Controls | Largest residual | Largest leave-one-out miss |
| --- | --- | ---: | ---: | ---: |
| assembled-top-1 | `photo.gold-wings.assembled-top-1` | 59 | 0.0108 | 0.0111 |
| assembled-top-2 | `photo.gold-wings.assembled-top-2` | 34 | 0.0011 | 0.0015 |
| bare-board | `photo.gold-wings.bare-board` | 21 | 0.0012 | 0.0019 |
| manual-drawing | `manual.gottlieb.gold-wings.1986` | 54 | 0.0046 | 0.0057 |
| stripped-top-1 | `photo.gold-wings.stripped-top-1` | 107 | 0.0085 | 0.0086 |
| stripped-top-2 | `photo.gold-wings.stripped-top-2` | 54 | 0.0033 | 0.004 |
| underside-1 | `photo.gold-wings.underside-1` | 52 | 0.0071 | 0.008 |
| underside-2 | `photo.gold-wings.underside-2` | 10 | 0.0038 | 0.0279 |
| underside-3 | `photo.gold-wings.underside-3` | 36 | 0.0046 | 0.0055 |
| underside-4 | `photo.gold-wings.underside-4` | 26 | 0.0056 | 0.0061 |
| underside-5 | `photo.gold-wings.underside-5` | 11 | 0.0058 | 0.0143 |

The table objects used lie at most 0.0095 from the measured parts. Every check stays within 0.0125.

## Domes

The three domes stand on plastics, so the fits of the board do not place them. Their places are those of the manual's location drawing. Each check solves two photographs of one machine as cameras and must lie within 0.02 of the drawing. The last two columns say how far a part can lie from its recorded place, which is the table's or the drawing's where the camera seed names one. Both try every lens. The first moves all reads the worst way at once, by the largest difference between two readers, or by one pixel where the part was read once; the second takes the readers' own points in every mixture, so a part that was read once only feels the lenses.

| Dome and machine | Measured | Height | From the drawing | Farthest from its place | With the readers' own points |
| --- | --- | ---: | ---: | ---: | ---: |
| dome-blue-187035 | (0.928, 0.049) | 108 | 0.008 | 0.015 | 0.009 |
| dome-blue-202388 | (0.929, 0.056) | 121 | 0.009 | 0.029 | 0.012 |
| dome-blue-213440 | (0.931, 0.05) | 111 | 0.004 | 0.018 | 0.009 |
| dome-red-left-202388 | (0.074, 0.046) | 105 | 0.003 | 0.009 | 0.007 |
| dome-red-left-213440 | (0.069, 0.034) | 93 | 0.013 | 0.025 | 0.015 |
| dome-red-right-202388 | (0.172, 0.047) | 108 | 0.004 | 0.016 | 0.006 |
| dome-red-right-213440 | (0.166, 0.042) | 103 | 0.004 | 0.018 | 0.008 |

The focal lengths tried, in lengths of each photograph's long side: `assembled-top-2` 0.749 to 0.76; `assembled-top-3` 0.818 to 0.824; `assembled-top-4` 0.738 to 0.748; `rear-1` 0.754 to 0.764; `rear-2` 0.818 to 0.836; `rear-3` 0.745 to 0.757. A range ends where the residual of the controls has grown by 10 %.

## General illumination

12 bulbs: Eight bulbs in holes of their own and one in each pop bumper. [Count and wiring](../../../evidence/excerpts/gottlieb.gold-wings.1986/general-illumination.md)

## Projection disclosures

- A coil is placed where it acts on the ball: the hole kicker at its hole, the outhole coil at the centre of the outhole's cut-out, a kicking coil at the opening of its arm or target, a flipper at its shaft, a bumper at its centre. The coils themselves sit below the board.
- The spot targets stand in groups of two and three in three slots of the board. Each is placed at the middle of its share of the slot: a quarter and three quarters of the slot with two, a sixth, a half and five sixths of those with three.
- The rollunders are placed at the holes that their wires go through, not at the gates above the lane.
- The contact 76 is placed on the shaft of the bottom right flipper, beside which the location drawing prints it. The scoring switches 30 and 55 of the kicking rubber and the kicking target are placed with their coils, as both sit on the kicker.
- The flash lamps 16 and 17 and the chaser lamps AL1 to AL5 have two bulbs behind one oblong window. They are placed at the centres of the window's two round ends; the undersides show two sockets for each window.
- The bulbs of lamp 18 are placed on their sockets on an underside. Those of lamp 19 are placed at the two round ends of their window in the manual's drawing, which one underside confirms; on another the sockets stand askew and lie more than 0.0125 away, so that one is not used.
- The two red domes and the blue one stand on plastics at the height of about 100 units. They are placed at the centres of the circles in the manual's location drawing. Photographs of three machines, solved as cameras, confirm them.
- The trough contacts are placed at their parts of the slot on an underside, the tilt at the middle of its bracket.
- The ball release is placed at the cut-out in the board at the trough's end. On underside-3 a part covers it in places; its centre follows from the visible corner and edges.
- Feature lamps are placed on their inserts, the ramp, vertical loop and bottom dome lamps on their holes. The bulbs stand on brackets below.
