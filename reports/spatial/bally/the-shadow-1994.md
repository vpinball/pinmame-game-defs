# The Shadow (Bally, 1994) spatial review

Status: partial. Every switch, coil, motor, magnet, lamp, flasher and G.I. bulb of the playfield is placed, 14 of them `observed` only; the other devices carry a controlled `not_applicable` record.

The geometry source is `The Shadow (Bally 1994) VPW Mod v1.0.vpx` (SHA-256 `f256caa5f7af3f17c5da3fa62b23ae49a6f4e9f80ab24acaac953db8d2cfe13e`); its embedded script (SHA-256 `973a9ad5b2ccbc31334dc3752e065f7a94265c69f9a89f3bcf58e2f3eec51f77`) is the runtime binding authority. Exact playfield bounds are `left=0 top=0 right=975 bottom=1974`; every table coordinate is x/975 and y/1974 rounded to six places. Measured places are rounded to three or four.

## Evidence decisions

- The VPW script is the runtime authority; the November 1994 operations manual is the physical inventory, construction and wiring authority; pinned PinMAME owns controller topology; the retained table supplies geometry where the drawings and the real boards agree with it.
- **G.I. and playfield flash bulbs.** 66 holes and openings were measured on a bare reproduction board and checked on a stripped original board; the largest disagreement is 0.0087. Wires on nine undersides decide the string of each bulb (`gi-sockets-and-wires.md`). The table had eight of its bulbs in the wrong string.
- **Parts above the playfield.** Nine photographs from above carry fitted cameras, each with the lens that its own controls give. Two groups of machines, which share no photograph, measured each ramp ring, dome and ramp switch and the mini playfield's side inserts; the published place lies between them. The groups differ by at most 0.02 with the best lens of each photograph. Another lens moves them: where every photograph takes the lens that its controls allow and that moves the part most, and the reads are off by one pixel or by as much as two readers differ, the two places of rings 83 and 84 stand 0.049 and 0.042 apart and those of switches 76 and 77 0.029 and 0.037. With the readers' own reads instead of the worst direction the rings still stand 0.032 and 0.031 apart, beyond the limit of 0.03, and are therefore observed only; the two switches rest on their callouts too, 0.009 and 0.018 from their places.
- **The domes on the back panel** were read anew by two readers, and the first readings were replaced: they marked the middle of the whole lens with the ring behind it, and the two readers the middle of the ribbed face that points to the viewer, up to 14 pixels away on the photographs from low down. Two groups of machines put the left dome at the same place along the panel: over every lens the two places stay within 0.015 of each other in every mixture of the two readers' reads, and within 0.027 with all reads moved in the worst directions. The first number decides, and the limit is 0.02, so the left dome is validated. The middle and the right dome are observed only.
- **The table's picture is stretched.** Read as table units, the round lamp holes of the bare board are about four percent wider than long, and one fit of all photographs is closest when the playfield is 975 by 2122. The cameras use that shape. Places on the wood are normalized to the playfield's edges, so the stretch does not touch them.
- **The table's mini playfield stands in the wrong place**, about 0.07 too far left and front. Its layout is right: carried by the six measured side inserts, its rear inserts and targets lie within 0.025 of the places the photographs show. The four rear drop targets lie behind all six inserts, and the photographs' place for them moves by more than the limit with the lens, so they are observed only. So are the left side targets 71-74, which the photographs put up to 0.047 away.
- **Location drawings.** 109 callouts of 2-39, 2-41 and 2-43 agree with their placements. The mini playfield's insets, fitted on its ten inserts, agree within 0.0245 (limit 0.04). The inserts do not surround the rear bank or the parts at the mini playfield's front, so the insets only check those places.
- **Lockup switches 63-65** are placed at their callouts, which lie on the slot that both bare boards have for the lockup.
- G.I. strings 3 and 4 (the insert strings) and the backbox bulbs of flashers 17, 18 and 26-28 are backbox devices and are not placed.

## Weaker points

- The trough optos share the ball release's place; the drawing spreads 42-45 along the trough to its left.
- The rings turn on the ramps' wires, so their places vary by up to about 0.03 between machines.
- The photographs look at the left side targets 71-74 almost straight down past the cabinet's edge.
- The rear inserts 64, 65, 74 and 75 show on three older photographs too, nearly edge on. Those put the row up to 0.028 further front and are not used.
- The kicker head moves; the 2-43 inset draws it about 0.03 right of the middle of its travel.
- 28 of the 42 bulbs on the wood lie outside the controls of at least one board, because the artwork patches do not reach its edges. Both boards have their own fits and agree on each of them within 0.0062, and controls held out over twice the distance are predicted within 0.02. The report's `photo_register` has the figures.
- Switch 78 is placed by the table and checked by its callout alone; no photograph shows it.

## Second measurements

Distance between each published place and an opening of the bare boards, an interrupter seen from below, or a part located on the photographs from above:

- switch 68: 0.0161
- solenoid 14: 0.0161
- switch 66: 0.0121
- solenoid 12: 0.0121
- switch 67: 0.0066
- solenoid 11: 0.0066
- switch 51: 0.0089
- solenoid 8: 0.0089
- solenoid 16: 0.0089
- switch 55: 0.0076
- solenoid 25: 0.0076
- solenoid 36: 0.0076
- switch 33: 0.0105
- solenoid 35: 0.0087
- switch 47: 0.0091
- switch 15: 0.0006
- switch 16: 0.003
- switch 17: 0.0088
- switch 18: 0.0029
- switch 35: 0.0123
- switch 52: 0.002
- switch 53: 0.0036
- switch 54: 0.0045
- switch 56: 0.0075
- switch 57: 0.0028
- switches 25 and 26: 0.0048
- switches 27 and 28: 0.0042
- solenoids 3 and 4: 0.0259
- solenoids 5 and 6: 0.0217
- lockup slot, its middle: 0.0007
- switch 63: 0.0044
- switch 64: 0.0027
- switch 65: 0.0014
- switch 37: 0.0039
- switch 38: 0.0023
- insert 61: 0.003
- insert 61, other machines: 0.003
- insert 62: 0.003
- insert 62, other machines: 0.003
- insert 63: 0.003
- insert 63, other machines: 0.003
- insert 64: 0.005
- insert 65: 0.006
- insert 71: 0.003
- insert 71, other machines: 0.003
- insert 72: 0.002
- insert 72, other machines: 0.002
- insert 73: 0.001
- insert 73, other machines: 0.001
- insert 74: 0.004
- insert 75: 0.003
- left ramp dome: 0.002
- left ramp dome, other machines: 0.002
- right ramp dome: 0.003
- right ramp dome, other machines: 0.003
- right side dome: 0.003
- right side dome, other machines: 0.003
- ring 81: 0.009
- ring 81, other machines: 0.009
- ring 82: 0.002
- ring 82, other machines: 0.002
- ring 83: 0.003
- ring 83, other machines: 0.003
- ring 84: 0.01
- ring 84, other machines: 0.01
- sun insert: 0.003
- sun insert, other machines: 0.001
- switch 75: 0.004
- switch 75, other machines: 0.004
- switch 76: 0.009
- switch 76, other machines: 0.009
- switch 77: 0.009
- switch 77, other machines: 0.008
- target 81: 0.018
- target 82: 0.018
- target 84: 0.014
- target 85: 0.025
- target 86: 0.019
- target 87: 0.014
- target 88: 0.011

## Parts whose place moves with the lens

The place with the best lenses; worst: how far it moves with every photograph at a lens that raises the residual of its controls by at most a tenth, and with the reads as far off as two readers differ, at least one pixel, in the worst directions; mixed: the same with every mixture of the two readers' reads. Apart: how far the places of two groups of machines stand from each other when both move so. The mixed numbers decide, against 0.03 and, along the back panel, 0.02. For the domes all are along the panel.

The focal lengths tried, in lengths of each photograph's long side: `A` 1.046 to 1.103; `B` 1.051 to 1.088; `C` 1.073 to 1.107; `D` 1.079 to 1.146; `F` 0.988 to 1.084; `G` 1.432 to 1.499; `I` 0.684 to 0.742; `J` 0.64 to 0.708; `M` 0.626 to 0.701. A range ends where the residual of the controls has grown by 10 %.

| part | x | y | height | read error, pixels | worst | mixed | from its object | apart, worst | apart, mixed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ring 83 | 0.629 | 0.149 | 271 | 2.0 | 0.032 | 0.02 | - | - | - |
| ring 83, other machines | 0.624 | 0.145 | 292 | 1.5 | 0.02 | 0.01 | - | 0.049 | 0.032 |
| ring 84 | 0.928 | 0.2 | 243 | 1.0 | 0.013 | 0.009 | - | - | - |
| ring 84, other machines | 0.91 | 0.209 | 284 | 1.0 | 0.011 | 0.005 | - | 0.042 | 0.031 |
| switch 58, on the clear exit tube | 0.475 | 0.046 | 141 | 4.7 | 0.05 | 0.027 | 0.01 | - | - |
| target 85 | 0.176 | 0.048 | 282 | 1.0 | 0.06 | 0.058 | 0.025 | - | - |
| target 86 | 0.232 | 0.047 | 282 | 1.0 | 0.049 | 0.047 | 0.019 | - | - |
| target 87 | 0.288 | 0.047 | 281 | 1.0 | 0.041 | 0.04 | 0.014 | - | - |
| target 88 | 0.343 | 0.046 | 279 | 1.0 | 0.035 | 0.033 | 0.011 | - | - |
| left panel dome | 0.65 | 0.033 | 239 | 4.7 | 0.011 | 0.005 | - | - | - |
| left panel dome, other machines | 0.656 | 0.027 | 232 | 12.5 | 0.012 | 0.007 | - | 0.027 | 0.015 |
| middle panel dome | 0.773 | 0.028 | 237 | 5.7 | 0.017 | 0.008 | - | - | - |
| middle panel dome, other machines | 0.767 | 0.032 | 237 | 2.6 | 0.011 | 0.01 | - | 0.033 | 0.022 |
| right panel dome | 0.889 | 0.027 | 238 | 4.0 | 0.019 | 0.011 | - | - | - |
| right panel dome, other machines | 0.88 | 0.035 | 239 | 4.7 | 0.02 | 0.015 | - | 0.047 | 0.033 |
| target 71 | 0.065 | 0.018 | 212 | 1.0 | 0.091 | 0.087 | 0.047 | - | - |
| target 72 | 0.064 | 0.06 | 221 | 1.0 | 0.076 | 0.073 | 0.041 | - | - |
| target 73 | 0.058 | 0.095 | 218 | 1.0 | 0.073 | 0.071 | 0.044 | - | - |
| target 74 | 0.066 | 0.141 | 233 | 1.0 | 0.055 | 0.053 | 0.03 | - | - |

## Callouts that were not checked

- `device.center-back-flasher.emitter`: The drawing crowds the three back-panel flashers towards the right corner, at x 0.78, 0.86 and 0.93; six photographs of two groups of machines show them spread along the panel.
- `device.left-back-flasher.emitter`: The drawing crowds the three back-panel flashers towards the right corner, at x 0.78, 0.86 and 0.93; six photographs of two groups of machines show them spread along the panel.
- `device.right-back-flasher.emitter`: The drawing crowds the three back-panel flashers towards the right corner, at x 0.78, 0.86 and 0.93; six photographs of two groups of machines show them spread along the panel.
- `lamp.matrix-81.emitter`: The leader ends on the corner of a bracket below the ring, (0.118, 0.347), 0.07 from the jewel measured on six photographs; the page draws no ring.
- `lamp.matrix-82.emitter`: Drawn only in the ramp inset, whose scale is not uniform and whose controls lie far away.
- `lamp.matrix-83.emitter`: Drawn only in the ramp inset; see lamp 82.
- `lamp.matrix-84.emitter`: Drawn only in the ramp inset; see lamp 82.
- `switch.matrix-42.sensor`: Published at the shared projection on the ball release; the drawing spreads 42-45 along the trough to its left.
- `switch.matrix-43.sensor`: Published at the shared projection on the ball release; the drawing spreads 42-45 along the trough to its left.
- `switch.matrix-44.sensor`: Published at the shared projection on the ball release; the drawing spreads 42-45 along the trough to its left.
- `switch.matrix-45.sensor`: Published at the shared projection on the ball release; the drawing spreads 42-45 along the trough to its left.
- `switch.matrix-51.sensor`: The leader runs into the solid black of the popper assembly, where its end cannot be read. The target's slot in both bare boards and the callouts of its two coils on 2-43 check the place.
- `switch.matrix-58.sensor`: The drawing leaves out the clear exit tube that carries the switch, so its leader ends in the bare rear orbit at (0.619, 0.016), 0.15 from the switch seen on six photographs.

## Explicit projections

- pinmame.input.switch 36: Projected onto the middle of the beam: the opto pair stands at the two sides of the mini playfield's front, on the boards that the 2-41 inset draws at the ends of callout 36's lines and the table models as the Flashers FotocellulaSxBat and FotocellulaDxBat.
- pinmame.input.switch 41: Projected onto the trough eject kicker (Kicker BallRelease): the retained script's cvpmBallStack holds the balls virtually on 41-45 (InitSw 0, 41, 42, 43, 44, 45) and the table has no object for the individual trough opto positions or for Top Trough 46; the manual draws the A-18753 outhole ball trough at the lower right.
- pinmame.input.switch 42: Projected onto the trough eject kicker (Kicker BallRelease): the retained script's cvpmBallStack holds the balls virtually on 41-45 (InitSw 0, 41, 42, 43, 44, 45) and the table has no object for the individual trough opto positions or for Top Trough 46; the manual draws the A-18753 outhole ball trough at the lower right.
- pinmame.input.switch 43: Projected onto the trough eject kicker (Kicker BallRelease): the retained script's cvpmBallStack holds the balls virtually on 41-45 (InitSw 0, 41, 42, 43, 44, 45) and the table has no object for the individual trough opto positions or for Top Trough 46; the manual draws the A-18753 outhole ball trough at the lower right.
- pinmame.input.switch 44: Projected onto the trough eject kicker (Kicker BallRelease): the retained script's cvpmBallStack holds the balls virtually on 41-45 (InitSw 0, 41, 42, 43, 44, 45) and the table has no object for the individual trough opto positions or for Top Trough 46; the manual draws the A-18753 outhole ball trough at the lower right.
- pinmame.input.switch 45: Projected onto the trough eject kicker (Kicker BallRelease): the retained script's cvpmBallStack holds the balls virtually on 41-45 (InitSw 0, 41, 42, 43, 44, 45) and the table has no object for the individual trough opto positions or for Top Trough 46; the manual draws the A-18753 outhole ball trough at the lower right.
- pinmame.input.switch 46: Projected onto the trough eject kicker (Kicker BallRelease): the retained script's cvpmBallStack holds the balls virtually on 41-45 (InitSw 0, 41, 42, 43, 44, 45) and the table has no object for the individual trough opto positions or for Top Trough 46; the manual draws the A-18753 outhole ball trough at the lower right.
- pinmame.output.solenoid 3: Projection: the midpoint of the left diverter's two baked blade meshes Div_Bot_Left and Div_Bot_Right, each taken as the center of its vertex bounding box in the retained extraction's .obj (world x = obj x, world y = obj y); the coil sits under the blades, and the table models no coil object.
- pinmame.output.solenoid 4: Projection: the midpoint of the left diverter's two baked blade meshes Div_Bot_Left and Div_Bot_Right, each taken as the center of its vertex bounding box in the retained extraction's .obj (world x = obj x, world y = obj y); the coil sits under the blades, and the table models no coil object.
- pinmame.output.solenoid 5: Projection: the midpoint of the right diverter's two baked blade meshes Div_Top_Left and Div_Top_Right, each taken as the center of its vertex bounding box in the retained extraction's .obj (world x = obj x, world y = obj y); the coil sits under the blades, and the table models no coil object.
- pinmame.output.solenoid 6: Projection: the midpoint of the right diverter's two baked blade meshes Div_Top_Left and Div_Top_Right, each taken as the center of its vertex bounding box in the retained extraction's .obj (world x = obj x, world y = obj y); the coil sits under the blades, and the table models no coil object.
- pinmame.output.solenoid 15: Projection: the middle of the kicker head's travel between the two limit optos, where the table's head mesh SlingMiniPF lies (its vertex bounding-box center), carried with the mini playfield to its real place. The head moves, so this is no fixed socket; the 2-43 inset draws it about 0.03 further right.
- pinmame.output.solenoid 19: Projection: the middle of the kicker head's travel between the two limit optos, where the table's head mesh SlingMiniPF lies (its vertex bounding-box center), carried with the mini playfield to its real place. The head moves, so this is no fixed socket; the 2-43 inset draws it about 0.03 further right.
- pinmame.output.solenoid 20: Projection: the middle of the kicker head's travel between the two limit optos, where the table's head mesh SlingMiniPF lies (its vertex bounding-box center), carried with the mini playfield to its real place. The head moves, so this is no fixed socket; the 2-43 inset draws it about 0.03 further right.
- pinmame.output.solenoid 24: Projection: the midpoint of the two middle Battlefield drop targets, the table's walls sw86 and sw87, carried with the mini playfield to its real place; the reset coil sits under the bank. The 2-43 inset's callout ends on the same place, but the inserts that scale the inset all lie in front of the bank, so the place is only observed.

## Counts

- Placements: 191
- Validated input addresses: 45
- Validated output bindings: 95
- Observed input addresses: 58, 71, 72, 73, 74, 85, 86, 87, 88
- Observed output bindings: lamp 83, lamp 84, solenoid 24, solenoid 27, solenoid 28
- Inputs with a controlled `cabinet_or_service` record: 19
- Inputs with a controlled `constant` record: 1
- Inputs with a controlled `dip_switch` record: 8
- Inputs with a controlled `internal_nonvisual` record: 3
- Inputs with a controlled `unused` record: 3
- Outputs with a controlled `cabinet_or_service` record: 5
- Outputs with a controlled `virtual` record: 15

## Blockers

- `lamp.matrix-83.emitter`: Only the photographs place the jewel of ring 83. Both groups put it within 0.007 of each other, but with the lenses that the controls allow and the reads as far off as two readers differ, the two places stand up to 0.032 apart in every mixture of the readers' reads, and up to 0.049 with all reads moved in the worst directions; the limit is 0.03. The 2-39 drawing shows the ring only in an inset that has no controls around it. Resolution path: a photograph from above, or a second one with the lens of the first, that shows the ring's jewel and marks of the playfield on all sides of it.
- `lamp.matrix-84.emitter`: The two groups of photographs put the jewel of ring 84 0.02 apart, but each group's place moves with the lens that is assumed for its photographs. With the lenses that the controls allow the two places stand up to 0.031 apart with the readers' own reads, and up to 0.042 with all reads moved by a pixel in the worst directions; the limit is 0.03. The table's rings stand up to 0.06 from the real ones, and the 2-39 drawing shows the ring only in an inset that has no controls around it. Resolution path: two or more photographs of one machine from above, taken with one lens, that show the ring's jewel and marks of the playfield on all sides of it.
- `switch.matrix-58.sensor`: The placement is the table's trigger. Four photographs show a switch on the clear exit tube 0.01 away, but a second reader found it on only two of them, so half of the reads stand alone. With the lenses that the controls allow the place moves by up to 0.027 with the reads there are, and by up to 0.05 with all of them moved in the worst directions; the limit is 0.03. The callout on the 2-41 drawing ends in the bare orbit, 0.15 away. Resolution path: a photograph from above that shows the switch and its lever on the clear exit tube, with marks of the playfield around it.
- `switch.matrix-71.sensor`, `switch.matrix-72.sensor`, `switch.matrix-73.sensor`, `switch.matrix-74.sensor`: The four left side targets come from the table's mini playfield, carried to its real place by the six side inserts, which all lie to the right of them. The three photographs that show them look almost straight down past the cabinet's edge: they put them 0.03 to 0.047 away, and that place moves by up to 0.087 with the lens alone, and by up to 0.091 with the reads off by a pixel too, against a limit of 0.03. The 2-41 inset puts them within 0.03, but its ten controls, the inserts, do not surround them. Resolution path: a bare mini playfield photographed square on that shows the slots of the four targets and the holes of the ten inserts.
- `switch.matrix-85.sensor`, `switch.matrix-86.sensor`, `switch.matrix-87.sensor`, `switch.matrix-88.sensor`, `device.mini-drop-bank.effect`: The four rear drop targets come from the table's mini playfield, carried to its real place by the six side inserts, which all lie in front of them. Three photographs show the targets within 0.025 of that place, but the photographs' own place moves with the lenses that their controls allow: up to 0.058, 0.047, 0.04 and 0.033 for 85, 86, 87 and 88, and up to 0.06, 0.049, 0.041 and 0.035 with the reads off by one pixel too, against a limit of 0.03. The 2-41 inset draws the bank, but its ten controls, the inserts, do not surround it either. The reset coil 24 is placed from targets 86 and 87. Resolution path: a bare mini playfield photographed square on that shows the slots of the four targets and the holes of the ten inserts.
- `device.center-back-flasher.emitter`, `device.right-back-flasher.emitter`: A part on the upright back panel needs two sources that put it at the same place along the panel within 0.02. Photographs of two groups of machines put the middle and the right dome 0.006 and 0.009 apart along the panel. With the lenses that the controls allow no group's place moves by more than 0.02, but the two places then stand up to 0.022 and 0.033 apart in every mixture of two readers' reads, and up to 0.033 and 0.047 with all reads moved in the worst directions, so neither confirms the other within 0.02. The 2-43 drawing crowds the three into the right corner. Resolution path: the back panel photographed square on, on another machine, with the ends of the panel or parts of known place along it, or a drawing of the panel.

## Retained evidence

- Extraction manifest `external:pinmame-vpx-sources/bally/the-shadow-1994/vpw-mod-1.0/extracted-vpxtool.manifest.json`, SHA-256 `0ffe2c6f22c92bae205ece4dcc8d2d904009c1ed80dbc3d9693d0bfccedc1b59`, 1608 files, 203264122 bytes.
- Operations manual SHA-256 `900c94825a940a34abaae5d14284098b44dda1e6c7f79d47a92e60f7bd0c4b9e`.
- Photographs, parts list and pixel reads `external:pinmame-review-artifacts/the-shadow/photographs`, manifest SHA-256 `e3620106e2448dfd401d737ae3b707c89c3f5be1cc1cda8a0096f7424aa1d817`.
- The parts read again `external:pinmame-review-artifacts/the-shadow/second-reads`, manifest SHA-256 `149f9fd5ef29674a9cd8edf03ba1cdcddfc40ca7641b4191c817db99c1fa83f8`.
