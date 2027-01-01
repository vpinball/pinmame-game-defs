# Strange Science playfield positions from photographs

The retained table's playfield picture (1687 x 3600 pixels) covers the whole table, 960 x 2000 units. A pixel divided by the size of the picture is a table coordinate. Pictures of four machines and two pages of the manuals are fitted to it, each by one homography on the centers of inserts, holes, slots and pivots. The reads, controls and checks are in `tools/seeds/bally/strange-science-1986-photo-register.json`; `tools/playfield_register.py` evaluates them.

| Page | File | What it shows | Controls | Largest residual | Largest leave-one-out miss |
| --- | --- | --- | --- | --- | --- |
| table-picture | `SSPlayfield Orig.jpg` | The playfield picture of the retained table: artwork, inserts, holes and slots | frame |  |  |
| top-full | `pinside-archive-02c5dbf2b0c3-P3084325.jpg` | Machine A, the stripped playfield from above | 103 | 0.0064 | 0.0066 |
| top-rear | `pinside-archive-9e4d41e68d60-P3084327.jpg` | Machine A, its rear half | 92 | 0.0069 | 0.0073 |
| top-front | `pinside-archive-24e311f82624-P3084328.jpg` | Machine A, its front half | 94 | 0.0066 | 0.007 |
| front-close | `pinside-archive-a0129888f183-P3084316.jpg` | Machine A, the front left corner | 18 | 0.0046 | 0.0051 |
| under-a | `ipdb-2396-45301-image-39.jpg` | Machine B, the underside | 88 | 0.0068 | 0.008 |
| under-b-rear | `ipdb-2396-45820-image-44.jpg` | Machine C, rear part of the underside | 25 | 0.0076 | 0.0143 |
| under-b-middle | `ipdb-2396-45821-image-43.jpg` | Machine C, middle part | 19 | 0.0071 | 0.0098 |
| under-b-front | `ipdb-2396-45822-image-42.jpg` | Machine C, front part | 20 | 0.0074 | 0.0128 |
| white-back | `ipdb-2396-30567-image-20.jpg` | A prototype playfield without artwork, from the back; only its holes are used | 131 | 0.0063 | 0.0065 |
| drawing | `operating-manual-page-16.png` | Identification drawing, operating manual PDF page 16 | 65 | 0.0029 | 0.003 |
| factory-top | `parts-manual-page-44.png` | Factory photograph, parts manual PDF page 44 | 41 | 0.0032 | 0.0036 |

The register holds 138 flat positions. Each is read on one picture and confirmed on at least one other within 0.02. Largest offsets of the checks: lamps 0.018, lighting sockets 0.012, contacts 0.0128.

9 of them lie outside the controls of every picture that confirms them: gi.1, gi.10, gi.9, kicker.left, lamp.15, lamp.47, lamp.63, lamp.78, switch.2. At least two photographs agree on each, and controls as far out, left out of the fit, come back within the limit. The device notes give the figures.

## Raised parts

`tools/seeds/bally/strange-science-1986-cameras.json` holds the cameras of five photographs of machine A. They place what does not lie on the wood:

| Part | x | y | Confirmed by |
| --- | --- | --- | --- |
| load-switch | 0.082 | 0.233 | top-rear, table object Trigger14 |
| panel-arrow-a | 0.648 | 0.0 | top-full, panel-photograph |
| panel-arrow-b | 0.745 | 0.0 | top-full, panel-photograph |
| panel-arrow-l | 0.551 | 0.0 | top-full, panel-photograph |
| panel-letter-a | 0.647 | 0.0 | top-full, panel-photograph |
| panel-letter-b | 0.743 | 0.0 | top-full, panel-photograph |
| panel-letter-l | 0.551 | 0.0 | top-full, panel-photograph |
| target-17 | 0.831 | 0.415 | top-full, top-rear, drawing |
| target-18 | 0.847 | 0.44 | top-full, top-rear, drawing |
| target-19 | 0.864 | 0.466 | top-full, top-rear, drawing |
| target-20 | 0.253 | 0.414 | top-full, top-rear, drawing |
| target-21 | 0.244 | 0.439 | top-full, top-rear, drawing |
| target-22 | 0.23 | 0.467 | top-full, top-rear, drawing |
| emblem-lens | 0.071 | 0.0 | panel-photograph |
| unload-switch | 0.154 | 0.229 | drawing |
| outhole | 0.5051 | 0.955098 | drawing, table object Drain |
| trough-33 | 0.63508 | 0.924994 | drawing, table object Kicker8, factory-top |
| trough-34 | 0.6906 | 0.912086 | drawing, table object Kicker9, factory-top |
| trough-35 | 0.744166 | 0.899362 | drawing, table object Kicker10, factory-top |
| trough-36 | 0.797394 | 0.887327 | drawing, table object Kicker11, factory-top |
| trough-37 | 0.851759 | 0.874678 | drawing, table object BallRelease, factory-top |

- The back panel stands upright at the rear edge, so y is 0. The factory photograph of the panel in the parts manual is the separate source for the letters, the slots of the switch wires and the lens.
- The load switch is told from the unload switch by the color of its wire: green, return I3, for 44, yellow, return I2, for 43. The two switches are loose on the pictures that show 44 in its place.
- The trough switches and the outhole take the place of the table's objects; the numbers in the identification drawing stand within 0.07 of them, and the slots on the factory photograph within 0.023.

## Lamps and sockets

- Lamp 9 is measured on the undersides, because the artwork covers its insert.
- The 29 positions `gi.1` to `gi.29` are sockets whose wires belong to the string of wires 30 and 43.
- `stop.left` and `stop.right` are the holes of the two pins of the ball stop; `switch.45` is the hole of the leaf of the rebound contact.

## Open holes

The holes without a device are two for wires and three without a part at the front.

## Limits of the table

- Its gate for switch 3 stands 0.06 left of the hole of the switch, its trigger for 4 as well. The holes are used.
- Its lights for 13 and 77 are exchanged, and its light for 76 is on the playfield although the lamp is in the back box.
- Version 1.1.0 and the table of another author, version 1.3a, have the same light positions, so they are one source.
