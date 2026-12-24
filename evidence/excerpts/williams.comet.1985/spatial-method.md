# Comet (Williams, 1985) — how the positions were measured

`reviewed: true`; written by the curator from the seeds and retained reads on 2026-12-24
`source: tools/seeds/williams/comet-1985-photo-register.json, comet-1985-sign.json, comet-1985-callouts.json, comet-1985-geometry.json`

Coordinates are fractions of the retained table's playfield, 952 x 1974 units, x from the left, y from the rear.

## Photo register

The table draws its playfield picture edge to edge. The picture shows a real board with its artwork, inserts, slots and drilled
holes, so a hole in it is a measured hole. Independent readers listed the features of each picture on enlarged tiles with a
pixel grid; they had descriptions of the parts but no coordinates and no definition. The reads, tasks and matches are retained
at `external:pinmame-review-artifacts/williams.comet.1985/photo-reads`.

| Page | Picture | Controls |
| --- | --- | --- |
| `table-playfield` | the table's `Comet-Playfield.png` | the frame |
| `bare-top` | bare board from above, post 3938499 | inserts, holes and slots all over the board |
| `bare-underside` | another bare board from below, post 3963414 | the same |
| `bare-top-whole` | a third bare board, IPDB image 14 | holes, inserts and the corners of the printed area |
| `bare-top-rear` | the rear half of the third board, IPDB image 15 | the same |
| `wired-underside-1` | underside of a machine, post 5162793 | lane slots and holes in the plane of the board |
| `wired-underside-2` | underside of another machine, post 4118538 | the same |

Lamps 9-56 and 60-64, the illumination sockets and the four playfield flash lamps are measured on `table-playfield` and checked
on the bare boards that show them. At least one check of each is enclosed by that page's controls. The seven modelled
illumination bulbs, the bumpers and the table's insert lights check them as well. `open_holes` in the seed lists every round
hole of the picture with the position or the part that fills it, so that no socket is left out.

The wired undersides serve only for the two switches that no bare board shows. The lane-change switch lies inside the controls of
both. The playfield tilt lies about 0.07 in front of and beside them; the two machines place it 0.024 apart, and the callout check
decides it.

Excluded: the two rectangular notches of the board's front corners, which the playfield picture draws about 0.02 off, and reads
that their reader marked as unsure.

## The ONE MILLION sign (lamp 59)

The sign stands on a bracket behind the Cycle Jump's upper ring, above the playfield, so no picture of the board shows it. Its
two sockets are projected onto the playfield from the face that the table models, `millionbackglass_prim`, a quarter of the
width in from each end, where owner-photographs.md shows them. Three photographs of two assembled machines test the model. Each is
seen through a camera fitted on 36 to 39 lamp inserts; the middle of the words `ONE MILLION`, at their height on the model, lies
0.017, 0.018 and 0.030 from the middle of the modelled face. A fourth and a fifth picture were read and not used: one crops the
sign, the other looks down so steeply that its camera cannot be told from its height.

The test does not settle the place, because each photograph borrows the height of the words from the model. With the lens that
its controls allow and that moves the words most, and reads one pixel off, the higher photograph of machine 1 sees them 0.038
away, more than the limit of 0.035. With the height left free, the three photographs together put the words 0.040 from the
model with their best lenses and up to 0.078 with others. Both sockets are therefore observed only.

## Factory drawings

The callouts of the three location drawings check every playfield switch, coil and lamp that they number. Two of them are not
used. Callout 30 ends beside the right flipper, 0.12 from the switch that photographs show. The lamp drawing numbers neither 57
nor 59.
