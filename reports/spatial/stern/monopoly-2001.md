# Monopoly (Stern, 2001) spatial audit

Retained VPX SHA-256 `f3daad3b47aa22edb8b91c06c56ad889b7e6d6e3cb0aa29a658f5c0343265505`; script `07ab03e016d4448313f21820c741b383321fdb8e0c2626bb87a855203c1931c4`; 945-file extraction manifest `56c1cea89dce21438d56bb627227a5480c1b50592f954708343c4cbf135fe8dd`; manual `cfe48605625a5dc2e16bda6d1dec9b138fa1d78ec891e59c1bdfce64b1079456`.

Bounds: `left=0 top=0 right=952 bottom=2115`. Table coordinates are x/952 and y/2115, rounded to at most six places.

163 devices have 192 placements; 54 devices have a controlled `not_applicable` record.

## Drawing callout check

A placement is validated when its own callout on the factory location drawing (each callout paired with at most one placement of its label, nearest first) lands within 0.07 normalized of it under two least-squares fits of that page: one on independently read controls (jet-bumper caps and flipper pivots, or another crisp mechanism feature where balloons hide a pivot), and one, measured leave-one-out, on the page's other callout reads, from which any read beyond the limit is dropped. Placements without such a read keep their table status. Placements measured on a drawing are never checked against it. It validates 183 of the 183 placements it checks ([seed](../../../tools/seeds/stern/monopoly-2001-callouts.json)).

## Placements projected from another table object

- `switch.14.sensor`: the beam crosses the trough's up-kicker position; projected onto the table's trough release kicker.
- `switch.15.sensor`: the beam crosses the trough's up-kicker position; projected onto the table's trough release kicker.
- `switch.30.sensor`: the mini flipper's shaft, which the motor turns and whose driven wheel works the home switch; projected onto the table's mini flipper.
- `solenoid.13.effect`: the coil turns the vault door; projected onto the table wall above the vault opening, whose middle is the middle of the closed door.
- `solenoid.14.effect`: the bat's pivot, where the coil acts.
- `solenoid.2.effect`: the coil's arm strikes the ball resting on the shooter lane switch; projected onto that switch.
- `solenoid.25.effect`: the mini flipper's shaft, which the motor turns and whose driven wheel works the home switch; projected onto the table's mini flipper.
- `solenoid.46.effect`: the bat's pivot, where the coil acts.
- `solenoid.48.effect`: the bat's pivot, where the coil acts.
- `solenoid.6.effect`: the coil turns the vault door; projected onto the table wall above the vault opening, whose middle is the middle of the closed door.
- `solenoid.8.effect`: the coil kicks the balls in the lock lane from its front end; projected onto the table's front lock position.
- `lamp.41.emitter`: the bulb stands in the bumper's body under its cap; projected onto the bumper.
- `lamp.42.emitter`: the bulb stands in the bumper's body under its cap; projected onto the bumper.
- `lamp.46.emitter`: the bulb stands in the bumper's body under its cap; projected onto the bumper.
- `lamp.50.emitter`: lamp 50 and flasher 20 light the same insert; projected onto the table's light in it, because the drawings show only the flasher's socket.
- `lamp.60.emitter`: the bulb stands in the bumper's body under its cap; projected onto the bumper.
- `lamp.61.emitter`: the bulb stands in the bumper's body under its cap; projected onto the bumper.
- `lamp.62.emitter`: the bulb stands in the bumper's body under its cap; projected onto the bumper.

## Placements measured on a factory drawing

The table has no object for these parts, or none at the part's own position.

| Placement | Measured on | x, y | Checked on |
| --- | --- | --- | --- |
| `display.electric-company.display` | manual.pdf PDF page 36 | 0.232, 0.307 | manual.pdf PDF page 40 |
| `gi.relay.g1.emitter` | manual.pdf PDF page 110 | 0.263, 0.815 | photos/playfield-scan-75dpi.png |
| `gi.relay.g2.emitter` | manual.pdf PDF page 110 | 0.204, 0.792 | photos/playfield-scan-75dpi.png |
| `gi.relay.g3.emitter` | manual.pdf PDF page 110 | 0.275, 0.76 | manual.pdf PDF page 82 |
| `gi.relay.g4.emitter` | manual.pdf PDF page 110 | 0.154, 0.624 | manual.pdf PDF page 82 |
| `gi.relay.g5.emitter` | manual.pdf PDF page 110 | 0.133, 0.592 | manual.pdf PDF page 82 |
| `gi.relay.v1.emitter` | manual.pdf PDF page 110 | 0.115, 0.069 | manual.pdf PDF page 82 |
| `gi.relay.v2.emitter` | manual.pdf PDF page 110 | 0.206, 0.07 | manual.pdf PDF page 82 |
| `gi.relay.v3.emitter` | manual.pdf PDF page 110 | 0.287, 0.073 | manual.pdf PDF page 82 |
| `gi.relay.v4.emitter` | manual.pdf PDF page 110 | 0.377, 0.073 | manual.pdf PDF page 82 |
| `gi.relay.v5.emitter` | manual.pdf PDF page 110 | 0.443, 0.045 | manual.pdf PDF page 82 |
| `gi.relay.v6.emitter` | manual.pdf PDF page 110 | 0.516, 0.051 | manual.pdf PDF page 82 |
| `gi.relay.v7.emitter` | manual.pdf PDF page 110 | 0.631, 0.012 | manual.pdf PDF page 82 |
| `gi.relay.v8.emitter` | manual.pdf PDF page 110 | 0.751, 0.02 | manual.pdf PDF page 82 |
| `gi.relay.y1.emitter` | manual.pdf PDF page 110 | 0.748, 0.814 | photos/playfield-scan-75dpi.png |
| `gi.relay.y2.emitter` | manual.pdf PDF page 110 | 0.795, 0.795 | photos/playfield-scan-75dpi.png |
| `gi.relay.y3.emitter` | manual.pdf PDF page 110 | 0.738, 0.76 | manual.pdf PDF page 82 |
| `gi.relay.y4.emitter` | manual.pdf PDF page 110 | 0.898, 0.639 | manual.pdf PDF page 82 |
| `gi.relay.y5.emitter` | manual.pdf PDF page 110 | 0.86, 0.399 | manual.pdf PDF page 82 |
| `gi.relay.y6.emitter` | manual.pdf PDF page 110 | 0.058, 0.334 | manual.pdf PDF page 82 |
| `gi.relay.y7.emitter` | manual.pdf PDF page 110 | 0.05, 0.298 | manual.pdf PDF page 82 |
| `gi.relay.y8.emitter` | manual.pdf PDF page 110 | 0.846, 0.215 | manual.pdf PDF page 82 |
| `gi.relay.y9.emitter` | manual.pdf PDF page 110 | 0.941, 0.058 | manual.pdf PDF page 82 |
| `lamp.1.emitter` | manual.pdf PDF page 110 | 0.123, 0.71 | manual.pdf PDF page 40 |
| `lamp.10.emitter` | manual.pdf PDF page 110 | 0.456, 0.73 | manual.pdf PDF page 40 |
| `lamp.11.emitter` | manual.pdf PDF page 110 | 0.444, 0.711 | manual.pdf PDF page 40 |
| `lamp.12.emitter` | manual.pdf PDF page 110 | 0.403, 0.706 | manual.pdf PDF page 40 |
| `lamp.13.emitter` | manual.pdf PDF page 110 | 0.382, 0.686 | manual.pdf PDF page 40 |
| `lamp.14.emitter` | manual.pdf PDF page 110 | 0.338, 0.677 | manual.pdf PDF page 40 |
| `lamp.15.emitter` | manual.pdf PDF page 110 | 0.325, 0.657 | manual.pdf PDF page 40 |
| `lamp.16.emitter` | manual.pdf PDF page 110 | 0.283, 0.652 | manual.pdf PDF page 40 |
| `lamp.17.emitter` | manual.pdf PDF page 110 | 0.256, 0.631 | manual.pdf PDF page 40 |
| `lamp.18.emitter` | manual.pdf PDF page 110 | 0.284, 0.61 | manual.pdf PDF page 40 |
| `lamp.19.emitter` | manual.pdf PDF page 110 | 0.325, 0.605 | manual.pdf PDF page 40 |
| `lamp.2.emitter` | manual.pdf PDF page 110 | 0.376, 0.776 | manual.pdf PDF page 40 |
| `lamp.20.emitter` | manual.pdf PDF page 110 | 0.339, 0.585 | manual.pdf PDF page 40 |
| `lamp.21.emitter` | manual.pdf PDF page 110 | 0.38, 0.575 | manual.pdf PDF page 40 |
| `lamp.22.emitter` | manual.pdf PDF page 110 | 0.406, 0.557 | manual.pdf PDF page 40 |
| `lamp.23.emitter` | manual.pdf PDF page 110 | 0.446, 0.551 | manual.pdf PDF page 40 |
| `lamp.24.emitter` | manual.pdf PDF page 110 | 0.457, 0.532 | manual.pdf PDF page 40 |
| `lamp.25.emitter` | manual.pdf PDF page 110 | 0.502, 0.517 | manual.pdf PDF page 40 |
| `lamp.26.emitter` | manual.pdf PDF page 110 | 0.547, 0.531 | manual.pdf PDF page 40 |
| `lamp.27.emitter` | manual.pdf PDF page 110 | 0.559, 0.551 | manual.pdf PDF page 40 |
| `lamp.28.emitter` | manual.pdf PDF page 110 | 0.603, 0.557 | manual.pdf PDF page 40 |
| `lamp.29.emitter` | manual.pdf PDF page 110 | 0.626, 0.574 | manual.pdf PDF page 40 |
| `lamp.3.emitter` | manual.pdf PDF page 110 | 0.439, 0.781 | manual.pdf PDF page 40 |
| `lamp.30.emitter` | manual.pdf PDF page 110 | 0.667, 0.584 | manual.pdf PDF page 40 |
| `lamp.31.emitter` | manual.pdf PDF page 110 | 0.682, 0.605 | manual.pdf PDF page 40 |
| `lamp.32.emitter` | manual.pdf PDF page 110 | 0.722, 0.61 | manual.pdf PDF page 40 |
| `lamp.33.emitter` | manual.pdf PDF page 110 | 0.753, 0.63 | manual.pdf PDF page 40 |
| `lamp.34.emitter` | manual.pdf PDF page 110 | 0.723, 0.651 | manual.pdf PDF page 40 |
| `lamp.35.emitter` | manual.pdf PDF page 110 | 0.681, 0.656 | manual.pdf PDF page 40 |
| `lamp.36.emitter` | manual.pdf PDF page 110 | 0.667, 0.676 | manual.pdf PDF page 40 |
| `lamp.37.emitter` | manual.pdf PDF page 110 | 0.627, 0.687 | manual.pdf PDF page 40 |
| `lamp.38.emitter` | manual.pdf PDF page 110 | 0.602, 0.706 | manual.pdf PDF page 40 |
| `lamp.39.emitter` | manual.pdf PDF page 110 | 0.558, 0.711 | manual.pdf PDF page 40 |
| `lamp.4.emitter` | manual.pdf PDF page 110 | 0.501, 0.782 | manual.pdf PDF page 40 |
| `lamp.40.emitter` | manual.pdf PDF page 110 | 0.551, 0.73 | manual.pdf PDF page 40 |
| `lamp.43.emitter` | manual.pdf PDF page 36 | 0.3, 0.492 | manual.pdf PDF page 40 |
| `lamp.44.emitter` | manual.pdf PDF page 36 | 0.314, 0.497 | manual.pdf PDF page 40 |
| `lamp.45.emitter` | manual.pdf PDF page 110 | 0.276, 0.526 | manual.pdf PDF page 40 |
| `lamp.47.board.emitter` | manual.pdf PDF page 110 | 0.502, 0.583 | manual.pdf PDF page 40 |
| `lamp.47.sign.emitter` | manual.pdf PDF page 40 | 0.207, 0.555 | manual.pdf PDF page 36 |
| `lamp.48.emitter` | manual.pdf PDF page 36 | 0.124, 0.059 | manual.pdf PDF page 40 |
| `lamp.49.board.emitter` | manual.pdf PDF page 110 | 0.502, 0.678 | manual.pdf PDF page 40 |
| `lamp.49.sign.emitter` | manual.pdf PDF page 40 | 0.183, 0.536 | no second callout, see below |
| `lamp.5.emitter` | manual.pdf PDF page 110 | 0.566, 0.781 | manual.pdf PDF page 40 |
| `lamp.51.emitter` | manual.pdf PDF page 110 | 0.541, 0.409 | manual.pdf PDF page 40 |
| `lamp.52.emitter` | manual.pdf PDF page 110 | 0.616, 0.422 | manual.pdf PDF page 40 |
| `lamp.53.emitter` | manual.pdf PDF page 110 | 0.735, 0.52 | manual.pdf PDF page 40 |
| `lamp.54.emitter` | manual.pdf PDF page 110 | 0.708, 0.551 | manual.pdf PDF page 40 |
| `lamp.55.emitter` | manual.pdf PDF page 110 | 0.735, 0.579 | manual.pdf PDF page 40 |
| `lamp.56.emitter` | manual.pdf PDF page 110 | 0.794, 0.411 | manual.pdf PDF page 40 |
| `lamp.57.emitter` | manual.pdf PDF page 110 | 0.152, 0.035 | manual.pdf PDF page 40 |
| `lamp.58.emitter` | manual.pdf PDF page 110 | 0.238, 0.035 | manual.pdf PDF page 40 |
| `lamp.59.emitter` | manual.pdf PDF page 110 | 0.325, 0.035 | manual.pdf PDF page 40 |
| `lamp.6.emitter` | manual.pdf PDF page 110 | 0.64, 0.775 | manual.pdf PDF page 40 |
| `lamp.63.emitter` | manual.pdf PDF page 36 | 0.481, 0.08 | manual.pdf PDF page 40 |
| `lamp.64.emitter` | manual.pdf PDF page 36 | 0.481, 0.08 | manual.pdf PDF page 40 |
| `lamp.65.emitter` | manual.pdf PDF page 110 | 0.598, 0.27 | manual.pdf PDF page 40 |
| `lamp.66.emitter` | manual.pdf PDF page 110 | 0.645, 0.283 | manual.pdf PDF page 40 |
| `lamp.67.emitter` | manual.pdf PDF page 110 | 0.534, 0.381 | manual.pdf PDF page 40 |
| `lamp.68.emitter` | manual.pdf PDF page 71 | 0.494, 0.451 | manual.pdf PDF page 40 |
| `lamp.69.emitter` | manual.pdf PDF page 110 | 0.55, 0.334 | manual.pdf PDF page 40 |
| `lamp.7.emitter` | manual.pdf PDF page 110 | 0.497, 0.821 | manual.pdf PDF page 40 |
| `lamp.70.emitter` | manual.pdf PDF page 110 | 0.47, 0.342 | manual.pdf PDF page 40 |
| `lamp.71.emitter` | manual.pdf PDF page 110 | 0.504, 0.248 | manual.pdf PDF page 40 |
| `lamp.72.emitter` | manual.pdf PDF page 110 | 0.55, 0.26 | manual.pdf PDF page 40 |
| `lamp.73.emitter` | manual.pdf PDF page 110 | 0.702, 0.278 | manual.pdf PDF page 40 |
| `lamp.74.emitter` | manual.pdf PDF page 110 | 0.682, 0.317 | manual.pdf PDF page 40 |
| `lamp.75.emitter` | manual.pdf PDF page 110 | 0.661, 0.365 | manual.pdf PDF page 40 |
| `lamp.76.emitter` | manual.pdf PDF page 110 | 0.789, 0.264 | manual.pdf PDF page 40 |
| `lamp.77.emitter` | manual.pdf PDF page 110 | 0.807, 0.29 | manual.pdf PDF page 40 |
| `lamp.78.emitter` | manual.pdf PDF page 110 | 0.759, 0.306 | manual.pdf PDF page 40 |
| `lamp.79.emitter` | manual.pdf PDF page 110 | 0.776, 0.333 | manual.pdf PDF page 40 |
| `lamp.8.emitter` | manual.pdf PDF page 110 | 0.875, 0.723 | manual.pdf PDF page 40 |
| `lamp.80.emitter` | manual.pdf PDF page 110 | 0.727, 0.35 | manual.pdf PDF page 40 |
| `lamp.9.emitter` | manual.pdf PDF page 110 | 0.501, 0.744 | manual.pdf PDF page 40 |
| `solenoid.19.emitter` | manual.pdf PDF page 36 | 0.844, 0.186 | manual.pdf PDF page 36 |
| `solenoid.20.above.emitter` | manual.pdf PDF page 36 | 0.846, 0.436 | manual.pdf PDF page 36 |
| `solenoid.20.below.emitter` | manual.pdf PDF page 110 | 0.83, 0.352 | manual.pdf PDF page 36 |
| `solenoid.21.above.emitter` | manual.pdf PDF page 36 | 0.197, 0.092 | manual.pdf PDF page 36 |
| `solenoid.21.below.emitter` | manual.pdf PDF page 110 | 0.277, 0.166 | manual.pdf PDF page 36 |
| `solenoid.22.above.emitter` | manual.pdf PDF page 36 | 0.147, 0.437 | manual.pdf PDF page 36 |
| `solenoid.22.below.emitter` | manual.pdf PDF page 71 | 0.173, 0.438 | manual.pdf PDF page 36 |
| `solenoid.23.emitter` | manual.pdf PDF page 36 | 0.054, 0.737 | manual.pdf PDF page 36 |
| `solenoid.27.effect` | manual.pdf PDF page 71 | 0.577, 0.463 | manual.pdf PDF page 82 |
| `solenoid.29.emitter` | manual.pdf PDF page 36 | 0.942, 0.732 | manual.pdf PDF page 36 |
| `solenoid.33.effect` | manual.pdf PDF page 82 | 0.081, 0.67 | no second callout, see below |
| `solenoid.34.effect` | manual.pdf PDF page 82 | 0.507, 0.863 | no second callout, see below |
| `solenoid.35.effect` | manual.pdf PDF page 82 | 0.853, 0.664 | no second callout, see below |
| `switch.11.sensor` | manual.pdf PDF page 82 | 0.725, 0.915 | manual.pdf PDF page 71 |
| `switch.12.sensor` | manual.pdf PDF page 82 | 0.769, 0.906 | manual.pdf PDF page 71 |
| `switch.13.sensor` | manual.pdf PDF page 82 | 0.813, 0.896 | manual.pdf PDF page 71 |
| `switch.41.sensor` | manual.pdf PDF page 82 | 0.06, 0.53 | manual.pdf PDF page 71 |
| `switch.42.sensor` | manual.pdf PDF page 82 | 0.247, 0.465 | manual.pdf PDF page 71 |
| `switch.43.sensor` | manual.pdf PDF page 82 | 0.143, 0.365 | manual.pdf PDF page 71 |
| `switch.46.front.sensor` | manual.pdf PDF page 82 | 0.439, 0.475 | manual.pdf PDF page 71 |
| `switch.46.rear.sensor` | manual.pdf PDF page 82 | 0.44, 0.45 | manual.pdf PDF page 34 |
| `switch.49.sensor` | manual.pdf PDF page 82 | 0.084, 0.2 | manual.pdf PDF page 71 |
| `switch.50.sensor` | manual.pdf PDF page 82 | 0.328, 0.173 | manual.pdf PDF page 71 |
| `switch.51.sensor` | manual.pdf PDF page 82 | 0.409, 0.257 | manual.pdf PDF page 71 |
| `switch.59.lower.sensor` | manual.pdf PDF page 110 | 0.306, 0.745 | manual.pdf PDF page 34 |
| `switch.59.upper.sensor` | manual.pdf PDF page 110 | 0.272, 0.702 | manual.pdf PDF page 34 |
| `switch.62.lower.sensor` | manual.pdf PDF page 110 | 0.704, 0.745 | manual.pdf PDF page 34 |
| `switch.62.upper.sensor` | manual.pdf PDF page 110 | 0.738, 0.702 | manual.pdf PDF page 34 |
| `switch.81.sensor` | manual.pdf PDF page 82 | 0.726, 0.831 | manual.pdf PDF page 71 |
| `switch.83.sensor` | manual.pdf PDF page 82 | 0.29, 0.849 | manual.pdf PDF page 34 |

Placements the callout check leaves out:

- `lamp.49.sign.emitter`: measured on the lamp drawing inside its controls; the coil drawing covers this half of the sign with box 12 and shows the other half's bulb, which checks lamp 47.
- `solenoid.33.effect`: PDF pages 82 and 105 draw this UK assembly, and no page numbers it. The place is measured on page 82 between controls that enclose it; the outline of page 105 puts it within 0.006. Both are drawings of one manual, and the scanned board, which was not cut for the kit, has no opening there.
- `solenoid.34.effect`: PDF pages 82 and 105 draw this UK assembly, and no page numbers it. The place is measured on page 82 between controls that enclose it; the outline of page 105 puts it within 0.006. Both are drawings of one manual, and the scanned board, which was not cut for the kit, has no opening there.
- `solenoid.35.effect`: PDF pages 82 and 105 draw this UK assembly, and no page numbers it. The place is measured on page 82 between controls that enclose it; the outline of page 105 puts it within 0.006. Both are drawings of one manual, and the scanned board, which was not cut for the kit, has no opening there.
- `switch.15.sensor`: the box 14:15 names both beams of the dual opto boards and marks no part of its own; the trough assembly drawing (PDF page 84) shows both beams on one board at the up-kicker, and the box is checked for switch 14.
- `switch.33.sensor`: one stacked box names all four beams and marks no single one; the table's four triggers lie side by side in front of the bank, within the clear strip the playfield scan shows there and in front of the receiver board R of PDF page 71.
- `switch.34.sensor`: one stacked box names all four beams and marks no single one; the table's four triggers lie side by side in front of the bank, within the clear strip the playfield scan shows there and in front of the receiver board R of PDF page 71.
- `switch.35.sensor`: one stacked box names all four beams and marks no single one; the table's four triggers lie side by side in front of the bank, within the clear strip the playfield scan shows there and in front of the receiver board R of PDF page 71.
- `switch.36.sensor`: one stacked box names all four beams and marks no single one; the table's four triggers lie side by side in front of the bank, within the clear strip the playfield scan shows there and in front of the receiver board R of PDF page 71.

## Promotion decision

author_ready: every used or optional playfield device and the playfield display have a placement confirmed on a factory drawing or projected onto a confirmed part, and every other device has a controlled not-applicable record.
