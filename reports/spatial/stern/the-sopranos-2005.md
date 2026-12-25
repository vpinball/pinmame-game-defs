# The Sopranos (Stern, 2005) spatial audit

Retained VPX SHA-256 `9bbc98d47888c28843cf17aa7f8ce5d04671da86ee1e76ddb1f2cd330b30162c`; script `56262b8bb13d295504abe54f0f586a5e6d288cb4f4b55963889d13c7ba57de08`; 1441-file extraction manifest `7e2a9c25d8f694b6f6cf24b375f9d95b6450f4a1463ba245a0487a93395dc091`; manual `4765c79a9fac44d14e4330477ffb4ab4d7af259499a3b5d1156adf83d75b0c88`.

Bounds: `left=0 top=0 right=952 bottom=2300`. Table coordinates are x/952 and y/2300 rounded to at most six places; measured ones have three.

152 devices have 204 placements, 170 of them `validated` and 34 `observed`; 63 devices have a controlled `not_applicable` record.

## Drawing callout check

A placement is validated when its own callout on the factory location drawing (each callout paired with at most one placement of its label, nearest first) lands within 0.07 normalized of it under two least-squares fits of that page: one on independently read controls (jet-bumper caps and flipper pivots, or another crisp mechanism feature where balloons hide a pivot), and one, measured leave-one-out, on the page's other callout reads, from which any read beyond the limit is dropped. Placements without such a read keep their table status. Placements measured on a drawing are never checked against it. It validates 107 of the 107 table placements it checks ([seed](../../../tools/seeds/stern/the-sopranos-2005-callouts.json)).

## Drawings, board and photographs

The [register seed](../../../tools/seeds/stern/the-sopranos-2005-register.json) and the [camera seed](../../../tools/seeds/stern/the-sopranos-2005-cameras.json) hold every point and every control. Each check has a limit of 0.025 normalized.

| Page | Controls | Largest residual | Largest leave-one-out error |
| --- | ---: | ---: | ---: |
| `board`: The retained table's playfield picture: the factory's print of the bare board with its drilled holes, in a state before production. | the frame | - | - |
| `wiring`: Service manual, PDF page 128, 'Playfield Terminal Strips, Fuses & Misc.', DR. 4 board seen from below. Drawn from below, front edge at the top. | 117 | 0.0052 | 0.0058 |
| `map-switches`: Service manual, PDF page 31, playfield switch locations; the drawing's own image. | 49 | 0.0056 | 0.0060 |
| `map-coils`: Service manual, PDF page 33, playfield coil and flasher locations; the drawing's own image. | 48 | 0.0051 | 0.0056 |
| `map-lamps`: Service manual, PDF page 37, playfield lamp locations; the drawing's own image. | 32 | 0.0023 | 0.0044 |
| `map-parts`: Service manual, PDF page 81, playfield parts above the board; the drawing's own image. | 30 | 0.0086 | 0.0095 |
| `map-switch-parts`: Service manual, PDF page 83, playfield switch parts; the drawing's own image. | 21 | 0.0078 | 0.0088 |
| `underside`: IPDB photograph 10 of machine 5053: the underside of a production board. | 33 | 0.0167 | 0.0174 |

- `photo-C8`: 15 insert centres, root mean square 4.4 pixels, largest 8.3.
- `photo-D6`: 50 insert centres, root mean square 3.2 pixels, largest 6.1.
- `photo-6`: 50 insert centres, root mean square 3.5 pixels, largest 6.6.

Parts measured on one page and found on the bare board or the photograph of the underside:

- `gi-1` (0.688, 0.82) on `board`: `wiring` 0.0008.
- `gi-2` (0.222, 0.819) on `board`: `wiring` 0.0012.
- `gi-3` (0.89, 0.806) on `board`: `wiring` 0.0008, `underside` 0.0096.
- `gi-6` (0.89, 0.76) on `board`: `wiring` 0.0001, `underside` 0.0067.
- `gi-7` (0.19, 0.719) on `wiring`: `board` 0.0039, `map-lamps` 0.0005.
- `gi-8` (0.718, 0.72) on `wiring`: `board` 0.0038, `map-lamps` 0.0005.
- `gi-9` (0.89, 0.714) on `board`: `wiring` 0.0005, `underside` 0.0044.
- `gi-10` (0.89, 0.668) on `board`: `wiring` 0.0005, `underside` 0.0027.
- `gi-11` (0.06, 0.608) on `board`: `wiring` 0.0009, `underside` 0.0159.
- `gi-12` (0.874, 0.599) on `board`: `wiring` 0.0016, `underside` 0.0011.
- `gi-13` (0.869, 0.553) on `board`: `wiring` 0.0014, `underside` 0.0060.
- `gi-14` (0.05, 0.553) on `board`: `wiring` 0.0010, `underside` 0.0113.
- `gi-15` (0.862, 0.505) on `board`: `wiring` 0.0017, `underside` 0.0046.
- `gi-16` (0.867, 0.468) on `board`: `wiring` 0.0020, `underside` 0.0044.
- `gi-17` (0.885, 0.43) on `board`: `wiring` 0.0020, `underside` 0.0043.
- `gi-18` (0.406, 0.232) on `wiring`: `map-lamps` 0.0006, `underside` 0.0085.
- `gi-19` (0.223, 0.197) on `board`: `wiring` 0.0006.
- `gi-20` (0.075, 0.173) on `board`: `wiring` 0.0012.
- `gi-21` (0.277, 0.154) on `board`: `wiring` 0.0004.
- `gi-22` (0.856, 0.128) on `board`: `wiring` 0.0006, `underside` 0.0107.
- `gi-24` (0.814, 0.119) on `board`: `wiring` 0.0005.
- `gi-25` (0.725, 0.111) on `board`: `wiring` 0.0008.
- `gi-26` (0.637, 0.104) on `board`: `wiring` 0.0002.
- `gi-27` (0.548, 0.1) on `board`: `wiring` 0.0001.
- `gi-28` (0.439, 0.04) on `board`: `wiring` 0.0006.
- `gi-29` (0.693, 0.031) on `board`: `wiring` 0.0006.
- `flasher-right` (0.869, 0.53) on `board`: `wiring` 0.0011, `underside` 0.0088.
- `flasher-left` (0.103, 0.599) on `board`: `wiring` 0.0011.
- `left-sling-switch-front` (0.24, 0.75) on `wiring`: `board` 0.0032, `map-switch-parts` 0.0185.
- `left-sling-switch-rear` (0.207, 0.707) on `wiring`: `board` 0.0031, `map-switch-parts` 0.0214.
- `right-sling-switch-front` (0.669, 0.751) on `wiring`: `board` 0.0026, `map-switch-parts` 0.0141.
- `right-sling-switch-rear` (0.702, 0.708) on `wiring`: `board` 0.0030, `map-switch-parts` 0.0142.
- `left-dancer` (0.083, 0.075) on `board`: `map-lamps` 0.0071, `wiring` 0.0014.
- `right-dancer` (0.239, 0.075) on `board`: `map-lamps` 0.0066, `wiring` 0.0021.
- `rip-flasher-left` (0.609, 0.026) on `board`: `wiring` 0.0007, `map-lamps` 0.0005.

Parts that rest on one drawing alone. The wiring drawing draws the part itself, its controls enclose it, and nothing else shows the part; the other pages of the manual repeat the drawing:

- `trough-1` (0.707, 0.906) on `wiring`: `map-switches` 0.0093. It draws the body of the roller switch in the trough. The table models the trough without its switches, and the photograph of the underside shows a strut and a metal guard over them.
- `trough-2` (0.747, 0.896) on `wiring`: `map-switches` 0.0122, `map-switch-parts` 0.0173. It draws the body of the roller switch in the trough, the same as switch 11's beside it; the red cable line and the label cover its middle on the page, and the outline is complete in the PDF. The table models the trough without its switches, and the photograph of the underside shows a strut and a metal guard over them.
- `safe-limit-switch` (0.406, 0.362) on `wiring`: `map-switch-parts` 0.0018. It draws the body of the limit switch and its actuator beside the safe's coil. The table models no such switch; the photograph of the underside shows the coil's bracket there and not the switch.
- `left-flipper-eos` (0.19, 0.875) on `wiring`: `map-switch-parts` 0.0066. It draws the stack of contact blades on the flipper assembly; the red cable line covers one end on the page, and the outline is complete in the PDF. The table models no end-of-stroke contact, and wires hide it on the photograph of the underside.
- `centre-post` (0.454, 0.887) on `wiring`: `map-coils` 0.0011. It draws the coil assembly of the center post under the board. The retained table and its bare board are of a machine without the UK posts, and a cable connector hides the place on the photograph of the underside.
- `right-post` (0.835, 0.658) on `wiring`: `map-lamps` 0.0001, `map-coils` 0.0048. It draws the coil of the right outlane deflector and its bracket under the board. The retained table and its bare board are of a machine without the UK posts, and the photograph of the underside shows plain wood there.
- `left-post` (0.077, 0.657) on `wiring`: `map-lamps` 0.0014. It draws the coil of the left outlane deflector and its bracket under the board. The retained table and its bare board are of a machine without the UK posts, and the photograph of the underside shows plain wood there.

Parts that only drawings of the manual show and that these cannot settle, therefore only `observed`:

- `gi-23` (0.082, 0.118) on `wiring`: `map-lamps` 0.0014.
- `trough-3` (0.787, 0.886) on `wiring`: `map-switches` 0.0236.
- `trough-optos` (0.816, 0.877) on `wiring`: `map-switch-parts` 0.0058.
- `right-flipper-eos` (0.738, 0.827) on `wiring`: `map-switch-parts` 0.0144.
- `right-control-gate` (0.871, 0.084) on `map-lamps`: `wiring` 0.0118, `map-parts` 0.0029.
- `fish-eyes` (0.072, 0.403) on `map-parts`: `map-switches` 0.0019, `map-coils` 0.0125.
- `ramp-exit-gate` (0.873, 0.306) on `map-switch-parts`: `map-switches` 0.0025.

Table objects a drawing confirms; the table's coordinate stays:

- `gi-4`, newlighttest3 (0.219013, 0.761957): `wiring` 0.0093.
- `gi-5`, newlighttest79 (0.691702, 0.761957): `wiring` 0.0072.
- `right-orbit-gate`, sw33 (0.893251, 0.100707): `map-lamps` 0.0198.
- `auto-launch`, swPlunger (0.940651, 0.88913): `wiring` 0.0118.
- `drop-target`, sw26 (0.585609, 0.400543): `map-lamps` 0.0025.
- `safe`, Wall:sw21 + Wall:sw24 (0.460871, 0.332391): `map-lamps` 0.0092.
- `left-slingshot`, LeftSlingShot (0.228163, 0.733567): `wiring` 0.0118.
- `right-slingshot`, RightSlingShot (0.682702, 0.736814): `wiring` 0.0111.
- `left-flipper`, LeftFlipper (0.287228, 0.841206): `wiring` 0.0018.
- `right-flipper`, RightFlipper (0.613308, 0.841161): `wiring` 0.0065.
- `fish-jaw`, fishmouth (0.069328, 0.42087): `map-parts` 0.0067.
- `episodes-sign`, l75 (0.470089, 0.101028): `map-parts` 0.0180.

Parts beyond the controls of the drawings that show them, therefore only `observed`:

- `rip-flasher-right` (0.758, 0.025) on `board`: `wiring` 0.0006; 0.0023 beyond the controls of `wiring`.
- `gi-30` (0.888, 0.028) on `board`: `wiring` 0.0021; 0.0139 beyond the controls of `wiring`.
- `stage-dome` (0.071, 0.124) on `map-parts`: `map-coils` 0.0037; 0.0072 beyond the controls of `map-parts`, 0.2752 beyond the controls of `map-coils`.

Raised reflectors, measured on the assembly view and compared with the photographs:

- `reflector-left` (0.271, 0.234): 0.0095 on 3 photographs.
- `reflector-right` (0.34, 0.229): 0.0131 on 3 photographs.
- `reflector-ramp` (0.798, 0.493): 0.0164 on 2 photographs.

Parts of the back panel, as a share of its width on two views of the manual, therefore only `observed`:

- `panel-gi-1` (0.098, 0.015): 0.0075; the panel lies 0.0211 beyond the controls, and 2 held out over 0.1130 are met within 0.0022.
- `panel-gi-2` (0.187, 0.014): 0.0067; the panel lies 0.0194 beyond the controls, and 2 held out over 0.1130 are met within 0.0022.
- `panel-gi-3` (0.275, 0.014): 0.0074; the panel lies 0.0176 beyond the controls, and 2 held out over 0.1130 are met within 0.0022.
- `panel-gi-4` (0.363, 0.014): 0.0077; the panel lies 0.0159 beyond the controls, and 2 held out over 0.1130 are met within 0.0022.
- `panel-gi-5` (0.452, 0.014): 0.0073; the panel lies 0.0144 beyond the controls, and 3 held out over 0.1130 are met within 0.0022.
- `panel-gi-6` (0.541, 0.014): 0.0065; the panel lies 0.0129 beyond the controls, and 3 held out over 0.1130 are met within 0.0022.
- `panel-gi-7` (0.63, 0.014): 0.0072; the panel lies 0.0117 beyond the controls, and 5 held out over 0.1130 are met within 0.0023.
- `panel-gi-8` (0.719, 0.014): 0.0065; the panel lies 0.0113 beyond the controls, and 5 held out over 0.1130 are met within 0.0023.
- `panel-gi-9` (0.806, 0.013): 0.0093; the panel lies 0.0167 beyond the controls, and 2 held out over 0.1072 are met within 0.0017.
- `panel-gi-10` (0.896, 0.013): 0.0078; the panel lies 0.0276 beyond the controls, and 2 held out over 0.1072 are met within 0.0017.
- `stage-gi-1` (0.13, 0.015): 0.0008; the panel lies 0.0205 beyond the controls, and 2 held out over 0.1130 are met within 0.0022.
- `stage-gi-2` (0.25, 0.014): 0.0040; the panel lies 0.0181 beyond the controls, and 2 held out over 0.1130 are met within 0.0022.
- `stage-flasher-1` (0.157, 0.015): 0.0009; the panel lies 0.0199 beyond the controls, and 2 held out over 0.1130 are met within 0.0022.
- `stage-flasher-2` (0.235, 0.014): 0.0020; the panel lies 0.0184 beyond the controls, and 2 held out over 0.1130 are met within 0.0022.
- `rip-window-1` (0.629, 0.014): 0.0010; the panel lies 0.0117 beyond the controls, and 5 held out over 0.1130 are met within 0.0023.
- `rip-window-2` (0.716, 0.014): 0.0005; the panel lies 0.0113 beyond the controls, and 5 held out over 0.1130 are met within 0.0023.
- `rip-window-3` (0.802, 0.013): 0.0000; the panel lies 0.0163 beyond the controls, and 2 held out over 0.1072 are met within 0.0017.
- `rip-window-4` (0.889, 0.013): 0.0016; the panel lies 0.0267 beyond the controls, and 2 held out over 0.1072 are met within 0.0017.

## Projections

- **switches 14 and 15, trough up-kicker (1):** The middle between the two opto boards. The boards carry both beams, one above the other, and the up-kicker lifts the ball that rests between them.
- **auto launch (2):** The shooter-lane switch, where the ball the autoplunger strikes rests.
- **control gate (6), drop target (7, 14), safe (8, 30), slingshots (12, 13), fish jaw (17), dancers (18), flippers (46, 48):** The part the coil moves, not the coil body below the board.

## Disclosures

- The picture of the bare board is the table author's copy of a print from before production: production turned the G.I. sockets' brackets the other way round and moved the dancers' relay. The drilled holes are those of the wiring drawing, which fits them within 0.006.
- The wiring drawing shows the board from below with its front edge at the top. Its fit takes the mirroring up.
- The outline of the assembly view (PDF 81) is 0.009 off at the front left corner, its largest residual.
- Switch 13 is compared with its number on the trough in the switch location drawing, which lies 0.024 away.
- The Episodes sign keeps the table's place. The assembly view puts it 0.018 away. A photograph shows the order of its lamps.
- The manual prints one drawing on its location maps (PDF 31, 33, 37), parts views (PDF 81, 83) and wiring pages (PDF 126, 128). The outlines of the slingshot, trough, drop-target and safe assemblies on PDF 31, 33 and 83 and of the left flipper assembly on PDF 33 differ from those on PDF 128 by a median of 0.0004 to 0.0028 after the best shift; an outline differs from its own mirror image by 0.003 to 0.031. PDF 37, 81 and 126 were not measured and count as the same drawing.
- The six openings of the slingshots on the bare board check the four sling contacts and the two G.I. sockets beside the coils. The contacts stand in rectangular openings, 0.003 from their middles.
- The right truck flasher and the G.I. socket behind it take their places from the bare board's drilled holes. The wiring drawing names those holes, but both lie beyond its other controls, so they stay observed.
- Two photographs from above (IPDB C8 and D6) put the RIP windows 0.003 to 0.016 from their places along the panel. The panel lies beyond the controls of both photographs, so this is no check.
- The table's fish-eye flash sprites stand 0.020 from the drawn eyes, no nearer to them than to the jaw. They only render the light, so they check nothing.
- The picture of the bare board runs about 0.012 past the rear edge the drawings show, so its rear corners are no controls. The screw holes of the ball guides, two posts and a corner of the board are the controls farthest out.
- The switch parts page (PDF 83) prints the letters of switches 22 and 23 the other way round than the location drawing and the table.
- The two coin-door G.I. bulbs are counted, not placed.

## Unresolved geometry

- `switch.13-4-ball-trough-3.sensor`: measured on the wiring drawing (PDF 128); the switch location drawing (PDF 31) puts it 0.024 away; it stays observed, because the manual's pages repeat one drawing and the red cable line and the label cover the switch on the wiring drawing.
- `switch.14-4-ball-trough-vuk-opto.sensor`: measured on the wiring drawing (PDF 128); the switch parts view (PDF 83) puts it 0.006 away; it stays observed, because the manual's pages repeat one drawing and the drawings show the two boards and not the beam between them, whose middle this is.
- `switch.15-4-ball-stacking-opto.sensor`: measured on the wiring drawing (PDF 128); the switch parts view (PDF 83) puts it 0.006 away; it stays observed, because the manual's pages repeat one drawing and the drawings show the two boards and not the beam between them, whose middle this is.
- `switch.29-right-ramp-exit.sensor`: measured on the switch parts view (PDF 83); the switch location drawing (PDF 31) puts it 0.003 away; it stays observed, because the manual's pages repeat one drawing and the retained table's gate sw29 stands 0.04 away and contradicts the drawing.
- `switch.81-right-flipper-end-of-stroke.sensor`: measured on the wiring drawing (PDF 128); the switch parts view (PDF 83) puts it 0.014 away; it stays observed, because the manual's pages repeat one drawing and the red cable line covers the contact on the wiring drawing.
- `device.q1-trough-up-kicker.effect`: measured on the wiring drawing (PDF 128); the switch parts view (PDF 83) puts it 0.006 away; it stays observed, because the manual's pages repeat one drawing and the drawings show the two boards and not the beam between them, whose middle this is.
- `device.q6-right-control-gate.effect`: measured on the lamp location drawing (PDF 37); the wiring drawing (PDF 128) puts it 0.012 away; the assembly view (PDF 81) puts it 0.003 away; it stays observed, because the manual's pages repeat one drawing and the retained table's gate sol6 stands 0.06 away and contradicts the drawing.
- `device.q25-fish-flasher.emitter`: measured on the assembly view (PDF 81); the switch location drawing (PDF 31) puts it 0.002 away; the coil location drawing (PDF 33) puts it 0.013 away; it stays observed, because the manual's pages repeat one drawing and the drawings show the fish's head and not the lamp in it.
- `device.q26-back-flashers-x3.emitter`: measured on the assembly view (PDF 81); the coil location drawing (PDF 33) puts it 0.004 away; it stays observed, because it lies 0.007 beyond the controls of the assembly view (PDF 81) and 0.275 beyond the controls of the coil location drawing (PDF 33).
- `device.q26-back-flashers-x3.emitter.2`: placed along the back panel on the lamp location drawing (PDF 37); the G.I. wiring diagram (PDF 126) puts it 0.001 of the panel's width away; it stays observed, because the panel lies 0.020 beyond the controls and the manual's pages repeat one drawing.
- `device.q26-back-flashers-x3.emitter.3`: placed along the back panel on the lamp location drawing (PDF 37); the G.I. wiring diagram (PDF 126) puts it 0.002 of the panel's width away; it stays observed, because the panel lies 0.018 beyond the controls and the manual's pages repeat one drawing.
- `device.q32-truck-flashers-x2.emitter.1`: measured on the print of the bare playfield; the wiring drawing (PDF 128) puts it 0.001 away; it stays observed, because it lies 0.002 beyond the controls of the wiring drawing (PDF 128).
- `lamp.65-rip-1-top-left.emitter`: placed along the back panel on the lamp location drawing (PDF 37); the G.I. wiring diagram (PDF 126) puts it 0.001 of the panel's width away; it stays observed, because the panel lies 0.012 beyond the controls and the manual's pages repeat one drawing.
- `lamp.66-rip-2.emitter`: placed along the back panel on the lamp location drawing (PDF 37); the G.I. wiring diagram (PDF 126) puts it 0.001 of the panel's width away; it stays observed, because the panel lies 0.011 beyond the controls and the manual's pages repeat one drawing.
- `lamp.67-rip-3.emitter`: placed along the back panel on the lamp location drawing (PDF 37); the G.I. wiring diagram (PDF 126) puts it 0.000 of the panel's width away; it stays observed, because the panel lies 0.016 beyond the controls and the manual's pages repeat one drawing.
- `lamp.68-rip-4.emitter`: placed along the back panel on the lamp location drawing (PDF 37); the G.I. wiring diagram (PDF 126) puts it 0.002 of the panel's width away; it stays observed, because the panel lies 0.027 beyond the controls and the manual's pages repeat one drawing.
- `lamp.69-rip-5-bottom-left.emitter`: placed along the back panel on the lamp location drawing (PDF 37); the G.I. wiring diagram (PDF 126) puts it 0.001 of the panel's width away; it stays observed, because the panel lies 0.012 beyond the controls and the manual's pages repeat one drawing.
- `lamp.70-rip-6.emitter`: placed along the back panel on the lamp location drawing (PDF 37); the G.I. wiring diagram (PDF 126) puts it 0.001 of the panel's width away; it stays observed, because the panel lies 0.011 beyond the controls and the manual's pages repeat one drawing.
- `lamp.71-rip-7.emitter`: placed along the back panel on the lamp location drawing (PDF 37); the G.I. wiring diagram (PDF 126) puts it 0.000 of the panel's width away; it stays observed, because the panel lies 0.016 beyond the controls and the manual's pages repeat one drawing.
- `lamp.72-rip-8.emitter`: placed along the back panel on the lamp location drawing (PDF 37); the G.I. wiring diagram (PDF 126) puts it 0.002 of the panel's width away; it stays observed, because the panel lies 0.027 beyond the controls and the manual's pages repeat one drawing.
- `gi.relay.emitter.15`: measured on the wiring drawing (PDF 128); the lamp location drawing (PDF 37) puts it 0.001 away; it stays observed, because the manual's pages repeat one drawing and the bare board has no hole there, the nearest is 0.03 away.
- `gi.relay.emitter.21`: measured on the print of the bare playfield; the wiring drawing (PDF 128) puts it 0.002 away; it stays observed, because it lies 0.014 beyond the controls of the wiring drawing (PDF 128).
- `gi.relay.emitter.34`: placed along the back panel on the lamp location drawing (PDF 37); the G.I. wiring diagram (PDF 126) puts it 0.007 of the panel's width away; it stays observed, because the panel lies 0.021 beyond the controls and the manual's pages repeat one drawing.
- `gi.relay.emitter.35`: placed along the back panel on the lamp location drawing (PDF 37); the G.I. wiring diagram (PDF 126) puts it 0.007 of the panel's width away; it stays observed, because the panel lies 0.019 beyond the controls and the manual's pages repeat one drawing.
- `gi.relay.emitter.36`: placed along the back panel on the lamp location drawing (PDF 37); the G.I. wiring diagram (PDF 126) puts it 0.007 of the panel's width away; it stays observed, because the panel lies 0.018 beyond the controls and the manual's pages repeat one drawing.
- `gi.relay.emitter.37`: placed along the back panel on the lamp location drawing (PDF 37); the G.I. wiring diagram (PDF 126) puts it 0.008 of the panel's width away; it stays observed, because the panel lies 0.016 beyond the controls and the manual's pages repeat one drawing.
- `gi.relay.emitter.38`: placed along the back panel on the lamp location drawing (PDF 37); the G.I. wiring diagram (PDF 126) puts it 0.007 of the panel's width away; it stays observed, because the panel lies 0.014 beyond the controls and the manual's pages repeat one drawing.
- `gi.relay.emitter.39`: placed along the back panel on the lamp location drawing (PDF 37); the G.I. wiring diagram (PDF 126) puts it 0.006 of the panel's width away; it stays observed, because the panel lies 0.013 beyond the controls and the manual's pages repeat one drawing.
- `gi.relay.emitter.40`: placed along the back panel on the lamp location drawing (PDF 37); the G.I. wiring diagram (PDF 126) puts it 0.007 of the panel's width away; it stays observed, because the panel lies 0.012 beyond the controls and the manual's pages repeat one drawing.
- `gi.relay.emitter.41`: placed along the back panel on the lamp location drawing (PDF 37); the G.I. wiring diagram (PDF 126) puts it 0.006 of the panel's width away; it stays observed, because the panel lies 0.011 beyond the controls and the manual's pages repeat one drawing.
- `gi.relay.emitter.42`: placed along the back panel on the lamp location drawing (PDF 37); the G.I. wiring diagram (PDF 126) puts it 0.009 of the panel's width away; it stays observed, because the panel lies 0.017 beyond the controls and the manual's pages repeat one drawing.
- `gi.relay.emitter.43`: placed along the back panel on the lamp location drawing (PDF 37); the G.I. wiring diagram (PDF 126) puts it 0.008 of the panel's width away; it stays observed, because the panel lies 0.028 beyond the controls and the manual's pages repeat one drawing.
- `gi.relay.emitter.44`: placed along the back panel on the lamp location drawing (PDF 37); the G.I. wiring diagram (PDF 126) puts it 0.001 of the panel's width away; it stays observed, because the panel lies 0.021 beyond the controls and the manual's pages repeat one drawing.
- `gi.relay.emitter.45`: placed along the back panel on the lamp location drawing (PDF 37); the G.I. wiring diagram (PDF 126) puts it 0.004 of the panel's width away; it stays observed, because the panel lies 0.018 beyond the controls and the manual's pages repeat one drawing.

## Promotion decision

partial: 34 placements are only observed, and 7 rest on the wiring drawing alone. The location maps, the parts views and the wiring pages of the manual repeat one drawing, so their agreement checks nothing. The observed parts lie beyond the controls of the drawings, are not drawn themselves or are covered on the page, or stand elsewhere on the table or the bare board; the bare board only shows the holes of two, at the rear edge beyond the drawing's controls. Resolution path: a sharp photograph of the underside of a production board with the trough, the right flipper assembly and the right control gate in view; and photographs from above, from two sides, of the back panel, the dome, the fish and the ramp's exit, fitted with tools/photo_cameras.py.
