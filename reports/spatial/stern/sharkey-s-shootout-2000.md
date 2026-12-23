# Sharkey's Shootout (Stern, 2000) spatial audit

Retained VPX SHA-256 `3b75789feab1da142bd0e74160c317218b7956b85f472de6028e253d57309147`; script `d9be8e8f1c29ebe5cedada2946681ba7851086d49be8f63b029167f31e712a45`; 1034-file extraction manifest `163a4990e4d603b32dd4d4c7412a639dbc913f2e4bacb61428857cae5e164dba`; manual `70501cde406a23e7dfc1a8530fa16f20a82d38a9ec6b61f84041166c9e186cbf`.

Bounds: `left=0 top=0 right=935 bottom=2162`. Table coordinates are x/935 and y/2162, rounded to at most six places.

151 devices have 193 placements; 64 devices have a controlled `not_applicable` record.

## Drawing callout check

A placement is validated when its own callout on the factory location drawing (each callout paired with at most one placement of its label, nearest first) lands within 0.07 normalized of it under two least-squares fits of that page: one on independently read controls (jet-bumper caps and flipper pivots, or another crisp mechanism feature where balloons hide a pivot), and one, measured leave-one-out, on the page's other callout reads, from which any read beyond the limit is dropped. Placements without such a read keep their table status. Placements measured on a drawing are never checked against it. It validates 174 of the 174 placements it checks ([seed](../../../tools/seeds/stern/sharkey-s-shootout-2000-callouts.json)).

## Placements projected from another table object

- `switch.14.sensor`: the beam crosses the trough's up-kicker position; projected onto the table's trough release kicker.
- `switch.15.sensor`: the beam crosses the trough's up-kicker position; projected onto the table's trough release kicker.
- `solenoid.14.effect`: the bat's pivot, where the coil acts, checked against the drawn pivot; the coil's own box on the coil drawing is 0.07 to 0.09 away.
- `solenoid.20.effect`: the part sits inside the Mystery Ball assembly; projected onto the ball the table draws.
- `solenoid.4.effect`: the coil acts on the bank's one target and is placed there; its body hangs below the playfield.
- `solenoid.46.effect`: the bat's pivot, where the coil acts, checked against the drawn pivot; the coil's own box on the coil drawing is 0.07 to 0.09 away.
- `solenoid.48.effect`: the bat's pivot, where the coil acts, checked against the drawn pivot; the coil's own box on the coil drawing is 0.07 to 0.09 away.
- `solenoid.5.effect`: the coil raises all seven targets and is placed where it acts, on the middle one; its body hangs behind the bank between targets 4 and 5 (assembly drawing, PDF page 86).
- `solenoid.6.effect`: the coil acts on the bank's one target and is placed there; its body hangs below the playfield.
- `lamp.24.emitter`: the bulb lights the centre post from below; projected onto the post.
- `lamp.61.emitter`: the bulb stands in the bumper's body under its cap; projected onto the bumper.
- `lamp.62.emitter`: the bulb stands in the bumper's body under its cap; projected onto the bumper.
- `lamp.63.emitter`: the bulb stands in the bumper's body under its cap; projected onto the bumper.

## Placements measured on a factory drawing

The table has no object for these parts, or none at the part's own position.

| Placement | Measured on | x, y | Checked on |
| --- | --- | --- | --- |
| `gi.relay.g03.emitter` | manual.pdf PDF page 99 | 0.093, 0.786 | manual.pdf PDF page 66 |
| `gi.relay.g09.emitter` | manual.pdf PDF page 99 | 0.059, 0.45 | manual.pdf PDF page 66 |
| `gi.relay.v05.emitter` | manual.pdf PDF page 99 | 0.272, 0.112 | manual.pdf PDF page 66 |
| `gi.relay.y04.emitter` | manual.pdf PDF page 99 | 0.817, 0.787 | manual.pdf PDF page 66 |
| `gi.relay.y12.emitter` | manual.pdf PDF page 99 | 0.913, 0.135 | manual.pdf PDF page 66 |
| `lamp.1.emitter` | manual.pdf PDF page 35 | 0.049, 0.882 | manual.pdf PDF page 31 |
| `lamp.10.emitter` | manual.pdf PDF page 66 | 0.556, 0.727 | manual.pdf PDF page 35 |
| `lamp.11.emitter` | manual.pdf PDF page 66 | 0.569, 0.796 | manual.pdf PDF page 35 |
| `lamp.12.emitter` | manual.pdf PDF page 66 | 0.457, 0.826 | manual.pdf PDF page 35 |
| `lamp.13.emitter` | manual.pdf PDF page 66 | 0.333, 0.799 | manual.pdf PDF page 35 |
| `lamp.14.emitter` | manual.pdf PDF page 66 | 0.363, 0.727 | manual.pdf PDF page 35 |
| `lamp.15.emitter` | manual.pdf PDF page 66 | 0.283, 0.653 | manual.pdf PDF page 35 |
| `lamp.16.emitter` | manual.pdf PDF page 66 | 0.637, 0.653 | manual.pdf PDF page 35 |
| `lamp.17.emitter` | manual.pdf PDF page 66 | 0.298, 0.451 | manual.pdf PDF page 35 |
| `lamp.18.emitter` | manual.pdf PDF page 66 | 0.311, 0.475 | manual.pdf PDF page 35 |
| `lamp.19.emitter` | manual.pdf PDF page 66 | 0.316, 0.499 | manual.pdf PDF page 35 |
| `lamp.2.emitter` | manual.pdf PDF page 35 | 0.05, 0.893 | manual.pdf PDF page 31 |
| `lamp.20.emitter` | manual.pdf PDF page 66 | 0.317, 0.524 | manual.pdf PDF page 35 |
| `lamp.21.emitter` | manual.pdf PDF page 66 | 0.312, 0.548 | manual.pdf PDF page 35 |
| `lamp.22.emitter` | manual.pdf PDF page 66 | 0.306, 0.572 | manual.pdf PDF page 35 |
| `lamp.23.emitter` | manual.pdf PDF page 66 | 0.446, 0.858 | manual.pdf PDF page 35 |
| `lamp.25.emitter` | manual.pdf PDF page 66 | 0.562, 0.427 | manual.pdf PDF page 35 |
| `lamp.26.emitter` | manual.pdf PDF page 66 | 0.572, 0.458 | manual.pdf PDF page 35 |
| `lamp.27.emitter` | manual.pdf PDF page 66 | 0.582, 0.49 | manual.pdf PDF page 35 |
| `lamp.28.emitter` | manual.pdf PDF page 66 | 0.591, 0.52 | manual.pdf PDF page 35 |
| `lamp.29.emitter` | manual.pdf PDF page 66 | 0.602, 0.552 | manual.pdf PDF page 35 |
| `lamp.3.emitter` | manual.pdf PDF page 35 | 0.05, 0.905 | manual.pdf PDF page 31 |
| `lamp.30.emitter` | manual.pdf PDF page 66 | 0.609, 0.582 | manual.pdf PDF page 35 |
| `lamp.31.emitter` | manual.pdf PDF page 66 | 0.836, 0.172 | manual.pdf PDF page 35 |
| `lamp.32.emitter` | manual.pdf PDF page 66 | 0.803, 0.212 | manual.pdf PDF page 35 |
| `lamp.33.emitter` | manual.pdf PDF page 66 | 0.655, 0.393 | manual.pdf PDF page 35 |
| `lamp.34.emitter` | manual.pdf PDF page 66 | 0.666, 0.429 | manual.pdf PDF page 35 |
| `lamp.35.emitter` | manual.pdf PDF page 66 | 0.681, 0.457 | manual.pdf PDF page 35 |
| `lamp.36.emitter` | manual.pdf PDF page 99 | 0.689, 0.488 | manual.pdf PDF page 35 |
| `lamp.37.emitter` | manual.pdf PDF page 66 | 0.696, 0.519 | manual.pdf PDF page 35 |
| `lamp.38.emitter` | manual.pdf PDF page 66 | 0.707, 0.553 | manual.pdf PDF page 35 |
| `lamp.39.emitter` | manual.pdf PDF page 66 | 0.718, 0.581 | manual.pdf PDF page 35 |
| `lamp.4.emitter` | manual.pdf PDF page 35 | 0.05, 0.918 | manual.pdf PDF page 31 |
| `lamp.40.emitter` | manual.pdf PDF page 66 | 0.379, 0.198 | manual.pdf PDF page 35 |
| `lamp.41.emitter` | manual.pdf PDF page 66 | 0.051, 0.711 | manual.pdf PDF page 35 |
| `lamp.42.emitter` | manual.pdf PDF page 66 | 0.132, 0.683 | manual.pdf PDF page 35 |
| `lamp.43.emitter` | manual.pdf PDF page 66 | 0.781, 0.683 | manual.pdf PDF page 35 |
| `lamp.44.emitter` | manual.pdf PDF page 66 | 0.862, 0.711 | manual.pdf PDF page 35 |
| `lamp.45.emitter` | manual.pdf PDF page 66 | 0.522, 0.399 | manual.pdf PDF page 35 |
| `lamp.46.emitter` | manual.pdf PDF page 66 | 0.584, 0.367 | manual.pdf PDF page 35 |
| `lamp.47.emitter` | manual.pdf PDF page 66 | 0.656, 0.345 | manual.pdf PDF page 35 |
| `lamp.48.emitter` | manual.pdf PDF page 66 | 0.758, 0.301 | manual.pdf PDF page 35 |
| `lamp.49.emitter` | manual.pdf PDF page 66 | 0.102, 0.39 | manual.pdf PDF page 35 |
| `lamp.5.emitter` | manual.pdf PDF page 35 | 0.051, 0.93 | manual.pdf PDF page 31 |
| `lamp.50.emitter` | manual.pdf PDF page 66 | 0.076, 0.329 | manual.pdf PDF page 35 |
| `lamp.51.emitter` | manual.pdf PDF page 66 | 0.059, 0.274 | manual.pdf PDF page 35 |
| `lamp.52.emitter` | manual.pdf PDF page 66 | 0.238, 0.426 | manual.pdf PDF page 35 |
| `lamp.53.emitter` | manual.pdf PDF page 66 | 0.237, 0.398 | manual.pdf PDF page 35 |
| `lamp.54.emitter` | manual.pdf PDF page 66 | 0.205, 0.348 | manual.pdf PDF page 35 |
| `lamp.57.emitter` | manual.pdf PDF page 66 | 0.367, 0.074 | manual.pdf PDF page 35 |
| `lamp.58.emitter` | manual.pdf PDF page 66 | 0.466, 0.08 | manual.pdf PDF page 35 |
| `lamp.59.emitter` | manual.pdf PDF page 66 | 0.562, 0.074 | manual.pdf PDF page 35 |
| `lamp.6.emitter` | manual.pdf PDF page 35 | 0.051, 0.942 | manual.pdf PDF page 31 |
| `lamp.60.emitter` | manual.pdf PDF page 66 | 0.467, 0.025 | manual.pdf PDF page 35 |
| `lamp.65.emitter` | manual.pdf PDF page 66 | 0.603, 0.311 | manual.pdf PDF page 35 |
| `lamp.66.emitter` | manual.pdf PDF page 66 | 0.626, 0.277 | manual.pdf PDF page 35 |
| `lamp.67.emitter` | manual.pdf PDF page 66 | 0.654, 0.223 | manual.pdf PDF page 35 |
| `lamp.7.emitter` | manual.pdf PDF page 66 | 0.164, 0.635 | manual.pdf PDF page 35 |
| `lamp.8.emitter` | manual.pdf PDF page 66 | 0.755, 0.632 | manual.pdf PDF page 35 |
| `lamp.9.emitter` | manual.pdf PDF page 66 | 0.461, 0.693 | manual.pdf PDF page 35 |
| `solenoid.22.emitter` | manual.pdf PDF page 99 | 0.722, 0.308 | manual.pdf PDF page 31 |
| `solenoid.23.left.emitter` | manual.pdf PDF page 31 | 0.73, 0.108 | no second callout, see below |
| `solenoid.23.right.emitter` | manual.pdf PDF page 31 | 0.773, 0.184 | no second callout, see below |
| `solenoid.32.emitter` | manual.pdf PDF page 99 | 0.06, 0.293 | manual.pdf PDF page 31 |
| `solenoid.8.bumpers.emitter` | manual.pdf PDF page 99 | 0.629, 0.24 | manual.pdf PDF page 31 |
| `solenoid.8.mystery-ball.emitter` | manual.pdf PDF page 99 | 0.806, 0.187 | manual.pdf PDF page 31 |
| `solenoid.8.ramp.emitter` | manual.pdf PDF page 99 | 0.224, 0.365 | manual.pdf PDF page 31 |
| `switch.11.sensor` | manual.pdf PDF page 29 | 0.717, 0.926 | manual.pdf PDF page 66 |
| `switch.12.sensor` | manual.pdf PDF page 29 | 0.767, 0.911 | manual.pdf PDF page 66 |
| `switch.13.sensor` | manual.pdf PDF page 29 | 0.815, 0.9 | manual.pdf PDF page 66 |
| `switch.33.sensor` | manual.pdf PDF page 31 | 0.745, 0.138 | no second callout, see below |
| `switch.34.sensor` | manual.pdf PDF page 31 | 0.793, 0.159 | no second callout, see below |
| `switch.35.sensor` | manual.pdf PDF page 31 | 0.839, 0.138 | no second callout, see below |
| `switch.36.sensor` | manual.pdf PDF page 31 | 0.792, 0.117 | no second callout, see below |
| `switch.43.sensor` | manual.pdf PDF page 66 | 0.713, 0.094 | manual.pdf PDF page 29 |
| `switch.44.sensor` | manual.pdf PDF page 66 | 0.612, 0.174 | no second callout, see below |
| `switch.49.sensor` | manual.pdf PDF page 66 | 0.31, 0.292 | no second callout, see below |
| `switch.50.sensor` | manual.pdf PDF page 66 | 0.526, 0.29 | no second callout, see below |
| `switch.51.sensor` | manual.pdf PDF page 66 | 0.335, 0.359 | no second callout, see below |
| `switch.59.lower.sensor` | manual.pdf PDF page 66 | 0.241, 0.76 | no second callout, see below |
| `switch.59.upper.sensor` | manual.pdf PDF page 66 | 0.206, 0.714 | no second callout, see below |
| `switch.62.lower.sensor` | manual.pdf PDF page 66 | 0.664, 0.765 | no second callout, see below |
| `switch.62.upper.sensor` | manual.pdf PDF page 66 | 0.697, 0.718 | no second callout, see below |
| `switch.81.sensor` | manual.pdf PDF page 66 | 0.688, 0.856 | manual.pdf PDF page 29 |
| `switch.83.sensor` | manual.pdf PDF page 66 | 0.254, 0.879 | manual.pdf PDF page 29 |

Placements the callout check leaves out:

- `lamp.55.emitter`: the number box stands on the sign and no socket is drawn; the placement is the bulb mesh the table draws there.
- `lamp.56.emitter`: the number box stands on the sign and no socket is drawn; the placement is the bulb mesh the table draws there.
- `lamp.64.emitter`: the number box stands on the sign and no socket is drawn; the placement is the bulb mesh the table draws there.
- `solenoid.23.left.emitter`: measured on the flash lamp drawing, inside its controls; the Mystery Ball assembly drawing (PDF page 93, top view) shows the same two #89 bulbs, a stand-up socket 077-5103-00 at the upper right and a lay-down socket 077-5100-00 at the left, turned by a quarter.
- `solenoid.23.right.emitter`: measured on the flash lamp drawing, inside its controls; the Mystery Ball assembly drawing (PDF page 93, top view) shows the same two #89 bulbs, a stand-up socket 077-5103-00 at the upper right and a lay-down socket 077-5100-00 at the left, turned by a quarter.
- `solenoid.5.effect`: box 5 on PDF page 31 names the whole bank and is printed on its silhouette beside targets 2 and 3; the assembly drawing (PDF page 86) shows the coil body behind the bank between targets 4 and 5, and the effect is placed on the middle target.
- `switch.15.sensor`: the box names the upper beam of the dual opto boards and marks no part of its own; the trough assembly drawing (PDF page 79) shows both beams on one board at the up-kicker, and the kicker's own callout is checked for switch 14.
- `switch.33.sensor`: the stacked boxes 33-36 name the Mystery Ball assembly and no single opto; the opto is measured on the assembly drawing (PDF page 93), registered onto the coil drawing's outline of the same board by its corners, the two bulbs and the magnet core (every left-out control within 5 pixels).
- `switch.34.sensor`: the stacked boxes 33-36 name the Mystery Ball assembly and no single opto; the opto is measured on the assembly drawing (PDF page 93), registered onto the coil drawing's outline of the same board by its corners, the two bulbs and the magnet core (every left-out control within 5 pixels).
- `switch.35.sensor`: the stacked boxes 33-36 name the Mystery Ball assembly and no single opto; the opto is measured on the assembly drawing (PDF page 93), registered onto the coil drawing's outline of the same board by its corners, the two bulbs and the magnet core (every left-out control within 5 pixels).
- `switch.36.sensor`: the stacked boxes 33-36 name the Mystery Ball assembly and no single opto; the opto is measured on the assembly drawing (PDF page 93), registered onto the coil drawing's outline of the same board by its corners, the two bulbs and the magnet core (every left-out control within 5 pixels).
- `switch.44.sensor`: the number box on the switch location drawing (PDF page 29) covers the up-kicker and marks no switch; the switch is measured where it sticks out of the housing on page 66, within 0.013 of the distance the assembly drawing (PDF page 90) gives.
- `switch.49.sensor`: the number box on the switch location drawing (PDF page 29) stands on the bumper and marks no switch; the stack is measured with the bumper assembly drawing (PDF page 83), and page 66 draws its body within 4 pixels, below 0.01, of that place.
- `switch.50.sensor`: the number box on the switch location drawing (PDF page 29) stands on the bumper and marks no switch; the stack is measured with the bumper assembly drawing (PDF page 83), and page 66 draws its body within 4 pixels, below 0.01, of that place.
- `switch.51.sensor`: the number box on the switch location drawing (PDF page 29) stands on the bumper and marks no switch; the stack is measured with the bumper assembly drawing (PDF page 83), and page 66 draws its body within 4 pixels, below 0.01, of that place.
- `switch.59.lower.sensor`: the location drawings cover the blade switch with its number box, so none of them checks it; it is measured with the slingshot assembly drawing (PDF page 84), and the photograph of the underside (IPDB image-13.jpg) shows the stack within 0.01 of that place.
- `switch.59.upper.sensor`: the location drawings cover the blade switch with its number box, so none of them checks it; it is measured with the slingshot assembly drawing (PDF page 84), and the photograph of the underside (IPDB image-13.jpg) shows the stack within 0.01 of that place.
- `switch.62.lower.sensor`: the location drawings cover the blade switch with its number box, so none of them checks it; it is measured with the slingshot assembly drawing (PDF page 84), and the photograph of the underside (IPDB image-13.jpg) shows the stack within 0.01 of that place.
- `switch.62.upper.sensor`: the location drawings cover the blade switch with its number box, so none of them checks it; it is measured with the slingshot assembly drawing (PDF page 84), and wires hide this stack in the photograph of the underside, so it is placed like the rear stack of the left slingshot, the same assembly.

## Promotion decision

author_ready: every used or optional playfield device has a placement confirmed on a factory drawing or projected onto a confirmed part, and every other device has a controlled not-applicable record.
