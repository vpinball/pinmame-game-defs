# Baby Pac-Man playfield positions from photographs

The retained table's playfield picture covers the whole table (1100 × 1600 units). A pixel of its 1708 × 2497 divided by that size is a table coordinate. Seven photographs of three machines and the panel drawing of the manual are fitted to it, each by one homography, on the centres of inserts, holes, slots and flipper pivots. The reads, controls and checks are in `tools/seeds/bally/baby-pac-man-1982-photo-register.json`; `tools/playfield_register.py` evaluates them.

| Page | File | What it shows | Controls | Largest residual | Largest leave-one-out miss |
| --- | --- | --- | --- | --- | --- |
| table-picture | `extracted/images/Playfield.png` | Artwork, inserts, holes and slots of the playfield | frame |  |  |
| top | `photographs/pinside-8512900_20_591f95e51add.jpg` | The stripped playfield of machine A from above, spinners taken off | 44 | 0.0043 | 0.0072 |
| rear-left | `photographs/pinside-8512906_3_ad2e86979e5f.jpg` | The rear left part of the same playfield from above | 22 | 0.005 | 0.0058 |
| rear-right | `photographs/pinside-8512906_2_b075441822b6.jpg` | The rear right part of the same playfield from above | 18 | 0.0022 | 0.0032 |
| underside | `photographs/pinside-8512900_3_7ee818daaa04.jpg` | The wired underside of machine A | 40 | 0.0058 | 0.0072 |
| underside-2 | `photographs/pinside-8513329_cbc6ed1ab4fa.jpg` | The underside of machine A during its rebuild, picture turned by 180 degrees | 38 | 0.008 | 0.0085 |
| underside-b | `ipdb/ipdb-125-image-13.jpg` | The wired underside of machine B | 33 | 0.0127 | 0.0192 |
| underside-c | `photographs/pinside-8110227_0f9f067d5809.jpg` | The underside of machine C; only its original sockets are read, not its replacement lamp board | 13 | 0.0028 | 0.0058 |
| panel-drawing | `drawing/panel-parts-page-13.png` | The panel with its parts, printed page 9 of the manual | 30 | 0.0035 | 0.0042 |

The register holds 93 positions. Each is read on one picture and confirmed on at least one other picture or table object within 0.02 normalized. The largest check offset is 0.0187. The fit that measures or checks a position leaves out the controls within 0.02 of it. Every position lies inside the controls of its picture, and every definition place is the measurement itself, not the table's object.

## The frame

- The left, right and rear edges of the picture are the edges of the real panel: fits of the photographs that do not use the corners put them within 0.014 of the picture's corners. The two rear corners and the service hole are controls, no positions.
- The real panel ends at y = 0.808. Below that the table's picture goes on with its apron.

## Lamps

The 56 lamps are measured on the inserts of the picture and checked on the photographs and on the sockets of the undersides. Largest check offset 0.0185.

## Contacts

- The lanes, the loop contacts and the two rebound contacts are the slots and holes of the panel. The five drop targets are measured on the stripped playfield, in the middle of each target's opening.
- The two spinners were taken off for the picture `top`. Each place is the middle between the two holes into which the screws of its bracket go: left (0.257, 0.179), right (0.741, 0.18). The axle stands above the wood, so a picture taken at an angle shows it displaced; the close-ups of the rear are not used for it.
- Outhole (0.502, 0.765), left saucer (0.149, 0.235), right saucer (0.854, 0.236): the centres of their holes.

## Flippers

Left (0.326, 0.682), right (0.68, 0.682): the bushing holes of the shafts. `underside-2` shows the bare holes. The other undersides show only the shaft ends, which stand above the wood, and are not used here.

## Lighting sockets

The 17 positions `gi.1` to `gi.17` are all sockets of the uncontrolled string. Each is the centre of a socket hole. Largest check offset 0.0077.

## Open holes

`open_holes` in the register lists the open holes of the picture: the 17 sockets, the bulbs 14 and 30, the two rebound contacts, the two flipper shafts and the three ball holes. Three more hold no device of their own: one for the contact arm of each spinner, and a service hole at the front right.

## Defects of the table

- Its lights `l14` and `l30` are exchanged.
- Its table objects are checks here and no measurements. The spinner objects lie 0.0062 and 0.0115 from the measured places.
