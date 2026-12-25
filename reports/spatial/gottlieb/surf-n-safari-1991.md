# Surf 'n Safari (Gottlieb, 1991) spatial review

Status: observed. The machine record stays `partial`; the blockers below keep `spatial_placement` missing.

Coordinates are objects of the retained `Surf _n Safari (Gottlieb 1991).vpx` v1.0.0 by Kiwi (SHA-256 `50a4b943c1e825743c9683ba69eca144f367eb2326edf894071c5d59458d5650`), x/952 and y/2162 within `left=0 top=0 right=952 bottom=2162`. `evidence/excerpts/gottlieb.surf-n-safari.1991/vpx-table-objects.md` lists them, and `verify_retained_table` re-derives each from the retained extraction.

## Evidence decisions

- A placement is the table object the script binds to the address, or the bulb or dome the script's sprite covers.
- The photo register measures 126 parts on 13 photographs, of a bare board and of the machines of Pinside ads 59675 and 166195, and on the retained table's drawing of the bare playfield. A placement can be `validated` only if another picture, and the table object if it is at the part, agree within 0.0125 of the playfield, and the pictures' other controls surround the part or the terms for a point beyond them hold.
- 19 of these are placed at the measurement itself, because the table has no object at the part or a wrong one.
- A lamp's placement is its insert, not the bulb's socket under it.
- The G.I. bulbs: the playboard schematic feeds one string under the board, on wires 000 and 788, and on the photographed undersides the sockets at the 13 holes hang on that pair. So the relay's lamps at those holes follow from the machine, not from the table's grouping.
- The 14 lamps of the rear light board stand on the back panel, at y = 0.

## Photo register

| Picture | Controls | Largest residual | Largest left-out residual |
| --- | ---: | ---: | ---: |
| a-whole | 40 | 0.0033 | 0.0036 |
| b-top | 41 | 0.0034 | 0.0039 |
| b-top-front | 20 | 0.0028 | 0.0033 |
| b-top-rear | 13 | 0.0028 | 0.0039 |
| b-under-front | 8 | 0.0037 | 0.0094 |
| b-under-rear | 8 | 0.0019 | 0.0064 |
| drawing (the table's drawing) | - | - | - |
| f-under | 14 | 0.0025 | 0.0037 |
| top-lower | 39 | 0.0057 | 0.0079 |
| top-mid | 39 | 0.004 | 0.0045 |
| top-upper | 14 | 0.0018 | 0.0027 |
| under-lower | 15 | 0.0021 | 0.0032 |
| under-mid | 44 | 0.0027 | 0.0035 |
| under-upper | 16 | 0.0023 | 0.0038 |

| Part | x | y | Offsets (other pictures, table) | Surrounded |
| --- | ---: | ---: | --- | --- |
| `Bulb1` | 0.195 | 0.789 | 0.001, 0.0008 | yes |
| `Bulb10` | 0.055 | 0.535 | 0.0008, 0.0012, 0.0055, 0.0 | no |
| `Bulb11` | 0.866 | 0.524 | 0.001, 0.0019, 0.0024, 0.0022, 0.0011, 0.0001 | yes |
| `Bulb12` | 0.859 | 0.477 | 0.0009, 0.0012 | yes |
| `Bulb13` | 0.865 | 0.373 | 0.0022, 0.0015, 0.0015, 0.0013, 0.0003 | yes |
| `Bulb14` | 0.668 | 0.292 | 0.0004, 0.0005 | yes |
| `Bulb2` | 0.108 | 0.767 | 0.0015, 0.002 | yes |
| `Bulb3` | 0.712 | 0.788 | 0.0006, 0.0021 | yes |
| `Bulb4` | 0.798 | 0.767 | 0.0011, 0.0019 | yes |
| `Bulb5` | 0.212 | 0.733 | 0.0005, 0.0005 | yes |
| `Bulb6` | 0.174 | 0.708 | 0.0011, 0.0007, 0.0011, 0.0014, 0.0003 | yes |
| `Bulb7` | 0.693 | 0.732 | 0.0006, 0.0007 | yes |
| `Bulb8` | 0.733 | 0.708 | 0.0008, 0.0002, 0.001, 0.0003, 0.0003 | yes |
| `Bumper1` | 0.375 | 0.222 | 0.0005, 0.0007 | yes |
| `Bumper2` | 0.615 | 0.232 | 0.0017, 0.0023 | yes |
| `Bumper3` | 0.474 | 0.32 | 0.0008, 0.0017 | yes |
| `DxEmKickerT1` | 0.683 | 0.703 | 0.0013, 0.0099 | yes |
| `LeftFlipper` | 0.287 | 0.813 | 0.0014, 0.0012 | no |
| `Psw32` | 0.255 | 0.374 | 0.0009, 0.003 | yes |
| `RightFlipper` | 0.621 | 0.813 | 0.001, 0.001 | no |
| `SxEmKickerT1` | 0.224 | 0.703 | 0.0006, 0.0118 | yes |
| `bank-centre` | 0.484 | 0.377 | 0.0011, 0.0027 | yes |
| `bank-right` | 0.764 | 0.475 | 0.002, 0.0021, 0.003 | yes |
| `coil-bay` | 0.617 | 0.939 | 0.004, 0.0051 | no |
| `f151` | 0.854 | 0.499 | 0.0007, 0.0007, 0.0019, 0.0018, 0.0019, 0.0002 | yes |
| `flash-rear` | 0.502 | 0.258 | 0.0081 | yes |
| `flash-side` | 0.47 | 0.273 | 0.0061 | yes |
| `kicker-left` | 0.225 | 0.703 | 0.0005, 0.0013, 0.0009, 0.0013 | yes |
| `kicker-right` | 0.683 | 0.703 | 0.0003, 0.0, 0.0012, 0.0004 | yes |
| `l0` | 0.453 | 0.821 | 0.001, 0.0008, 0.0002, 0.0002 | yes |
| `l1` | 0.454 | 0.784 | 0.0009, 0.0009 | yes |
| `l10` | 0.148 | 0.607 | 0.005, 0.0005, 0.002, 0.0013 | yes |
| `l100` | 0.512 | 0.662 | 0.0002, 0.0003 | yes |
| `l101` | 0.515 | 0.639 | 0.0012, 0.0007 | yes |
| `l102` | 0.519 | 0.616 | 0.0015, 0.0009 | yes |
| `l103` | 0.52 | 0.593 | 0.0006, 0.0005 | yes |
| `l104` | 0.522 | 0.57 | 0.0005, 0.0014 | yes |
| `l105` | 0.526 | 0.542 | 0.0011, 0.0016 | yes |
| `l106` | 0.528 | 0.524 | 0.0037, 0.0018 | yes |
| `l11` | 0.188 | 0.629 | 0.0037, 0.0014, 0.0014, 0.0004 | yes |
| `l110` | 0.564 | 0.668 | 0.0009, 0.0007 | yes |
| `l111` | 0.573 | 0.645 | 0.0014, 0.001 | yes |
| `l112` | 0.581 | 0.622 | 0.0014, 0.0001 | yes |
| `l113` | 0.589 | 0.599 | 0.0016, 0.0003 | yes |
| `l114` | 0.596 | 0.576 | 0.0002, 0.0016 | yes |
| `l115` | 0.605 | 0.549 | 0.002, 0.0023 | yes |
| `l116` | 0.611 | 0.53 | 0.0038, 0.0031 | yes |
| `l12` | 0.227 | 0.651 | 0.0004, 0.0012 | yes |
| `l122` | 0.226 | 0.174 | 0.0018, 0.0012, 0.0011 | yes |
| `l125` | 0.493 | 0.26 | 0.0004, 0.0008 | yes |
| `l13` | 0.71 | 0.564 | 0.0052, 0.005 | yes |
| `l14` | 0.737 | 0.581 | 0.0036, 0.0027 | yes |
| `l15` | 0.787 | 0.586 | 0.0041, 0.004, 0.0025, 0.0048 | yes |
| `l16` | 0.685 | 0.647 | 0.0024, 0.0011 | yes |
| `l17` | 0.724 | 0.616 | 0.001, 0.0009 | yes |
| `l2` | 0.401 | 0.744 | 0.0006, 0.0011 | yes |
| `l20` | 0.145 | 0.519 | 0.0008, 0.0 | yes |
| `l21` | 0.184 | 0.549 | 0.0004, 0.0004 | yes |
| `l22` | 0.222 | 0.578 | 0.002, 0.0019 | yes |
| `l23` | 0.195 | 0.428 | 0.0013, 0.0014, 0.0024, 0.0015 | yes |
| `l24` | 0.244 | 0.495 | 0.0014, 0.0011 | yes |
| `l25` | 0.3 | 0.436 | 0.0027, 0.0024 | yes |
| `l26` | 0.406 | 0.452 | 0.0008, 0.0002 | yes |
| `l27` | 0.492 | 0.454 | 0.0055, 0.0041 | yes |
| `l3` | 0.506 | 0.743 | 0.0015, 0.0007 | yes |
| `l30` | 0.734 | 0.358 | 0.0013, 0.0012 | yes |
| `l31` | 0.687 | 0.425 | 0.0009, 0.0009 | yes |
| `l32` | 0.312 | 0.352 | 0.0018, 0.0013 | yes |
| `l33` | 0.212 | 0.751 | 0.0007, 0.0008 | yes |
| `l34` | 0.642 | 0.447 | 0.0052, 0.0045 | yes |
| `l35` | 0.642 | 0.475 | 0.0053, 0.0049 | yes |
| `l36` | 0.641 | 0.502 | 0.0048, 0.0039 | yes |
| `l37` | 0.709 | 0.394 | 0.0001, 0.0018 | yes |
| `l4` | 0.693 | 0.751 | 0.0004, 0.0007 | yes |
| `l40` | 0.263 | 0.25 | 0.0006, 0.0015 | yes |
| `l41` | 0.247 | 0.215 | 0.0008, 0.0015 | yes |
| `l5` | 0.05 | 0.759 | 0.0044, 0.0048, 0.0023, 0.0024 | no |
| `l6` | 0.855 | 0.759 | 0.0007, 0.0019, 0.001, 0.0004 | no |
| `l67` | 0.294 | 0.313 | 0.001, 0.0009 | yes |
| `l7` | 0.221 | 0.462 | 0.0011, 0.0004 | yes |
| `l70` | 0.343 | 0.667 | 0.0003, 0.0002 | yes |
| `l71` | 0.334 | 0.645 | 0.001, 0.0009 | yes |
| `l72` | 0.325 | 0.622 | 0.0015, 0.0002 | yes |
| `l73` | 0.317 | 0.599 | 0.0019, 0.0004 | yes |
| `l74` | 0.311 | 0.577 | 0.0004, 0.0021 | yes |
| `l75` | 0.301 | 0.549 | 0.0014, 0.0018 | yes |
| `l76` | 0.295 | 0.531 | 0.0045, 0.0016 | yes |
| `l80` | 0.394 | 0.662 | 0.0004, 0.0002 | yes |
| `l81` | 0.391 | 0.639 | 0.0006, 0.0004 | yes |
| `l82` | 0.388 | 0.617 | 0.0007, 0.0005 | yes |
| `l83` | 0.385 | 0.593 | 0.0011, 0.0002 | yes |
| `l84` | 0.382 | 0.569 | 0.0014, 0.0009 | yes |
| `l85` | 0.38 | 0.542 | 0.001, 0.0015 | yes |
| `l86` | 0.379 | 0.524 | 0.004, 0.0017 | yes |
| `l90` | 0.453 | 0.66 | 0.0007, 0.0007 | yes |
| `l91` | 0.453 | 0.637 | 0.0012, 0.0009 | yes |
| `l92` | 0.453 | 0.614 | 0.0011, 0.0005 | yes |
| `l93` | 0.453 | 0.59 | 0.0006, 0.0001 | yes |
| `l94` | 0.453 | 0.567 | 0.0008, 0.001 | yes |
| `l95` | 0.453 | 0.538 | 0.0023, 0.0015 | yes |
| `l96` | 0.453 | 0.52 | 0.0041, 0.0006 | yes |
| `outhole-switch` | 0.427 | 0.956 | 0.0026 | no |
| `release-opening` | 0.857 | 0.934 | 0.0032, 0.0032 | no |
| `sling-left-front` | 0.242 | 0.723 | 0.0007, 0.0007, 0.0013, 0.0009 | yes |
| `sling-left-rear` | 0.2 | 0.675 | 0.0006, 0.0017, 0.0008, 0.0011 | yes |
| `sling-right-front` | 0.665 | 0.723 | 0.0002, 0.0007, 0.0005, 0.0005 | yes |
| `sling-right-rear` | 0.707 | 0.675 | 0.0013, 0.0005, 0.0014, 0.0003 | yes |
| `slot-31` | 0.588 | 0.048 | 0.0016, 0.0014, 0.0034, 0.002, 0.003 | yes |
| `sw16` | 0.419 | 0.377 | 0.0021, 0.0037 | yes |
| `sw17` | 0.755 | 0.45 | 0.0018, 0.0062 | yes |
| `sw21` | 0.5 | 0.087 | 0.002, 0.0016, 0.0008 | yes |
| `sw23` | 0.057 | 0.716 | 0.0036, 0.0044, 0.0035, 0.0015, 0.005, 0.0016, 0.0118 | yes |
| `sw24` | 0.854 | 0.716 | 0.0008, 0.0009, 0.0008, 0.0027, 0.0019 | yes |
| `sw26` | 0.48 | 0.38 | 0.0014, 0.0025 | yes |
| `sw27` | 0.755 | 0.477 | 0.0027, 0.0061 | yes |
| `sw30` | 0.945 | 0.863 | 0.0037, 0.0013, 0.0067 | no |
| `sw33` | 0.125 | 0.716 | 0.0011, 0.0021, 0.0006, 0.0005, 0.0014 | yes |
| `sw34` | 0.785 | 0.716 | 0.0031, 0.004, 0.0033, 0.0006, 0.0054 | yes |
| `sw35` | 0.081 | 0.465 | 0.0017, 0.0036, 0.0003 | yes |
| `sw36` | 0.54 | 0.383 | 0.0008, 0.0029 | yes |
| `sw37` | 0.755 | 0.503 | 0.0033, 0.0004, 0.0054 | yes |
| `tall-left` | 0.051 | 0.521 | 0.0068, 0.0018 | no |
| `tall-right` | 0.096 | 0.518 | 0.001 | no |
| `target-15` | 0.086 | 0.57 | 0.011 | yes |
| `target-22` | 0.822 | 0.543 | 0.0044 | yes |
| `trough-switch` | 0.661 | 0.884 | 0.003, 0.0048 | no |

## Parts beyond the controls

These parts lie outside the controls of the two photographs that settle them. For each photograph: how far outside, then the largest error of controls held out over at least twice that distance.

| Part | Photograph | Beyond | Held out | Over | Worst error | Difference between the two |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| `Bulb10` | a-whole | 0.0027 | 2 | 0.0307 | 0.0027 | 0.0015 |
| `Bulb10` | b-top | 0.0035 | 2 | 0.0307 | 0.0026 | 0.0015 |
| `coil-bay` | top-lower | 0.1258 | 12 | 0.3043 | 0.0087 | 0.004 |
| `coil-bay` | b-top-front | 0.0689 | 9 | 0.1473 | 0.0033 | 0.004 |
| `l5` | a-whole | 0.0324 | 4 | 0.0863 | 0.0044 | 0.0006 |
| `l5` | b-top | 0.0324 | 4 | 0.0863 | 0.0043 | 0.0006 |
| `l6` | a-whole | 0.011 | 2 | 0.0594 | 0.0028 | 0.0013 |
| `l6` | b-top | 0.0113 | 2 | 0.0594 | 0.0022 | 0.0013 |
| `outhole-switch` | b-top-front | 0.0663 | 10 | 0.1329 | 0.0039 | 0.0026 |
| `outhole-switch` | f-under | 0.1282 | 3 | 0.269 | 0.0036 | 0.0026 |
| `release-opening` | top-lower | 0.1727 | 29 | 0.3722 | 0.0099 | 0.0032 |
| `release-opening` | b-top | 0.1217 | 12 | 0.2545 | 0.0044 | 0.0032 |
| `sw30` | a-whole | 0.1226 | 15 | 0.267 | 0.0052 | 0.0013 |
| `sw30` | b-top | 0.1226 | 15 | 0.2504 | 0.0042 | 0.0013 |
| `trough-switch` | under-lower | 0.0787 | 7 | 0.3502 | 0.0056 | 0.003 |
| `trough-switch` | f-under | 0.0632 | 2 | 0.2181 | 0.0017 | 0.003 |

## Projections

- Solenoid 23: Placed at the centre of the 250K insert that its bulb lights from beside it.
- Lamp 0, 1, 2, 3, 4, 5, 6, 7, 10, 11, 12, 13, 14, 15, 16, 17, 20, 21, 22, 23, 24, 25, 26, 27, 30, 31, 32, 33, 34, 35, 36, 37, 40, 41, 67, 70, 71, 72, 73, 74, 75, 76, 80, 81, 82, 83, 84, 85, 86, 90, 91, 92, 93, 94, 95, 96, 100, 101, 102, 103, 104, 105, 106, 110, 111, 112, 113, 114, 115, 116: The point is the centre of the insert its light l<n> covers, or the round end of a long insert that two lamps share, not the bulb's socket below it.

## Visual references, not placed

- Lamp 44: sprite `f44` at (0.082071, 0.378247). Glow sprite over a ramp sign, not a bulb.
- Lamp 45: sprite `f45` at (0.123873, 0.374019). Glow sprite over a ramp sign, not a bulb.
- Lamp 46: sprite `f46` at (0.168476, 0.369029). Glow sprite over a ramp sign, not a bulb.
- Lamp 47: sprite `f47` at (0.211667, 0.363741). Glow sprite over a ramp sign, not a bulb.
- Lamp 52: sprite `f52` at (0.712563, 0.289707). Glow sprite over a ramp sign, not a bulb.
- Lamp 53: sprite `f53` at (0.75342, 0.294686). Glow sprite over a ramp sign, not a bulb.
- Lamp 54: sprite `f54` at (0.796583, 0.300235). Glow sprite over a ramp sign, not a bulb.
- Lamp 55: sprite `f55` at (0.838382, 0.304708). Glow sprite over a ramp sign, not a bulb.

## Counts

- Placements: 164 (observed 39, validated 125)
- Located addresses: 129
- Addresses without a spatial record: 44, 45, 46, 47, 52, 53, 54, 55
- Controlled `cabinet_or_service` records: 31
- Controlled `unused` records: 67
- Controlled `virtual` records: 5

## Excluded table objects

- The second lights Bulb1a-Bulb14a and f151a and the sprites fgit<n>, fur1a, fur2a, f42, f43, f50, f51, f56, f57, f66 and f171-f199, which the script draws beside the placed bulb or dome
- The lights Bulb12T17, Bulb12T27 and Bulb11T37, G.I. light seen through a dropped target
- Kicker KickerW, the bowl's hole, which writes no switch

## Blockers

- Switches 50, 51 and 52 (the ramp and whirlpool optos): no retained source measures them. The placements are the table's triggers. One owner's photograph shows a window at the ramp's left bend, but with the ramp loose. Resolution path: the manual's switch location drawing, which any owner of the printed manual can scan, or square photographs of the ramp's and bowl's opto windows on an assembled machine.
- Lamps 44-47 and 52-55 (the bulbs over the two ramp signs) are not placed: the retained table has only glow sprites for them. Resolution path: the manual's lamp location drawing, or cameras fitted to several photographs of the assembled machine.
- The parts that stand on the ramp, the bowl and the back panel (the seven domes, the two bulbs of 16, the lamps 42, 43, 50 and 51 that light the signs, the plunge lamps, the crocodile's nose and the light strip) are not on the bare board the register measures, and rest on one table. Resolution path: the manual's lamp and coil location drawings, or cameras fitted to several photographs of the assembled machine.
- The spinner 20 stands above the board on its lane's wires, and three G.I. bulbs under the board (at the Souvenirs target and under the Pipeline hole) reach away from their measured feet. Resolution path: the manual's location drawings, or a second machine's underside photographed square on, with the Pipeline up-kicker removed.

## Promotion decision

Refused: `coverage.missing` is `["spatial_placement"]`. Every address is named and every one without a part is accounted for; the wiring, the G.I. strings and the whirlpool's one beam are settled. What is missing is a second source for the parts that stand above the board, and any for the eight bulbs over the ramp signs.
