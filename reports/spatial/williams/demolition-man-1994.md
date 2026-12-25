# Demolition Man (Williams, 1994) spatial blockers

Retained VPX SHA-256 `099c70add2201ea3e49c34c9f910e365bd88218d8bf755846ceee93bce82fbd3`; script `0af7e1f50985d5a36d7b3f74ac1254a9d54594189c92934072a8951e7bf75e12`; 1027-file extraction manifest `a72529f25cbcc1be65bfc8d2113a502e6e7b4c5c532d5c786a025ca835028676`; manual `faa0c6f426dcac85fbc9f167e7d3a8b78ac3269b8b65530fb3111e1811f88981`.

Bounds: `left=0 top=0 right=1093 bottom=2162`. Every canonical coordinate is x/1093 and y/2162 rounded to at most six places.

## Placement status

- `validated`: 120 devices
- `observed`: 28 devices
- `candidate`: 0 devices
- controlled `not_applicable` records: 60
- used devices with no placement record: 7

  - `device.claw-flasher`
  - `device.elevator-1-flasher`
  - `device.elevator-2-flasher`
  - `gi.string-1`
  - `lamp.matrix-71`
  - `lamp.matrix-72`
  - `lamp.matrix-73`

## Projection classes

- **switch:** The centre of the VPX object the retained script binds to each matrix switch (trigger, kicker, standup or slingshot wall drag-point centroid, bumper). Sensors the table does not model are projected onto their mechanism's object: the trough optos onto BallRelease, the claw position optos onto the Claw arm's pivot, the elevator index onto ElevatorKicker. The upper rebound (54) and eyeball standup (77) switches are placed where photographs of two undersides show them.
- **lamp:** The centre of the insert Light each lamp's NFadeLm call drives (not its 'b' halo double). Lamps 11, 82 and 83 place both bulbs; lamp 83's inner pair comes from l83/l83a, which the table's fader wrongly drives from lamp 82. Lamp 13 is placed at its lettered insert on the bare board.
- **solenoid:** The kicker, slingshot wall, bumper or flipper the script fires; for flashers the script-driven Light at the flasher. The diverter's power winding and the claw motor lines and magnet are projected onto the mechanism they move. The flipper windings are placed at the flipper shafts' holes, and the bottom popper (2) and the flashers 52 and 54 at their holes, as photographs of two undersides show them.
- **gi:** The Light members of the collection UpdateGI drives for strings 1-4, with render doubles closer than 0.006 normalized collapsed; observed only, without a quantity. Two table lights without a G.I. socket are retired and two photographed sockets that the table lacks are added.

## Drawing callout check

A placement is validated when its own callout on the factory location drawing (each callout paired with at most one placement of its label, nearest first) lands within 0.07 normalized of it under two least-squares fits of that page: one on independently read controls (jet-bumper caps and flipper pivots, or another crisp mechanism feature where balloons hide a pivot), and one, measured leave-one-out, on the page's other callout reads, from which any read beyond the limit is dropped. Placements without such a read keep their table status. Placements measured on a drawing are never checked against it. It validates 111 of the 121 table placements it checks ([seed](../../../tools/seeds/williams/demolition-man-1994-callouts.json)); the rest keep their observed status:

- `device.ball-release.effect`: callout 1 on pdf-103, 0.142 normalized away.
- `device.diverter-hold.effect`: callout 15 on pdf-103, no callout of this label on the drawing.
- `device.right-ramp-upper-flasher.emitter`: callout 44 on pdf-103, 0.113 normalized away.
- `lamp.matrix-61.emitter`: callout 61 on pdf-99, 0.087 normalized away.
- `lamp.matrix-62.emitter`: callout 62 on pdf-99, 0.075 normalized away.
- `switch.matrix-46.sensor`: callout 46 on pdf-101, 0.103 normalized away.
- `switch.matrix-53.sensor`: callout 53 on pdf-101, 0.200 normalized away.
- `switch.matrix-62.sensor`: callout 62 on pdf-101, no callout of this label on the drawing.
- `switch.matrix-72.sensor`: callout 72 on pdf-101, 0.076 normalized away.
- `switch.matrix-76.sensor`: callout 76 on pdf-101, no callout of this label on the drawing.

## Photographed undersides

Photographs of two wired playfields are fitted to a scan of the bare board ([seed](../../../tools/seeds/williams/demolition-man-1994-photo-register.json)). Every position used below is enclosed by the controls of each photograph that shows it.

| Page | Controls | Largest leave-one-out error |
| --- | ---: | ---: |
| underside-209592 | 29 | 0.0145 |
| underside-225848 | 24 | 0.0163 |

| Position | x | y | Offset on each page or object that confirms it |
| --- | ---: | ---: | --- |
| MUSEUM MULTI-BALL insert | 0.456 | 0.791 | underside-209592 0.0012, underside-225848 0.0031, table lamp 13 light 0.0003 |
| bottom popper hole | 0.645 | 0.403 | underside-209592 0.0047, underside-225848 0.0138, table bottom popper kicker 0.0040 |
| center ramp flasher hole | 0.567 | 0.116 | underside-209592 0.0075, underside-225848 0.0113 |
| eyeball standup switch | 0.054 | 0.361 | underside-209592 0.0021, table eyeball standup wall 0.0020 |
| hole at x.056 y.584 | 0.056 | 0.584 | underside-209592 0.0038, underside-225848 0.0034 |
| hole at x.360 y.240 | 0.360 | 0.240 | underside-209592 0.0032, underside-225848 0.0039 |
| hole at x.739 y.724 | 0.739 | 0.724 | underside-209592 0.0017, underside-225848 0.0024 |
| left flipper shaft hole | 0.306 | 0.845 | underside-209592 0.0115, underside-225848 0.0060 |
| lower rebound flasher hole | 0.875 | 0.583 | underside-209592 0.0121, underside-225848 0.0037 |
| right flipper shaft hole | 0.609 | 0.845 | underside-209592 0.0073, underside-225848 0.0083 |
| upper left flipper shaft hole | 0.239 | 0.401 | underside-209592 0.0033, underside-225848 0.0038 |
| upper rebound switch hole | 0.434 | 0.247 | underside-209592 0.0049, underside-225848 0.0094 |

Published general-illumination emitters that are retired:

- `gi.string-3.emitter.3`: its hole at x .111, y .413 is empty on both photographed undersides.
- `gi.string-5.emitter.6`: its hole at x .060, y .611 holds the eject flasher's socket on both.

## Unresolved physical geometry

- G.I. string 1 (Back Panel) has no placement: the table models none of its bulbs and no factory drawing locates G.I. bulbs. A photograph of the wired rear of the back panel, with its fronts identified on a second machine, would settle it.
- The G.I. placements of strings 2-5 rest on the table's own grouping. Two photographed undersides show the sockets, but their jumper wires are too yellowed to read a string's colour (white with orange, yellow, green or violet) at any socket. Photographs of two machines with clean wires, or of one string lit alone, would settle them.
- The table lights the holes at x .051, y .503 and x .154, y .479 with both string 3 and string 5. The board has one socket in each, so one of the two strings does not reach it.
- Both undersides also show sockets that the table does not light and whose string is unknown: one at x .360, y .240 and some in the dividers of the rollover lanes.
- Lamps 71-73 (a stacked three-lamp bar on the lamp drawing) and the back-panel flashers 17, 55 and 56 have no placement: the table renders them only as Flasher sprites. They stand above the board, where no fitted photograph measures them.
- Switches 46, 53, 62, 72 and 76, coils 1 and 15, lamps 61 and 62 and flasher 58 keep the table's positions, which the factory drawings do not confirm within the limit and the undersides do not show inside their controls. Photographs that show these parts inside enough controls, on two machines, would settle them.
- The lamp drawing hides its jet bumpers under ramp linework, so its control fit rests on the three flipper pivots and the Cryoclaw pivot hub; its leave-one-out control error is large, and the leave-one-out callout fit carries the check.
- Hidden mechanism contacts (trough optos, claw position optos, elevator index, end-of-stroke switches) have whole-mechanism projections or none.

## Promotion decision

partial: every used device has a placement or a controlled not-applicable record except the back-panel G.I. string, three lamps and three back-panel flashers, but the G.I. strings and the devices listed above are not validated.
