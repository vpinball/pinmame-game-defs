# The Sopranos (Stern, 2005) spatial audit

Retained VPX SHA-256 `9bbc98d47888c28843cf17aa7f8ce5d04671da86ee1e76ddb1f2cd330b30162c`; script `56262b8bb13d295504abe54f0f586a5e6d288cb4f4b55963889d13c7ba57de08`; 1441-file extraction manifest `7e2a9c25d8f694b6f6cf24b375f9d95b6450f4a1463ba245a0487a93395dc091`; manual `4765c79a9fac44d14e4330477ffb4ab4d7af259499a3b5d1156adf83d75b0c88`.

Bounds: `left=0 top=0 right=952 bottom=2300`. Table coordinates are x/952 and y/2300 rounded to at most six places; measured ones have three.

152 devices have 204 placements, all `validated`; 63 devices have a controlled `not_applicable` record.

## Drawing callout check

A placement is validated when its own callout on the factory location drawing (each callout paired with at most one placement of its label, nearest first) lands within 0.07 normalized of it under two least-squares fits of that page: one on independently read controls (jet-bumper caps and flipper pivots, or another crisp mechanism feature where balloons hide a pivot), and one, measured leave-one-out, on the page's other callout reads, from which any read beyond the limit is dropped. Placements without such a read keep their table status. Placements measured on a drawing are never checked against it. It validates 107 of the 107 table placements it checks ([seed](../../../tools/seeds/stern/the-sopranos-2005-callouts.json)).

## Drawings, board and photographs

The [register seed](../../../tools/seeds/stern/the-sopranos-2005-register.json) and the [camera seed](../../../tools/seeds/stern/the-sopranos-2005-cameras.json) hold every point and every control. Each check has a limit of 0.025 normalized.

| Page | Controls | Largest residual | Largest leave-one-out error |
| --- | ---: | ---: | ---: |
| `board`: The retained table's playfield picture: the factory's print of the bare board with its drilled holes, in a state before production. | the frame | - | - |
| `wiring`: Service manual, PDF page 128, 'Playfield Terminal Strips, Fuses & Misc.', DR. 4 board seen from below. Drawn from below, front edge at the top. | 117 | 0.0052 | 0.0058 |
| `map-switches`: Service manual, PDF page 31, playfield switch locations; the drawing's own image. | 45 | 0.0051 | 0.0061 |
| `map-coils`: Service manual, PDF page 33, playfield coil and flasher locations; the drawing's own image. | 48 | 0.0051 | 0.0056 |
| `map-lamps`: Service manual, PDF page 37, playfield lamp locations; the drawing's own image. | 31 | 0.0022 | 0.0023 |
| `map-parts`: Service manual, PDF page 81, playfield parts above the board; the drawing's own image. | 30 | 0.0086 | 0.0095 |
| `map-switch-parts`: Service manual, PDF page 83, playfield switch parts; the drawing's own image. | 18 | 0.0077 | 0.0097 |
| `underside`: IPDB photograph 10 of machine 5053: the underside of a production board. | 33 | 0.0167 | 0.0174 |

- `photo-C8`: 15 insert centres, root mean square 4.4 pixels, largest 8.3.
- `photo-D6`: 50 insert centres, root mean square 3.2 pixels, largest 6.1.
- `photo-6`: 50 insert centres, root mean square 3.5 pixels, largest 6.6.

Parts measured on one page and found on another page of different art:

- `gi-1` (0.688, 0.82) on `board`: `wiring` 0.0008.
- `gi-2` (0.222, 0.819) on `board`: `wiring` 0.0012.
- `gi-3` (0.89, 0.806) on `board`: `wiring` 0.0008, `underside` 0.0096.
- `gi-6` (0.89, 0.76) on `board`: `wiring` 0.0001, `underside` 0.0067.
- `gi-7` (0.19, 0.719) on `wiring`: `map-lamps` 0.0006.
- `gi-8` (0.718, 0.72) on `wiring`: `map-lamps` 0.0005.
- `gi-9` (0.89, 0.714) on `board`: `wiring` 0.0005, `underside` 0.0044.
- `gi-10` (0.89, 0.668) on `board`: `wiring` 0.0005, `underside` 0.0027.
- `gi-11` (0.06, 0.608) on `board`: `wiring` 0.0009, `underside` 0.0159.
- `gi-12` (0.874, 0.599) on `board`: `wiring` 0.0016, `underside` 0.0011.
- `gi-13` (0.869, 0.553) on `board`: `wiring` 0.0014, `underside` 0.0060.
- `gi-14` (0.05, 0.553) on `board`: `wiring` 0.0010, `underside` 0.0113.
- `gi-15` (0.862, 0.505) on `board`: `wiring` 0.0017, `underside` 0.0046.
- `gi-16` (0.867, 0.468) on `board`: `wiring` 0.0020, `underside` 0.0044.
- `gi-17` (0.885, 0.43) on `board`: `wiring` 0.0020, `underside` 0.0043.
- `gi-18` (0.406, 0.232) on `wiring`: `map-lamps` 0.0005, `underside` 0.0085.
- `gi-19` (0.223, 0.197) on `board`: `wiring` 0.0006.
- `gi-20` (0.075, 0.173) on `board`: `wiring` 0.0012.
- `gi-21` (0.277, 0.154) on `board`: `wiring` 0.0004.
- `gi-22` (0.856, 0.128) on `board`: `wiring` 0.0006, `underside` 0.0107.
- `gi-23` (0.082, 0.118) on `wiring`: `map-lamps` 0.0015.
- `gi-24` (0.814, 0.119) on `board`: `wiring` 0.0005.
- `gi-25` (0.725, 0.111) on `board`: `wiring` 0.0008.
- `gi-26` (0.637, 0.104) on `board`: `wiring` 0.0002.
- `gi-27` (0.548, 0.1) on `board`: `wiring` 0.0001.
- `gi-28` (0.439, 0.04) on `board`: `wiring` 0.0006.
- `gi-29` (0.693, 0.031) on `board`: `wiring` 0.0006.
- `flasher-right` (0.869, 0.53) on `board`: `wiring` 0.0011, `underside` 0.0088.
- `flasher-left` (0.103, 0.599) on `board`: `wiring` 0.0011.
- `trough-1` (0.707, 0.906) on `wiring`: `map-switches` 0.0095.
- `trough-2` (0.747, 0.896) on `wiring`: `map-switches` 0.0123, `map-switch-parts` 0.0173.
- `trough-3` (0.787, 0.886) on `wiring`: `map-switches` 0.0234.
- `trough-optos` (0.816, 0.877) on `wiring`: `map-switch-parts` 0.0059.
- `safe-limit-switch` (0.406, 0.362) on `wiring`: `map-switch-parts` 0.0022.
- `left-sling-switch-front` (0.24, 0.75) on `wiring`: `map-switch-parts` 0.0184.
- `left-sling-switch-rear` (0.207, 0.707) on `wiring`: `map-switch-parts` 0.0213.
- `right-sling-switch-front` (0.669, 0.751) on `wiring`: `map-switch-parts` 0.0144.
- `right-sling-switch-rear` (0.702, 0.708) on `wiring`: `map-switch-parts` 0.0145.
- `left-flipper-eos` (0.19, 0.875) on `wiring`: `map-switch-parts` 0.0068.
- `right-flipper-eos` (0.738, 0.827) on `wiring`: `map-switch-parts` 0.0144.
- `centre-post` (0.454, 0.887) on `wiring`: `map-coils` 0.0011.
- `right-post` (0.835, 0.658) on `wiring`: `map-lamps` 0.0002, `map-coils` 0.0048.
- `right-control-gate` (0.872, 0.084) on `map-lamps`: `wiring` 0.0116, `map-parts` 0.0030.
- `left-dancer` (0.083, 0.075) on `board`: `map-lamps` 0.0073, `wiring` 0.0014.
- `right-dancer` (0.239, 0.075) on `board`: `map-lamps` 0.0069, `wiring` 0.0021.

Table objects a drawing confirms; the table's coordinate stays:

- `gi-4`, newlighttest3 (0.219013, 0.761957): `wiring` 0.0093.
- `gi-5`, newlighttest79 (0.691702, 0.761957): `wiring` 0.0072.
- `right-orbit-gate`, sw33 (0.893251, 0.100707): `map-lamps` 0.0199.
- `auto-launch`, swPlunger (0.940651, 0.88913): `wiring` 0.0118.
- `drop-target`, sw26 (0.585609, 0.400543): `map-lamps` 0.0024.
- `safe`, Wall:sw21 + Wall:sw24 (0.460871, 0.332391): `map-lamps` 0.0090.
- `left-slingshot`, LeftSlingShot (0.228163, 0.733567): `wiring` 0.0118.
- `right-slingshot`, RightSlingShot (0.682702, 0.736814): `wiring` 0.0111.
- `left-flipper`, LeftFlipper (0.287228, 0.841206): `wiring` 0.0018.
- `right-flipper`, RightFlipper (0.613308, 0.841161): `wiring` 0.0065.
- `fish-jaw`, fishmouth (0.069328, 0.42087): `map-parts` 0.0067.
- `episodes-sign`, l75 (0.470089, 0.101028): `map-parts` 0.0180.

Parts beyond the controls of a drawing, measured on two drawings of different art:

- `rip-flasher-right` (0.758, 0.024): the drawings differ by 0.0005; `wiring` 0.002 beyond the controls, 2 controls held out over 0.014 met within 0.0021, `map-lamps` 0.010 beyond the controls, 2 controls held out over 0.107 met within 0.0024.
- `rip-flasher-left` (0.609, 0.025): the drawings differ by 0.0012; `wiring` encloses it, `map-lamps` 0.001 beyond the controls, 2 controls held out over 0.010 met within 0.0019.
- `stage-dome` (0.071, 0.124): the drawings differ by 0.0037; `map-parts` 0.007 beyond the controls, 2 controls held out over 0.249 met within 0.0069, `map-coils` 0.275 beyond the controls, 39 controls held out over 0.553 met within 0.0138.
- `fish-eyes` (0.072, 0.403): the drawings differ by 0.0125; `map-parts` encloses it, `map-coils` 0.124 beyond the controls, 11 controls held out over 0.445 met within 0.0056.
- `ramp-exit-gate` (0.872, 0.306): the drawings differ by 0.0041; `map-switch-parts` 0.013 beyond the controls, 2 controls held out over 0.108 met within 0.0098, `map-switches` 0.068 beyond the controls, 2 controls held out over 0.290 met within 0.0031.
- `gi-30` (0.889, 0.026): the drawings differ by 0.0009; `wiring` 0.014 beyond the controls, 5 controls held out over 0.046 met within 0.0026, `map-lamps` 0.014 beyond the controls, 2 controls held out over 0.107 met within 0.0023.
- `left-post` (0.077, 0.657): the drawings differ by 0.0004; `wiring` encloses it, `map-lamps` 0.017 beyond the controls, 2 controls held out over 0.164 met within 0.0017.

Raised reflectors, measured on the assembly view and compared with the photographs:

- `reflector-left` (0.271, 0.234): 0.0095 on 3 photographs.
- `reflector-right` (0.34, 0.229): 0.0131 on 3 photographs.
- `reflector-ramp` (0.798, 0.493): 0.0164 on 2 photographs.

Parts of the back panel, as a share of its width on two views:

- `panel-gi-1` (0.098, 0.015): 0.0075; the panel lies 0.0212 beyond the controls, and 2 held out over 0.1130 are met within 0.0019.
- `panel-gi-2` (0.187, 0.014): 0.0067; the panel lies 0.0195 beyond the controls, and 2 held out over 0.1130 are met within 0.0019.
- `panel-gi-3` (0.275, 0.014): 0.0074; the panel lies 0.0177 beyond the controls, and 2 held out over 0.1130 are met within 0.0019.
- `panel-gi-4` (0.363, 0.014): 0.0077; the panel lies 0.0160 beyond the controls, and 2 held out over 0.1130 are met within 0.0019.
- `panel-gi-5` (0.452, 0.014): 0.0073; the panel lies 0.0145 beyond the controls, and 3 held out over 0.1130 are met within 0.0019.
- `panel-gi-6` (0.541, 0.014): 0.0065; the panel lies 0.0131 beyond the controls, and 3 held out over 0.1130 are met within 0.0019.
- `panel-gi-7` (0.63, 0.013): 0.0072; the panel lies 0.0119 beyond the controls, and 5 held out over 0.1130 are met within 0.0020.
- `panel-gi-8` (0.719, 0.013): 0.0065; the panel lies 0.0115 beyond the controls, and 5 held out over 0.1130 are met within 0.0020.
- `panel-gi-9` (0.806, 0.013): 0.0093; the panel lies 0.0170 beyond the controls, and 2 held out over 0.1072 are met within 0.0023.
- `panel-gi-10` (0.896, 0.013): 0.0078; the panel lies 0.0279 beyond the controls, and 2 held out over 0.1072 are met within 0.0023.
- `stage-gi-1` (0.129, 0.015): 0.0008; the panel lies 0.0206 beyond the controls, and 2 held out over 0.1130 are met within 0.0019.
- `stage-gi-2` (0.25, 0.014): 0.0040; the panel lies 0.0182 beyond the controls, and 2 held out over 0.1130 are met within 0.0019.
- `stage-flasher-1` (0.157, 0.014): 0.0009; the panel lies 0.0200 beyond the controls, and 2 held out over 0.1130 are met within 0.0019.
- `stage-flasher-2` (0.234, 0.014): 0.0020; the panel lies 0.0185 beyond the controls, and 2 held out over 0.1130 are met within 0.0019.
- `rip-window-1` (0.629, 0.013): 0.0010; the panel lies 0.0119 beyond the controls, and 5 held out over 0.1130 are met within 0.0020.
- `rip-window-2` (0.716, 0.013): 0.0005; the panel lies 0.0116 beyond the controls, and 5 held out over 0.1130 are met within 0.0020.
- `rip-window-3` (0.802, 0.013): 0.0000; the panel lies 0.0165 beyond the controls, and 2 held out over 0.1072 are met within 0.0023.
- `rip-window-4` (0.889, 0.013): 0.0016; the panel lies 0.0270 beyond the controls, and 2 held out over 0.1072 are met within 0.0023.

## Projections

- **switches 14 and 15, trough up-kicker (1):** The middle between the two opto boards. The boards carry both beams, one above the other, and the up-kicker lifts the ball that rests between them.
- **auto launch (2):** The shooter-lane switch, where the ball the autoplunger strikes rests.
- **control gate (6), drop target (7, 14), safe (8, 30), slingshots (12, 13), fish jaw (17), dancers (18), flippers (46, 48):** The part the coil moves, not the coil body below the board.

## Disclosures

- The picture of the bare board is the table author's copy of a print from before production: production turned the G.I. sockets' brackets the other way round and moved the dancers' relay. The drilled holes are those of the wiring drawing, which fits them within 0.006.
- The wiring drawing shows the board from below with its front edge at the top. Its fit takes the mirroring up.
- The outline of the assembly view (PDF 81) is 0.009 off at the front left corner, its largest residual.
- Switch 13 is checked by its number on the trough in the switch location drawing. That number lies 0.023 away, close to the limit.
- The Episodes sign keeps the table's place, which the assembly view alone confirms, 0.018 away. A photograph shows the order of its lamps.
- The yellow dome at the stage lies 0.275 beyond the controls of the coil location drawing; the assembly view, which it leaves by 0.007, supplies the coordinate.
- The switch parts page (PDF 83) prints the letters of switches 22 and 23 the other way round than the location drawing and the table.
- The two coin-door G.I. bulbs are counted, not placed.

## Promotion decision

author_ready: every used or optional device on the playfield and its back panel has a placement that a factory drawing, the bare board or a photograph confirms, or a disclosed projection onto a confirmed part; every other device has a controlled not-applicable record.
