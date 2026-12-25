# NASCAR (Stern, 2005) spatial blockers

Retained VPX SHA-256 `1bb18772126a5a64fc5e67eaca9d33a09c465485323271ecbde9ac802d8d41d3`; script `e78c4ee663dcfaf65bf4324193f6178097a0b396402a5d394474b5bd7f3aad59`; 925-file extraction manifest `7d720108756dcfa5397e14680c4c61cbdfb443e2f8157450ba68e71499412376`; world-space OBJ export `external:pinmame-vpx-sources/stern/nascar-2005/export-zedonius-1.01-vpu/Nascar (Stern 2005) 1.01_PMDsurround 1.02.obj` (`751b57e7b646add77d62fc182391eead4b55a622819f7c0542d418d38060ddbb`, verified against table bumper controls: sw49/sw49Ring offset 0.000004, sw50/sw50Ring offset 0.000003, sw51/sw51Ring offset 0.000004); manual `fdde9eedbd684f972413c14e724dc39a96107e205c737bc68594561988fa8c30`.

Bounds: `left=0 top=0 right=952 bottom=2180`. Every canonical coordinate is x/952 and y/2180 rounded to at most six places.

## Placement status

- `validated`: 156 devices
- `observed`: 0 devices
- `candidate`: 0 devices
- controlled `not_applicable` records: 56
- used/optional devices with no placement record: 3

  - `device.aux1-uk-left-up-down-post-left-outlane-ball-deflector`
  - `device.aux2-uk-center-up-down-post`
  - `device.aux3-uk-right-up-down-post-right-outlane-ball-deflector`

## Projection classes

- **switch:** The centre of the VPX object the embedded script binds to each switch (trigger, gate, spinner, wall target, kicker, slingshot wall, bumper), validated by its callout, unless the register below places the switch. The register puts the microswitches 11-13 at their rollers, the trough optos 14 and 15 at the hole over the up-kicker, the end-of-stroke contacts at the contact points, and three switches inside a mechanism on that mechanism: 20 on the windmill wheel, 30 on the popper and 39 on the test car.
- **lamp:** The centre of the insert Light each lamp's NFadeL call drives (all 80 playfield bulb placements across lamps 1-78, including l8a/l8b and l60a/l60b).
- **solenoid:** The object the script binds, validated by its callout, unless the register below places the coil. A coil that moves a part takes the place of that part: Q4 the wheel, Q5 and Q14 the test car, Q12 the middle drop target, Q13 the flap on the ramp, Q21 and Q22 the diverters' shafts, Q29 the sign, Q15 and Q16 the flippers' shafts. The three coils that strike a resting ball (Q1, Q2 and Q3) take the place of that ball. The magnets and the popper Q7 stand at their own openings in the board.
- **gi:** 31 of the 33 bulbs of an American machine: the 21 sockets of Page 109 at the holes drilled for them, and the ten bulbs of the back panel. The other two light the coin door.

## Drawing callout check

A placement is validated when its own callout on the factory location drawing (each callout paired with at most one placement of its label, nearest first) lands within 0.07 normalized of it under two least-squares fits of that page: one on independently read controls (jet-bumper caps and flipper pivots, or another crisp mechanism feature where balloons hide a pivot), and one, measured leave-one-out, on the page's other callout reads, from which any read beyond the limit is dropped. Placements without such a read keep their table status. Placements measured on a drawing are never checked against it. It validates 115 of the 115 table placements it checks ([seed](../../../tools/seeds/stern/nascar-2005-callouts.json)); the rest keep their observed status:


## Board, drawings and photographs

The [register seed](../../../tools/seeds/stern/nascar-2005-register.json) holds every point and every control, the [camera seed](../../../tools/seeds/stern/nascar-2005-cameras.json) those of the photographs. Each check has a limit of 0.025 normalized.

| Page | Controls | Largest residual | Largest leave-one-out error |
| --- | ---: | ---: | ---: |
| `table`: The retained table's playfield picture, redrawn on the board's drilling and cut-outs. | the frame | - | - |
| `board`: Flat scan of a bare production board from above, 600 dpi (12689 by 27915 pixels, SHA-256 6e7f71c4c7b3e0740cac0c45b9ddfab6137e375fc28c4bdc6fdac482e42a6411), reduced four times. | 98 | 0.0122 | 0.0132 |
| `wiring`: Service manual, PDF page 136, 'General Illumination Circuit Detailed Wiring Diagram', the board seen from below. Drawn from below, front edge at the top. | 83 | 0.0173 | 0.0177 |
| `underside`: Service manual, PDF page 136, the same view rendered at 400 dpi for the parts without a circle of their own. | 83 | 0.0174 | 0.0177 |
| `switch-map`: Service manual, PDF page 85, switch locations seen from above; the drawing's own image. | 76 | 0.0103 | 0.0121 |
| `coil-map`: Service manual, PDF page 9, coil and flasher locations seen from above; the drawing's own image. | 73 | 0.0108 | 0.0125 |
| `garage`: Photograph of the garage from above on a machine of the Dale Jr. edition, which shares the mechanical layout. | 10 | 0.0057 | 0.0120 |

Parts measured on the bare board and found on a drawing, whose controls enclose them:

- `gi-1` (0.797, 0.085): `wiring` 0.0009.
- `gi-2` (0.392, 0.093): `wiring` 0.0010.
- `gi-3` (0.15, 0.112): `wiring` 0.0031.
- `gi-4` (0.668, 0.144): `wiring` 0.0009.
- `gi-5` (0.773, 0.166): `wiring` 0.0028.
- `gi-6` (0.329, 0.177): `wiring` 0.0021.
- `gi-7` (0.768, 0.183): `wiring` 0.0001.
- `gi-8` (0.214, 0.187): `wiring` 0.0009.
- `gi-9` (0.216, 0.236): `wiring` 0.0013.
- `gi-10` (0.746, 0.264): `wiring` 0.0012.
- `gi-11` (0.885, 0.315): `wiring` 0.0009.
- `gi-12` (0.895, 0.344): `wiring` 0.0006.
- `gi-13` (0.145, 0.472): `wiring` 0.0029.
- `gi-14` (0.084, 0.571): `wiring` 0.0040.
- `gi-15` (0.856, 0.574): `wiring` 0.0026.
- `gi-16` (0.268, 0.739): `wiring` 0.0039.
- `gi-17` (0.713, 0.739): `wiring` 0.0025.
- `gi-18` (0.182, 0.768): `wiring` 0.0042.
- `gi-19` (0.773, 0.775): `wiring` 0.0022.
- `gi-20` (0.234, 0.785): `wiring` 0.0036.
- `gi-21` (0.726, 0.793): `wiring` 0.0030.
- `upper-test-car-flasher` (0.27, 0.123): `wiring` 0.0020.
- `lower-test-car-flasher` (0.564, 0.275): `wiring` 0.0196.
- `left-spinner-insert` (0.173, 0.297): `wiring` 0.0041.
- `right-spinner-insert` (0.695, 0.218): `wiring` 0.0020.
- `left-middle-insert` (0.469, 0.627): `wiring` 0.0022.
- `right-middle-insert` (0.51, 0.627): `wiring` 0.0027.
- `switch-35` (0.096, 0.809): `switch-map` 0.0034.
- `switch-47` (0.916, 0.211): `switch-map` 0.0034.
- `switch-37` (0.069, 0.801): `underside` 0.0068, `switch-map` 0.0014.
- `switch-48` (0.922, 0.225): `underside` 0.0010, `switch-map` 0.0032.
- `switch-34` (0.214, 0.846): `underside` 0.0045, `switch-map` 0.0014.
- `lower-magnet-left` (0.164, 0.831): `underside` 0.0041, `switch-map` 0.0021.
- `lower-magnet-right` (0.264, 0.862): `underside` 0.0025, `switch-map` 0.0015.
- `upper-magnet` (0.896, 0.172): `underside` 0.0012.
- `track-exit-popper` (0.528, 0.941): `underside` 0.0068.

Table objects that the board, a drawing or the photograph confirms; the table's coordinate stays:

- `motor`, Rotor (0.265173, 0.083486): `switch-map` 0.0047.
- `left-ramp-opto`, sw21 (0.267507, 0.107045): `switch-map` 0.0069.
- `test-car`, TestCar (0.51865, 0.233143): `board` 0.0117.
- `left-garage-target`, sw36a (0.544158, 0.253243): `garage` 0.0013.
- `right-garage-target`, sw36b (0.602325, 0.25525): `garage` 0.0026.
- `left-bumper`, sw49 (0.405862, 0.141908): `wiring` 0.0050.
- `bottom-bumper`, sw51 (0.592702, 0.182921): `wiring` 0.0011.
- `drop-target-bank`, sw18 (0.846493, 0.395302): `board` 0.0096.
- `left-slingshot`, LeftSlingShot (0.280532, 0.70597): `board` 0.0123, `underside` 0.0049.
- `right-slingshot`, RightSlingShot (0.698894, 0.706744): `board` 0.0188, `underside` 0.0169.
- `left-flipper`, LeftFlipper (0.322479, 0.818349): `board` 0.0042, `wiring` 0.0070.
- `right-flipper`, RightFlipper (0.654412, 0.818349): `board` 0.0037, `wiring` 0.0055.
- `left-track-diverter`, LDiverter (0.069571, 0.256851): `board` 0.0038, `wiring` 0.0013.
- `right-track-diverter`, RDiverter (0.901719, 0.458378): `board` 0.0027, `wiring` 0.0042.
- `midway-sign`, Flag (0.076829, 0.408613): `board` 0.0159, `underside` 0.0163.
- `left-dome`, FlasherT1 (0.097616, 0.598624): `board` 0.0128, `wiring` 0.0096.
- `right-dome`, FlasherT2 (0.878184, 0.600255): `board` 0.0077, `wiring` 0.0050.
- `shooter-ball`, sw16 (0.944853, 0.901204): `coil-map` 0.0228.

Parts that rest on one drawing alone. The drawing draws the part itself, and the page's controls enclose it:

- `left-flipper-contact` (0.34, 0.791) on `underside`.
- `right-flipper-contact` (0.708, 0.826) on `underside`.
- `right-ramp-diverter` (0.936, 0.301) on `coil-map`.
- `trough-up-kicker` (0.853, 0.892) on `underside`.
- `trough-1` (0.72, 0.928): 0.607 of the way along the ball channel on the trough's side view (PDF 102), between the channel's ends on `underside`.
- `trough-2` (0.764, 0.916): 0.737 of the way along the ball channel on the trough's side view (PDF 102), between the channel's ends on `underside`.
- `trough-3` (0.809, 0.904): 0.87 of the way along the ball channel on the trough's side view (PDF 102), between the channel's ends on `underside`.

The left end of the channel lies beyond the controls of the bottom view. The slot cut in the bare board runs the same way: its left and right ends lie 0.0091 and 0.0056 from the drawn ones.

## Back panel

The ten bulbs stand on the upright panel at the rear edge. Two photographs of one NASCAR locate the four right ones by themselves and put them 0.031 in front of the edge; one of the two photographs shows the six left ones, which are taken at that distance. The coil location drawing is the separate source; its limit is 0.02. A Dale Jr. machine, photographed separately, is given for comparison and decides nothing.

The controls lie on the board, in front of the panel and below the bulbs. They reach beyond every bulb to the left and to the right, but not in depth or height. Each bulb was therefore placed again with other lenses: 5 percent more or less focal length and the fitted one, each with and without distortion, in every combination for the two photographs, and with its reads moved along the row by the distance between two readings, at least 1 pixel. The distance to the edge changes between 0.018 and 0.043 then, but no bulb moves along the panel by more than 0.019.

| Photograph | Controls | From x to x | RMS, pixels | Largest, pixels |
| --- | ---: | --- | ---: | ---: |
| `c004`: NASCAR machine, whole playfield from the front, Pinside post 1944111 | 53 | 0.188 to 0.91 | 1.3 | 2.9 |
| `c006`: the same NASCAR machine from the left, hauler removed, Pinside post 1944111 | 45 | 0.065 to 0.899 | 2.2 | 5.7 |
| `c506`: Dale Jr. machine from the front, Pinside post 7601180 | 35 | 0.188 to 0.727 | 0.4 | 1.2 |

| Bulb | Photographs, x | Drawing, x | Difference | Read error, pixels | Range with other lenses and reads | Dale Jr. machine, x |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `bulb-1` | 0.093 | 0.1 | 0.007 | 1.0 | 0.075 to 0.107 | 0.119, beyond its controls |
| `bulb-2` | 0.137 | 0.145 | 0.008 | 1.0 | 0.119 to 0.151 | not visible |
| `bulb-3` | 0.431 | 0.433 | 0.002 | 1.0 | 0.412 to 0.444 | 0.438 |
| `bulb-4` | 0.478 | 0.483 | 0.005 | 1.0 | 0.459 to 0.491 | 0.485 |
| `bulb-5` | 0.53 | 0.532 | 0.002 | 1.0 | 0.511 to 0.542 | 0.533 |
| `bulb-6` | 0.577 | 0.582 | 0.005 | 1.0 | 0.558 to 0.589 | 0.579 |
| `bulb-7` | 0.636 | 0.646 | 0.01 | 1.0 | 0.627 to 0.645 | 0.642 |
| `bulb-8` | 0.717 | 0.725 | 0.008 | 1.0 | 0.705 to 0.729 | 0.717 |
| `bulb-9` | 0.794 | 0.807 | 0.013 | 1.0 | 0.779 to 0.809 | 0.792, beyond its controls |
| `bulb-10` | 0.867 | 0.882 | 0.015 | 1.0 | 0.848 to 0.886 | 0.866, beyond its controls |

## Without a place

- `device.aux1-uk-left-up-down-post-left-outlane-ball-deflector`: The coil chart (PDF 8), the UK assembly page (PDF 131) and the cabinet diagram (PDF 141) list it, but neither the coil map (PDF 9) nor the bottom view (PDF 136) draws it. The small board outline on PDF 131 cannot place it: that outline puts AUX 2 below the drain opening, where the bare board has the rail and the exit channel of the race track, and AUX 3 on the two holes of the lane guide between the right return lane and the outlane. The short slot before the outlane is not its opening: it belongs to the adjustable outlane post, a fixed post with a rubber that every machine has; photograph c004 shows the right one standing there on an ordinary NASCAR. Resolution path: a photograph of this area, from above or below, on a NASCAR or Grand Prix sold in the United Kingdom, or Stern's installation sheet for the UK post kit.
- `device.aux2-uk-center-up-down-post`: The coil chart (PDF 8), the UK assembly page (PDF 131) and the cabinet diagram (PDF 141) list it, but neither the coil map (PDF 9) nor the bottom view (PDF 136) draws it. The small board outline on PDF 131 cannot place it: that outline puts AUX 2 below the drain opening, where the bare board has the rail and the exit channel of the race track, and AUX 3 on the two holes of the lane guide between the right return lane and the outlane. The scanned board has no hole for it between the flippers, where the drain opening leaves no wood in front of the flipper tips. A British dealer's stock picture of a Grand Prix shows no post there, but does not say whether that machine had the kit. Resolution path: a photograph of this area, from above or below, on a NASCAR or Grand Prix sold in the United Kingdom, or Stern's installation sheet for the UK post kit.
- `device.aux3-uk-right-up-down-post-right-outlane-ball-deflector`: The coil chart (PDF 8), the UK assembly page (PDF 131) and the cabinet diagram (PDF 141) list it, but neither the coil map (PDF 9) nor the bottom view (PDF 136) draws it. The small board outline on PDF 131 cannot place it: that outline puts AUX 2 below the drain opening, where the bare board has the rail and the exit channel of the race track, and AUX 3 on the two holes of the lane guide between the right return lane and the outlane. The short slot before the outlane is not its opening: it belongs to the adjustable outlane post, a fixed post with a rubber that every machine has; photograph c004 shows the right one standing there on an ordinary NASCAR. Resolution path: a photograph of this area, from above or below, on a NASCAR or Grand Prix sold in the United Kingdom, or Stern's installation sheet for the UK post kit.

## Promotion decision

Partial. Every device of the standard machine has a validated placement or a controlled not-applicable record. The three posts of the optional UK kit have no place that a drawing, a board or a photograph supports, so spatial_placement stays in coverage.missing.
