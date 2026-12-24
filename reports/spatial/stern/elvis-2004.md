# Elvis (Stern, 2004) spatial blockers

Retained VPX SHA-256 `d53202dea8620d92b6598894e71b26de59db1a0932234ceb5938f0844d22afc6`; script `51594f64207eca7afec821dea1ecd607d7cc756187d8ff63d7a815bb4c6c17ad`; 1119-file extraction manifest `43fad35f4be49537c2ff14cba101defb2f6dfe0117d15f4889642f92743a2fea`; manual `83593eb6de4c468c3acfb842c38a81563bc0f4bfbfa6d3a9ff39123b86342125`.

Bounds: `left=0 top=0 right=952 bottom=2115`. Every canonical coordinate is x/952 and y/2115 rounded to at most six places.

## Placement status

- `validated`: 113 devices
- `observed`: 48 devices
- `candidate`: 0 devices
- controlled `not_applicable` records: 54
- used devices with no placement record: 0


## Drawings and board

The [register seed](../../../tools/seeds/stern/elvis-2004-register.json) holds every point and every control. Each check has a limit of 0.025 normalized.

| Page | Controls | Largest residual | Largest leave-one-out error |
| --- | ---: | ---: | ---: |
| `board`: The retained table's playfield picture: the bare board with its drilled holes and openings. | the frame | - | - |
| `wiring`: Service manual, PDF page 122, 'Playfield Terminal Strips, Fuses & Misc.', the board seen from below. Drawn from below, front edge at the top. | 10 | 0.0015 | 0.0060 |
| `gi-circuit`: Service manual, PDF page 120, 'General Illumination Circuit Detailed Wiring Diagram', the board seen from below; the letter on each disc names its circuit. Drawn from below, front edge at the top. | 8 | 0.0013 | 0.0140 |
| `map-switches`: Service manual, PDF page 33, playfield switch locations; the drawing's own image. | 55 | 0.0064 | 0.0068 |
| `map-coils`: Service manual, PDF page 35, playfield coil and flasher locations; the drawing's own image. | 54 | 0.0065 | 0.0070 |
| `map-lamps`: Service manual, PDF page 39, playfield lamp locations; the drawing's own image. | 38 | 0.0049 | 0.0052 |
| `map-parts`: Service manual, PDF page 84, playfield parts above the board; the drawing's own image. | 29 | 0.0051 | 0.0070 |

Parts found on the bare board and on a drawing:

- `gi-1` (0.212, 0.754) on `wiring`: `board` 0.0007.
- `gi-2` (0.7, 0.754) on `wiring`: `board` 0.0006.
- `gi-3` (0.722, 0.717) on `board`: `wiring` 0.0001, `gi-circuit` 0.0127.
- `gi-4` (0.19, 0.716) on `board`: `wiring` 0.0006, `gi-circuit` 0.0094.
- `gi-5` (0.935, 0.529) on `board`: `wiring` 0.0006.
- `gi-6` (0.963, 0.502) on `board`: `wiring` 0.0004, `gi-circuit` 0.0072.
- `gi-7` (0.049, 0.405) on `board`: `wiring` 0.0006, `gi-circuit` 0.0099.
- `gi-8` (0.965, 0.337) on `board`: `wiring` 0.0009, `gi-circuit` 0.0097.
- `gi-9` (0.042, 0.337) on `board`: `wiring` 0.0006, `gi-circuit` 0.0104.
- `gi-10` (0.759, 0.286) on `board`: `wiring` 0.0003, `gi-circuit` 0.0126.
- `gi-11` (0.042, 0.282) on `board`: `wiring` 0.0005, `gi-circuit` 0.0008.
- `gi-12` (0.179, 0.283) on `board`: `wiring` 0.0006, `gi-circuit` 0.0106.
- `gi-13` (0.261, 0.283) on `board`: `wiring` 0.0005, `gi-circuit` 0.0141.
- `gi-14` (0.856, 0.278) on `board`: `wiring` 0.0003, `gi-circuit` 0.0117.
- `gi-15` (0.171, 0.239) on `board`: `wiring` 0.0008, `gi-circuit` 0.0108.
- `gi-16` (0.316, 0.211) on `board`: `wiring` 0.0008, `gi-circuit` 0.0014.
- `gi-17` (0.143, 0.201) on `board`: `wiring` 0.0008, `gi-circuit` 0.0103.
- `gi-18` (0.297, 0.169) on `board`: `wiring` 0.0012, `gi-circuit` 0.0130.
- `gi-19` (0.372, 0.144) on `board`: `wiring` 0.0009, `gi-circuit` 0.0008.
- `gi-20` (0.462, 0.111) on `board`: `wiring` 0.0009, `gi-circuit` 0.0104.
- `gi-21` (0.365, 0.11) on `board`: `wiring` 0.0009, `gi-circuit` 0.0122.
- `gi-22` (0.551, 0.097) on `board`: `wiring` 0.0005, `gi-circuit` 0.0118.
- `gi-23` (0.73, 0.071) on `board`: `wiring` 0.0007, `gi-circuit` 0.0124.
- `gi-24` (0.64, 0.084) on `board`: `wiring` 0.0004, `gi-circuit` 0.0118.
- `gi-25` (0.07, 0.06) on `board`: `wiring` 0.0011, `gi-circuit` 0.0056.
- `gi-26` (0.946, 0.014) on `wiring`: `board` 0.0018.
- `gi-27` (0.187, 0.019) on `board`: `wiring` 0.0014, `gi-circuit` 0.0121.
- `gi-lane-left-outer` (0.155, 0.8) on `board`: `gi-circuit` 0.0019.
- `gi-lane-right-outer` (0.757, 0.8) on `board`: `gi-circuit` 0.0013.
- `gi-lane-left-inner` (0.22, 0.82) on `board`: `gi-circuit` 0.0008.
- `gi-lane-right-inner` (0.692, 0.82) on `board`: `gi-circuit` 0.0013.
- `left-sling-switch-front` (0.24, 0.748) on `wiring`: `board` 0.0005.
- `left-sling-switch-rear` (0.207, 0.705) on `wiring`: `board` 0.0009.
- `right-sling-switch-front` (0.672, 0.748) on `wiring`: `board` 0.0005.
- `right-sling-switch-rear` (0.706, 0.705) on `wiring`: `board` 0.0008.

Table objects a drawing confirms; the table's coordinate stays:

- `lamp-1`, l1 (0.455763, 0.856011): `wiring` 0.0040.
- `lamp-2`, l2 (0.05806, 0.688372): `wiring` 0.0035.
- `lamp-3`, l3 (0.136031, 0.676561): `wiring` 0.0034.
- `lamp-4`, l4 (0.775272, 0.676407): `wiring` 0.0030.
- `lamp-5`, l5 (0.854223, 0.689155): `wiring` 0.0038.
- `lamp-6`, l6 (0.806391, 0.601641): `wiring` 0.0036.
- `lamp-7`, l7 (0.588757, 0.378229): `wiring` 0.0034.
- `lamp-8`, l8 (0.427163, 0.216573): `wiring` 0.0021.
- `lamp-9`, l9 (0.308595, 0.761325): `wiring` 0.0048.
- `lamp-10`, l10 (0.38008, 0.783854): `wiring` 0.0046.
- `lamp-11`, l11 (0.454979, 0.807302): `wiring` 0.0042.
- `lamp-12`, l12 (0.528656, 0.783769): `wiring` 0.0040.
- `lamp-13`, l13 (0.599196, 0.76142): `wiring` 0.0044.
- `lamp-14`, l14 (0.454459, 0.502097): `wiring` 0.0033.
- `lamp-15`, l15 (0.454459, 0.538828): `wiring` 0.0033.
- `lamp-16`, l16 (0.454459, 0.575832): `wiring` 0.0035.
- `lamp-17`, l17 (0.274803, 0.68916): `wiring` 0.0035.
- `lamp-18`, l18 (0.292942, 0.664694): `wiring` 0.0033.
- `lamp-19`, l19 (0.325543, 0.644147): `wiring` 0.0039.
- `lamp-20`, l20 (0.372062, 0.629054): `wiring` 0.0038.
- `lamp-21`, l21 (0.426661, 0.621154): `wiring` 0.0038.
- `lamp-22`, l22 (0.298031, 0.435097): `wiring` 0.0038.
- `lamp-23`, l23 (0.318433, 0.471622): `wiring` 0.0021.
- `lamp-24`, l24 (0.334103, 0.502493): `wiring` 0.0033.
- `lamp-25`, l25 (0.484229, 0.62109): `wiring` 0.0036.
- `lamp-26`, l26 (0.538443, 0.629801): `wiring` 0.0044.
- `lamp-27`, l27 (0.584241, 0.644275): `wiring` 0.0038.
- `lamp-28`, l28 (0.618587, 0.664911): `wiring` 0.0035.
- `lamp-29`, l29 (0.636032, 0.689675): `wiring` 0.0039.
- `lamp-30`, l30 (0.744789, 0.408512): `wiring` 0.0088.
- `lamp-31`, l31 (0.689998, 0.479399): `wiring` 0.0089.
- `lamp-32`, l32 (0.6664, 0.507338): `wiring` 0.0033.
- `lamp-33`, l33 (0.127172, 0.576872): `wiring` 0.0091.
- `lamp-34`, l34 (0.140494, 0.546907): `wiring` 0.0084.
- `lamp-35`, l35 (0.153696, 0.516737): `wiring` 0.0080.
- `lamp-36`, l36 (0.166599, 0.486685): `wiring` 0.0065.
- `lamp-37`, l37 (0.179694, 0.456397): `wiring` 0.0090.
- `lamp-38`, l38 (0.83196, 0.433374): `wiring` 0.0128.
- `lamp-39`, l39 (0.728219, 0.532706): `wiring` 0.0030.
- `lamp-40`, l40 (0.696847, 0.565984): `wiring` 0.0037.
- `lamp-41`, l41 (0.188191, 0.42473): `wiring` 0.0044.
- `lamp-42`, l42 (0.231099, 0.482791): `wiring` 0.0055.
- `lamp-43`, l43 (0.255883, 0.515613): `wiring` 0.0055.
- `lamp-44`, l44 (0.280753, 0.545272): `wiring` 0.0039.
- `lamp-45`, l45 (0.459242, 0.243562): `wiring` 0.0084.
- `lamp-46`, l46 (0.476099, 0.270038): `wiring` 0.0100.
- `lamp-47`, l47 (0.492186, 0.297427): `wiring` 0.0082.
- `lamp-48`, l48 (0.508373, 0.323799): `wiring` 0.0032.
- `lamp-49`, l49 (0.359621, 0.392433): `wiring` 0.0030.
- `lamp-50`, l50 (0.371338, 0.425531): `wiring` 0.0035.
- `lamp-51`, l51 (0.412152, 0.335007): `wiring` 0.0060.
- `lamp-52`, l52 (0.459636, 0.358022): `wiring` 0.0043.
- `lamp-53`, l53 (0.499634, 0.375102): `wiring` 0.0023.
- `lamp-54`, l54 (0.638981, 0.419347): `wiring` 0.0051.
- `lamp-55`, l55 (0.610767, 0.465103): `wiring` 0.0028.
- `lamp-56`, l56 (0.583809, 0.510758): `wiring` 0.0016.
- `lamp-57`, l57 (0.506051, 0.051947): `wiring` 0.0029.
- `lamp-58`, l58 (0.594579, 0.039626): `wiring` 0.0038.
- `lamp-59`, l59 (0.684882, 0.025734): `wiring` 0.0031.
- `lamp-63`, l63 (0.452184, 0.188053): `wiring` 0.0020.
- `lamp-64`, l64 (0.477969, 0.159769): `wiring` 0.0024.
- `switch-9`, sw9 (0.853114, 0.575308): `wiring` 0.0069.
- `switch-36`, sw36 (0.510357, 0.234691): `wiring` 0.0062.
- `switch-37`, sw37 (0.526587, 0.261921): `wiring` 0.0068.
- `switch-38`, sw38 (0.542571, 0.288819): `wiring` 0.0065.
- `switch-39`, sw39 (0.558556, 0.315495): `wiring` 0.0063.
- `switch-40`, sw40 (0.60364, 0.341729): `wiring` 0.0095.
- `switch-41`, sw41 (0.507754, 0.104298): `wiring` 0.0033.
- `switch-42`, sw42 (0.596357, 0.09172): `wiring` 0.0024.
- `switch-43`, sw43 (0.68564, 0.079142): `wiring` 0.0019.
- `switch-57`, sw57 (0.061002, 0.757231): `wiring` 0.0026.
- `switch-58`, sw58 (0.136048, 0.737866): `wiring` 0.0028.
- `switch-60`, sw60 (0.852877, 0.757511): `wiring` 0.0021.
- `switch-61`, sw61 (0.776969, 0.738529): `wiring` 0.0018.
- `top-saucer`, sw32 (0.371927, 0.017064): `wiring` 0.0020.
- `centre-saucer`, sw34 (0.684315, 0.33879): `wiring` 0.0016.
- `auto-launch`, swPlunger (0.944016, 0.885483): `wiring` 0.0200.
- `switch-17`, sw17 (0.07264, 0.568972): `map-lamps` 0.0018.
- `switch-18`, sw18 (0.08491, 0.539369): `map-lamps` 0.0019.
- `switch-19`, sw19 (0.098161, 0.509766): `map-lamps` 0.0023.
- `switch-20`, sw20 (0.111904, 0.478395): `map-lamps` 0.0024.
- `switch-21`, sw21 (0.12458, 0.449013): `map-lamps` 0.0018.
- `switch-22`, sw22 (0.370677, 0.202708): `map-parts` 0.0040.
- `switch-23`, sw23 (0.392441, 0.179463): `map-parts` 0.0025.
- `switch-24`, sw24 (0.414389, 0.15298): `map-parts` 0.0057.
- `switch-46`, sw46 (0.923436, 0.284222): `map-switches` 0.0175.
- `switch-48`, sw48 (0.86575, 0.146975): `map-switches` 0.0069.
- `switch-52`, sw52 (0.714587, 0.065327): `map-switches` 0.0135.
- `switch-53`, sw53 (0.736227, 0.086841): `map-switches` 0.0096.
- `spinner`, sw25 (0.158378, 0.383704): `map-parts` 0.0027, `map-lamps` 0.0043.
- `hound-dog`, sw64 (0.339512, 0.353322): `map-parts` 0.0086, `map-switches` 0.0108.
- `switch-45`, sw45 (0.651705, 0.045029): `map-coils` 0.0156.
- `left-bumper`, Bumper1 (0.554263, 0.184437): `wiring` 0.0015.
- `right-bumper`, Bumper2 (0.76452, 0.153554): `wiring` 0.0006.
- `bottom-bumper`, Bumper3 (0.720709, 0.251977): `wiring` 0.0010.
- `magnet`, Magnet (0.902042, 0.375403): `wiring` 0.0016.
- `hotel-lock`, HLock (0.871993, 0.165977): `wiring` 0.0039.
- `upper-left-flipper`, LeftFlipper1 (0.2514, 0.145168): `wiring` 0.0009.
- `upper-right-flipper`, RightFlipper1 (0.911046, 0.443175): `wiring` 0.0017.
- `left-flipper`, LeftFlipper (0.289147, 0.843663): `wiring` 0.0008.
- `right-flipper`, RightFlipper (0.622531, 0.843663): `wiring` 0.0001.
- `left-slingshot`, LeftSlingshot (0.227783, 0.724071): `wiring` 0.0110.
- `right-slingshot`, RightSlingshot (0.681637, 0.724783): `wiring` 0.0135.
- `sling-flasher-left`, Flasherlight2 (0.206877, 0.74442): `map-parts` 0.0006.
- `sling-flasher-right`, Flasherlight1 (0.703001, 0.744607): `map-parts` 0.0038.

Parts that only drawings of the manual show, therefore only `observed`:

- `shooter-lane-gate` (0.908, 0.564) on `map-parts`: `map-switches` 0.0117.
- `trough-1` (0.709, 0.907) on `wiring`.
- `trough-2` (0.75, 0.897) on `wiring`.
- `trough-3` (0.79, 0.886) on `wiring`.
- `trough-optos` (0.82, 0.877) on `wiring`.
- `left-flipper-eos` (0.268, 0.859) on `wiring`.
- `right-flipper-eos` (0.663, 0.845) on `wiring`.
- `left-orbit-gate` (0.137, 0.091) on `map-parts`: `map-lamps` 0.0221, `map-switches` 0.0047.
- `inner-loop-gate` (0.201, 0.188) on `map-parts`: `map-lamps` 0.0076, `map-switches` 0.0072.
- `left-ramp-gate` (0.242, 0.035) on `map-coils`: `map-switches` 0.0030.
- `left-ramp-exit-gate` (0.322, 0.286) on `map-parts`: `map-coils` 0.0176.
- `right-orbit-gate` (0.893, 0.044) on `map-parts`: `map-lamps` 0.0119, `map-switches` 0.0094.
- `spinner-dome` (0.091, 0.307) on `map-parts`: `map-switches` 0.0014.
- `flipper-flasher-front` (0.918, 0.492) on `map-parts`: `map-coils` 0.0052.
- `flipper-flasher-rear` (0.951, 0.383) on `map-parts`: `map-coils` 0.0131.
- `spot-light` (0.675, 0.319) on `map-parts`: `map-lamps` 0.0043.
- `gifts-65` (0.086, 0.552) on `map-parts`.
- `gifts-66` (0.097, 0.526) on `map-parts`.
- `gifts-67` (0.108, 0.5) on `map-parts`.
- `gifts-68` (0.12, 0.474) on `map-parts`.
- `gifts-69` (0.13, 0.449) on `map-parts`.
- `extras-plate-1` (0.888, 0.223) on `map-parts`: `map-lamps` 0.0063, `map-coils` 0.0152.
- `extras-plate-2` (0.888, 0.238) on `map-parts`: `map-lamps` 0.0062, `map-coils` 0.0156.
- `extras-plate-3` (0.888, 0.253) on `map-parts`: `map-lamps` 0.0057, `map-coils` 0.0153.
- `reflector-left` (0.136, 0.436) on `map-parts`.
- `reflector-gate` (0.878, 0.534) on `map-parts`.

Parts of the back panel, as a share of its width on two views of the manual, therefore only `observed`:

- `panel-gi-1` (0.099, 0.002): 0.0019.
- `panel-gi-2` (0.186, 0.002): 0.0000.
- `panel-gi-3` (0.276, 0.002): 0.0003.
- `panel-gi-4` (0.366, 0.002): 0.0001.
- `panel-gi-5` (0.456, 0.002): 0.0003.
- `panel-gi-6` (0.545, 0.002): 0.0001.
- `panel-gi-7` (0.635, 0.002): 0.0003.
- `panel-gi-8` (0.724, 0.002): 0.0013.
- `panel-gi-9` (0.813, 0.002): 0.0025.
- `panel-gi-10` (0.904, 0.002): 0.0016.
- `encore-1` (0.112, 0.002): 0.0035.
- `encore-2` (0.19, 0.002): 0.0024.
- `encore-3` (0.266, 0.002): 0.0034.
- `encore-4` (0.346, 0.002): 0.0002.
- `encore-5` (0.424, 0.002): 0.0010.
- `encore-6` (0.5, 0.002): 0.0000.
- `panel-60` (0.588, 0.002): 0.0001.
- `panel-61` (0.588, 0.002): 0.0001.
- `panel-62` (0.588, 0.002): 0.0001.
- `panel-flasher-left` (0.116, 0.002): 0.0007.
- `panel-flasher-middle` (0.5, 0.002): 0.0000.
- `panel-flasher-right` (0.904, 0.002): 0.0014.

## Projections

- **switches 14 and 15, trough up-kicker (1):** The opto boards beside the up-kicker. They carry both beams, one above the other, and the up-kicker lifts the ball that rests in the lower one.
- **auto launch (2):** The shooter-lane switch, where the ball the autoplunger strikes rests.
- **drop-target reset (3):** The middle one of the bank's five targets.
- **slingshots (17, 18), flippers (13, 14, 46, 48), bumpers (9-11), saucers (6, 12):** The part the coil moves or the hole it empties, not the coil body below the board.
- **home switch 33, stepper (25-28), legs (29), arms (30):** The table's stand primitive under the figure, which moves along its track.
- **control gate (8), hotel door (19):** The table's gate and door, not the coil's bracket below the board.
- **lamps 1-59, 63 and 64:** The centre of the table's insert light. The socket that the wiring drawing shows below it lies at most 0.013 away.
- **bumper G.I. emitters 32-34:** The bumper's centre; the bulb stands under its cap.
- **back panel:** The part's column along the upright panel and the plane of the panel. Lamps 60-62 stand one below the other and share one place.

## Disclosures

- The wiring drawings show the board from below with its front edge at the top. Their fits take the mirroring up.
- The location drawings (PDF 33, 35, 39), the assembly view (PDF 84) and the wiring drawings (PDF 120, 122) count as one drawing, because nobody has measured that they differ. Their agreement finds a misread number and validates nothing.
- Lamps, switches and coils are validated where a drawing and the retained table's object agree. The four sling contacts and 31 G.I. sockets are validated by the bare board's openings and drilled holes.
- The discs of the G.I. drawing (PDF 120) are drawn beside their sockets, up to 0.016 away. The place is always the board's hole.
- The retained table's switches 26, 27, 30, 31 and 47 and flasher 22 stood 0.025 to 0.083 from the drawn gates and the drawn dome. They now take the drawing's place.
- The table's switch 28 lies where the switch location drawing prints the number 51, so the object may have been set by that number. No drawing shows the gate's flap clear of other lines, and the place stays the table's.
- The location drawings print some numbers over their parts. The part's visible outline was read, never the number.
- The IPDB photographs of the underside (42 and 43) show a prototype at 480 by 640 pixels, too coarse to read the trough or the flipper contacts.
- The two coin-door G.I. bulbs are counted, not placed.

## Unresolved geometry

- `switch.10-shooter-lane-exit.sensor`: measured on the assembly view (PDF 84); the switch location drawing (PDF 33) puts it 0.012 away; it stays observed, because only the manual's one drawing shows it.
- `switch.11-4-ball-trough-1-left.sensor`: measured on the wiring drawing (PDF 122); it stays observed, because only the manual's one drawing shows it.
- `switch.12-4-ball-trough-2.sensor`: measured on the wiring drawing (PDF 122); it stays observed, because only the manual's one drawing shows it.
- `switch.13-4-ball-trough-3.sensor`: measured on the wiring drawing (PDF 122); it stays observed, because only the manual's one drawing shows it.
- `switch.14-4-ball-trough-vuk-opto.sensor`: measured on the wiring drawing (PDF 122); it stays observed, because only the manual's one drawing shows it.
- `switch.15-4-ball-stacking-opto.sensor`: measured on the wiring drawing (PDF 122); it stays observed, because only the manual's one drawing shows it.
- `switch.26-left-orbit-high.sensor`: measured on the assembly view (PDF 84); the lamp location drawing (PDF 39) puts it 0.022 away; the switch location drawing (PDF 33) puts it 0.005 away; it stays observed, because only the manual's one drawing shows it.
- `switch.27-inner-loop.sensor`: measured on the assembly view (PDF 84); the lamp location drawing (PDF 39) puts it 0.008 away; the switch location drawing (PDF 33) puts it 0.007 away; it stays observed, because only the manual's one drawing shows it.
- `switch.28-right-ramp-exit.sensor`: the retained table's object. No drawing shows the flap of this gate clear of other lines.
- `switch.30-left-ramp-made.sensor`: measured on the coil location drawing (PDF 35); the switch location drawing (PDF 33) puts it 0.003 away; it stays observed, because only the manual's one drawing shows it.
- `switch.31-left-ramp-exit.sensor`: measured on the assembly view (PDF 84); the coil location drawing (PDF 35) puts it 0.018 away; it stays observed, because only the manual's one drawing shows it.
- `switch.33-elvis-home.sensor`: the retained table's object. The figure's home contact turns with it; its place is that of the figure.
- `switch.47-right-orbit-high.sensor`: measured on the assembly view (PDF 84); the lamp location drawing (PDF 39) puts it 0.012 away; the switch location drawing (PDF 33) puts it 0.009 away; it stays observed, because only the manual's one drawing shows it.
- `switch.63-hotel-door.sensor`: the retained table's object. The drawings print the number over the hotel and show no contact.
- `switch.81-right-flipper-end-of-stroke.sensor`: measured on the wiring drawing (PDF 122); it stays observed, because only the manual's one drawing shows it.
- `switch.83-left-flipper-end-of-stroke.sensor`: measured on the wiring drawing (PDF 122); it stays observed, because only the manual's one drawing shows it.
- `device.q1-trough-up-kicker.effect`: measured on the wiring drawing (PDF 122); it stays observed, because only the manual's one drawing shows it.
- `device.q8-control-gate.effect`: the retained table's object. The wiring drawing shows the coil's bracket below the board, not the gate it works.
- `device.q19-hotel-door.effect`: the retained table's object. The wiring drawing shows the coil's bracket below the board, not the door it works.
- `device.q20-back-panel-flashers-x2.emitter.1`: placed along the back panel on the lamp location drawing (PDF 39); the General Illumination drawing (PDF 120) puts it 0.001 of the panel's width away; it stays observed, because only the manual shows it.
- `device.q20-back-panel-flashers-x2.emitter.2`: placed along the back panel on the lamp location drawing (PDF 39); the General Illumination drawing (PDF 120) puts it 0.001 of the panel's width away; it stays observed, because only the manual shows it.
- `device.q21-back-panel-tcb-flasher.emitter`: placed along the back panel on the lamp location drawing (PDF 39); the General Illumination drawing (PDF 120) puts it 0.000 of the panel's width away; it stays observed, because only the manual shows it.
- `device.q22-spinner-flasher.emitter`: measured on the assembly view (PDF 84); the switch location drawing (PDF 33) puts it 0.001 away; it stays observed, because only the manual's one drawing shows it.
- `device.q23-upper-right-flipper-flashers-x2.emitter.1`: measured on the assembly view (PDF 84); the coil location drawing (PDF 35) puts it 0.005 away; it stays observed, because only the manual's one drawing shows it.
- `device.q23-upper-right-flipper-flashers-x2.emitter.2`: measured on the assembly view (PDF 84); the coil location drawing (PDF 35) puts it 0.013 away; it stays observed, because only the manual's one drawing shows it.
- `device.q25-stepper-phase-1.effect`: the retained table's object. The place is the figure the output moves.
- `device.q26-stepper-phase-2.effect`: the retained table's object. The place is the figure the output moves.
- `device.q27-stepper-phase-3.effect`: the retained table's object. The place is the figure the output moves.
- `device.q28-stepper-phase-4.effect`: the retained table's object. The place is the figure the output moves.
- `device.q29-elvis-legs.effect`: the retained table's object. The place is the figure the output moves.
- `device.q30-elvis-arms.effect`: the retained table's object. The place is the figure the output moves.
- `device.q31-elvis-spot-light-flasher.emitter`: measured on the assembly view (PDF 84); the lamp location drawing (PDF 39) puts it 0.004 away; it stays observed, because only the manual's one drawing shows it.
- `lamp.60-heart.emitter`: placed along the back panel on the lamp location drawing (PDF 39); the General Illumination drawing (PDF 120) puts it 0.000 of the panel's width away; it stays observed, because only the manual shows it.
- `lamp.61-break.emitter`: placed along the back panel on the lamp location drawing (PDF 39); the General Illumination drawing (PDF 120) puts it 0.000 of the panel's width away; it stays observed, because only the manual shows it.
- `lamp.62-hotel.emitter`: placed along the back panel on the lamp location drawing (PDF 39); the General Illumination drawing (PDF 120) puts it 0.000 of the panel's width away; it stays observed, because only the manual shows it.
- `lamp.65-video-mode.emitter`: measured on the assembly view (PDF 84); it stays observed, because only the manual's one drawing shows it.
- `lamp.66-gold-record.emitter`: measured on the assembly view (PDF 84); it stays observed, because only the manual's one drawing shows it.
- `lamp.67-king-of-rock-n-roll.emitter`: measured on the assembly view (PDF 84); it stays observed, because only the manual's one drawing shows it.
- `lamp.68-lite-extra-ball.emitter`: measured on the assembly view (PDF 84); it stays observed, because only the manual's one drawing shows it.
- `lamp.69-encore-letter.emitter`: measured on the assembly view (PDF 84); it stays observed, because only the manual's one drawing shows it.
- `lamp.70-graceland.emitter`: measured on the assembly view (PDF 84); the lamp location drawing (PDF 39) puts it 0.006 away; the coil location drawing (PDF 35) puts it 0.015 away; it stays observed, because only the manual's one drawing shows it.
- `lamp.71-special.emitter`: measured on the assembly view (PDF 84); the lamp location drawing (PDF 39) puts it 0.006 away; the coil location drawing (PDF 35) puts it 0.016 away; it stays observed, because only the manual's one drawing shows it.
- `lamp.72-extra-ball.emitter`: measured on the assembly view (PDF 84); the lamp location drawing (PDF 39) puts it 0.006 away; the coil location drawing (PDF 35) puts it 0.015 away; it stays observed, because only the manual's one drawing shows it.
- `lamp.73-encore-e-first.emitter`: placed along the back panel on the lamp location drawing (PDF 39); the General Illumination drawing (PDF 120) puts it 0.004 of the panel's width away; it stays observed, because only the manual shows it.
- `lamp.74-encore-n.emitter`: placed along the back panel on the lamp location drawing (PDF 39); the General Illumination drawing (PDF 120) puts it 0.002 of the panel's width away; it stays observed, because only the manual shows it.
- `lamp.75-encore-c.emitter`: placed along the back panel on the lamp location drawing (PDF 39); the General Illumination drawing (PDF 120) puts it 0.003 of the panel's width away; it stays observed, because only the manual shows it.
- `lamp.76-encore-o.emitter`: placed along the back panel on the lamp location drawing (PDF 39); the General Illumination drawing (PDF 120) puts it 0.000 of the panel's width away; it stays observed, because only the manual shows it.
- `lamp.77-encore-r.emitter`: placed along the back panel on the lamp location drawing (PDF 39); the General Illumination drawing (PDF 120) puts it 0.001 of the panel's width away; it stays observed, because only the manual shows it.
- `lamp.78-encore-e-last.emitter`: placed along the back panel on the lamp location drawing (PDF 39); the General Illumination drawing (PDF 120) puts it 0.000 of the panel's width away; it stays observed, because only the manual shows it.
- `gi.relay.emitter.35`: measured on the assembly view (PDF 84); it stays observed, because only the manual's one drawing shows it.
- `gi.relay.emitter.36`: measured on the assembly view (PDF 84); it stays observed, because only the manual's one drawing shows it.
- `gi.relay.emitter.37`: placed along the back panel on the lamp location drawing (PDF 39); the General Illumination drawing (PDF 120) puts it 0.002 of the panel's width away; it stays observed, because only the manual shows it.
- `gi.relay.emitter.38`: placed along the back panel on the lamp location drawing (PDF 39); the General Illumination drawing (PDF 120) puts it 0.000 of the panel's width away; it stays observed, because only the manual shows it.
- `gi.relay.emitter.39`: placed along the back panel on the lamp location drawing (PDF 39); the General Illumination drawing (PDF 120) puts it 0.000 of the panel's width away; it stays observed, because only the manual shows it.
- `gi.relay.emitter.40`: placed along the back panel on the lamp location drawing (PDF 39); the General Illumination drawing (PDF 120) puts it 0.000 of the panel's width away; it stays observed, because only the manual shows it.
- `gi.relay.emitter.41`: placed along the back panel on the lamp location drawing (PDF 39); the General Illumination drawing (PDF 120) puts it 0.000 of the panel's width away; it stays observed, because only the manual shows it.
- `gi.relay.emitter.42`: placed along the back panel on the lamp location drawing (PDF 39); the General Illumination drawing (PDF 120) puts it 0.000 of the panel's width away; it stays observed, because only the manual shows it.
- `gi.relay.emitter.43`: placed along the back panel on the lamp location drawing (PDF 39); the General Illumination drawing (PDF 120) puts it 0.000 of the panel's width away; it stays observed, because only the manual shows it.
- `gi.relay.emitter.44`: placed along the back panel on the lamp location drawing (PDF 39); the General Illumination drawing (PDF 120) puts it 0.001 of the panel's width away; it stays observed, because only the manual shows it.
- `gi.relay.emitter.45`: placed along the back panel on the lamp location drawing (PDF 39); the General Illumination drawing (PDF 120) puts it 0.003 of the panel's width away; it stays observed, because only the manual shows it.
- `gi.relay.emitter.46`: placed along the back panel on the lamp location drawing (PDF 39); the General Illumination drawing (PDF 120) puts it 0.002 of the panel's width away; it stays observed, because only the manual shows it.

## Promotion decision

partial: 61 placements are only observed. The manual's location maps, assembly view and wiring pages count as one drawing, so their agreement checks nothing, and neither the table nor the bare board shows these parts where their place can be checked. Resolution path: a sharp photograph of the underside of a production board with the trough and both lower flipper assemblies in view, for the trough switches and the end-of-stroke contacts; and photographs from above, from two sides, of the ramps' gates, the hotel, the two plates with bulbs, the reflectors, the figure and the back panel, fitted with tools/photo_cameras.py.
