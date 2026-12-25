# Dr. Dude production spatial evidence

Status: **partial**. Table coordinates are normalized as `(x-left)/(right-left)` and `(y-top)/(bottom-top)` with the repository's `spatial._round_point`; measured ones are rounded to three decimals. The axes run from left to right and rear to apron.

Retained table SHA-256: `2d0e176a9783022357ffa69b5cd1fbd935757e411a735e273c19f878a209adf9`; script: `44f0924de1c33320134185cff9fa7cd09515497221b9ba0b805a4713c318a1eb`; extraction manifest: `45d291221118f56a09325ba8b857eabf6e46a2b999b14d774bf5c1ed008cc0b7` (2,162 files). The world-space OBJ export has SHA-256 `2d5cddbe375813b3664974f70584ea82f9c06c05f595db39eda08f50245bd26a`. The JSON report lists each selected object, its raw center and the coordinate method.

## Measured placements

The photo register (`tools/seeds/bally/dr-dude-and-his-excellent-ray-1990-photo-register.json`) measures 87 placements, and two assembly drawings tied to it give six more. The frame is the picture of the playfield that the table lies on. Openings which that picture does not draw are measured on a flat scan of a bare production board. Every place is compared with other images, each fitted by a homography to openings and inserts that the picture shows too. Controls within .02 of a measured part are left out of the fits that measure and check it. The limit is .02.

| Page | Board | Controls | Largest residual | Largest leave-one-out error |
| --- | --- | ---: | ---: | ---: |
| bare underside | third board | 50 | 0.0043 | 0.0047 |
| board scan | first board | 81 | 0.0044 | 0.0045 |
| fifth board top | fifth board | 69 | 0.0062 | 0.0079 |
| fourth board underside | fourth board | 41 | 0.0058 | 0.0067 |
| labelled underside | second board | 20 | 0.0039 | 0.0047 |
| stripped top | second board | 60 | 0.0036 | 0.0041 |
| third board top | third board | 62 | 0.0055 | 0.0065 |
| first wired underside | sixth board | 10 | 0.0027 | 0.0065 |
| second wired underside | sixth board | 10 | 0.0036 | 0.0142 |
| third wired underside | seventh board | 9 | 0.0044 | 0.0091 |

The wired undersides show only the front of the board, so their controls are the front ends of three rollover slots and seven landmarks: the two steps in the board's outline, a cable hole and the bolt holes of the two front braces. The landmarks are measured first, on the scan of a bare board and on the bare underside, by the rule for points beyond the controls. The first and the second wired underside show one machine at two times, the third another machine.

A table coordinate stays when it lies within .02 of the measurement; otherwise the measurement is recorded. The offset from the table is empty where the table has no object for the part.

| Placement | x | y | Measured on | Seen on | Largest offset | Offset from the table |
| --- | ---: | ---: | --- | --- | ---: | ---: |
| `coil.big-shot.placement-1` | 0.616052 | 0.354975 | board scan | labelled underside, bare underside, fourth board underside | 0.0024 | 0.016 |
| `coil.l-popper.placement-1` | 0.105599 | 0.183892 | picture | board scan, bare underside, fourth board underside | 0.0067 | 0.0017 |
| `coil.left-sling.placement-1` | 0.208995 | 0.730488 | picture | board scan, bare underside, fourth board underside | 0.0029 | 0.0176 |
| `coil.magnet.placement-1` | 0.094767 | 0.548189 | picture | board scan, stripped top, third board top, bare underside, fourth board underside | 0.0037 | 0.0012 |
| `coil.out-hole.placement-1` | 0.536 | 0.938 | first wired underside | second wired underside, third wired underside | 0.0047 | 0.0577 |
| `coil.r-drop.placement-1` | 0.829906 | 0.529059 | board scan | fourth board underside | 0.0018 | 0.0089 |
| `coil.r-popper.placement-1` | 0.798673 | 0.311636 | picture | board scan, labelled underside, bare underside, fourth board underside | 0.0039 | 0.0018 |
| `coil.right-sling.placement-1` | 0.691053 | 0.730165 | picture | board scan, bare underside, fourth board underside | 0.0003 | 0.0128 |
| `coil.trough.placement-1` | 0.871943 | 0.85374 | board scan | bare underside, third board top | 0.0043 | 0.0037 |
| `flasher.drop-targets.placement-1` | 0.876 | 0.47 | picture | board scan, stripped top, fifth board top, labelled underside, bare underside, fourth board underside | 0.0064 |  |
| `flasher.heart-of-rock-n-roll.placement-1` | 0.327 | 0.359 | board scan | stripped top, fifth board top, third board top, labelled underside, bare underside, fourth board underside | 0.0033 |  |
| `flasher.magnetic-personality.placement-1` | 0.047 | 0.576 | picture | board scan, stripped top, fifth board top, third board top, bare underside | 0.0037 |  |
| `gi.playfield.placement-1` | 0.207373 | 0.807173 | picture | board scan, fifth board top, bare underside, fourth board underside | 0.0034 | 0.0016 |
| `gi.playfield.placement-10` | 0.038401 | 0.557517 | picture | board scan, stripped top, fifth board top, third board top, bare underside | 0.0047 | 0.0007 |
| `gi.playfield.placement-11` | 0.866374 | 0.506733 | picture | board scan, stripped top, fifth board top, third board top, labelled underside, bare underside, fourth board underside | 0.0033 | 0.0005 |
| `gi.playfield.placement-12` | 0.870902 | 0.541927 | picture | board scan, stripped top, fifth board top, third board top, labelled underside, bare underside, fourth board underside | 0.0039 | 0.0009 |
| `gi.playfield.placement-13` | 0.874461 | 0.576681 | picture | board scan, stripped top, fifth board top, third board top, bare underside, fourth board underside | 0.0026 | 0.0006 |
| `gi.playfield.placement-14` | 0.875108 | 0.627272 | picture | board scan, stripped top, fifth board top, third board top, bare underside | 0.0035 | 0.0017 |
| `gi.playfield.placement-15` | 0.043071 | 0.440785 | picture | board scan, stripped top, fifth board top, third board top, labelled underside, bare underside | 0.0045 | 0.0002 |
| `gi.playfield.placement-16` | 0.167788 | 0.373419 | picture | board scan, stripped top, fifth board top, third board top, labelled underside, bare underside, fourth board underside | 0.0027 | 0.0006 |
| `gi.playfield.placement-17` | 0.14098 | 0.325426 | picture | board scan, stripped top, fifth board top, third board top, labelled underside, bare underside, fourth board underside | 0.0026 | 0.0006 |
| `gi.playfield.placement-18` | 0.321349 | 0.377875 | picture | board scan, stripped top, fifth board top, third board top, labelled underside, bare underside, fourth board underside | 0.0027 | 0.0011 |
| `gi.playfield.placement-19` | 0.80521 | 0.370379 | picture | board scan, stripped top, fifth board top, third board top, labelled underside, bare underside, fourth board underside | 0.0035 | 0.0019 |
| `gi.playfield.placement-2` | 0.146463 | 0.78812 | picture | board scan, stripped top, fifth board top, third board top, bare underside, fourth board underside | 0.0032 | 0.0006 |
| `gi.playfield.placement-20` | 0.59172 | 0.36933 | board scan | labelled underside, bare underside, fourth board underside | 0.0023 | 0.0013 |
| `gi.playfield.placement-21` | 0.576083 | 0.344881 | board scan | labelled underside, bare underside, fourth board underside | 0.0021 | 0.0019 |
| `gi.playfield.placement-22` | 0.559808 | 0.3213 | board scan | labelled underside, bare underside, fourth board underside | 0.0033 | 0.0032 |
| `gi.playfield.placement-23` | 0.545447 | 0.297141 | board scan | labelled underside, bare underside, fourth board underside | 0.0026 | 0.0018 |
| `gi.playfield.placement-24` | 0.528853 | 0.272981 | board scan | labelled underside, bare underside, fourth board underside | 0.0027 | 0.0021 |
| `gi.playfield.placement-25` | 0.039006 | 0.212173 | picture | board scan, stripped top, fifth board top, third board top, labelled underside, bare underside | 0.0042 | 0.001 |
| `gi.playfield.placement-26` | 0.140556 | 0.213202 | picture | board scan, stripped top, fifth board top, third board top, labelled underside, bare underside, fourth board underside | 0.0024 | 0.0005 |
| `gi.playfield.placement-27` | 0.194736 | 0.085766 | picture | board scan, stripped top, fifth board top, bare underside | 0.004 | 0.0004 |
| `gi.playfield.placement-28` | 0.078435 | 0.122158 | picture | board scan, stripped top, fifth board top, bare underside, fourth board underside | 0.0063 | 0.0006 |
| `gi.playfield.placement-29` | 0.915301 | 0.086031 | picture | board scan, fifth board top, bare underside | 0.0054 | 0.0003 |
| `gi.playfield.placement-3` | 0.215268 | 0.751036 | picture | board scan, stripped top, fifth board top, third board top, bare underside, fourth board underside | 0.0031 | 0.0011 |
| `gi.playfield.placement-30` | 0.952461 | 0.148142 | picture | board scan, stripped top, fifth board top, third board top, bare underside | 0.0079 | 0.0006 |
| `gi.playfield.placement-31` | 0.889457 | 0.284193 | picture | board scan, stripped top, fifth board top, labelled underside, bare underside, fourth board underside | 0.0052 | 0.0006 |
| `gi.playfield.placement-32` | 0.881011 | 0.438893 | picture | board scan, stripped top, fifth board top, third board top, labelled underside, bare underside, fourth board underside | 0.0038 | 0.0001 |
| `gi.playfield.placement-33` | 0.236 | 0.139 | board scan | bare underside | 0.0014 |  |
| `gi.playfield.placement-34` | 0.46 | 0.161 | board scan | bare underside | 0.0016 |  |
| `gi.playfield.placement-35` | 0.308 | 0.234 | board scan | labelled underside, bare underside, fourth board underside | 0.0036 |  |
| `gi.playfield.placement-4` | 0.192577 | 0.716139 | picture | board scan, stripped top, fifth board top, third board top, bare underside, fourth board underside | 0.0024 | 0.0006 |
| `gi.playfield.placement-5` | 0.693997 | 0.807299 | picture | board scan, stripped top, fifth board top, third board top, bare underside, fourth board underside | 0.0041 | 0.0003 |
| `gi.playfield.placement-6` | 0.753973 | 0.788183 | picture | board scan, stripped top, fifth board top, third board top, bare underside, fourth board underside | 0.0032 | 0.0022 |
| `gi.playfield.placement-7` | 0.688174 | 0.750838 | picture | board scan, stripped top, fifth board top, third board top, bare underside, fourth board underside | 0.0015 | 0.0002 |
| `gi.playfield.placement-8` | 0.710372 | 0.716524 | picture | board scan, stripped top, fifth board top, third board top, bare underside, fourth board underside | 0.0007 | 0.0006 |
| `gi.playfield.placement-9` | 0.086922 | 0.618446 | picture | board scan, stripped top, fifth board top, third board top, bare underside, fourth board underside | 0.0029 | 0.0006 |
| `lamp.13.placement-1` | 0.162963 | 0.464603 | picture | board scan, stripped top, fifth board top, third board top | 0.004 | 0.0004 |
| `lamp.14.placement-1` | 0.13608 | 0.422164 | picture | board scan, stripped top, fifth board top, third board top | 0.0053 | 0.0002 |
| `lamp.16.placement-1` | 0.061799 | 0.285818 | picture | board scan, stripped top, fifth board top, third board top | 0.0018 | 0.0003 |
| `lamp.22.placement-1` | 0.584586 | 0.728726 | picture | board scan, stripped top, fifth board top, third board top | 0.0011 | 0.0006 |
| `lamp.23.placement-1` | 0.60839 | 0.697839 | picture | board scan, stripped top, fifth board top, third board top | 0.0014 | 0.0004 |
| `lamp.24.placement-1` | 0.632166 | 0.66675 | picture | board scan, stripped top, fifth board top, third board top | 0.0013 | 0.0003 |
| `lamp.25.placement-1` | 0.51772 | 0.392326 | picture | board scan, stripped top, fifth board top, third board top | 0.0017 | 0.0018 |
| `lamp.26.placement-1` | 0.500837 | 0.36821 | picture | board scan, fifth board top, third board top | 0.0011 | 0.0003 |
| `lamp.27.placement-1` | 0.485099 | 0.344379 | picture | board scan, fifth board top, third board top | 0.0011 | 0.0004 |
| `lamp.28.placement-1` | 0.469407 | 0.320379 | picture | board scan, fifth board top, third board top | 0.0008 | 0.0006 |
| `lamp.29.placement-1` | 0.452812 | 0.296485 | picture | board scan, fifth board top, third board top | 0.0007 | 0.0009 |
| `lamp.30.placement-1` | 0.437643 | 0.272306 | picture | board scan, stripped top, fifth board top, third board top | 0.0009 | 0.0005 |
| `lamp.32.placement-1` | 0.285282 | 0.673686 | picture | board scan, stripped top, fifth board top, third board top | 0.0019 | 0.0004 |
| `lamp.39.placement-1` | 0.323199 | 0.73399 | picture | board scan, stripped top, fifth board top, third board top | 0.0018 | 0.0002 |
| `lamp.40.placement-1` | 0.054271 | 0.688623 | picture | board scan, stripped top, fifth board top, third board top | 0.0014 | 0.0005 |
| `lamp.40.placement-2` | 0.847439 | 0.68961 | picture | board scan, fifth board top, third board top | 0.0022 | 0.0008 |
| `lamp.41.placement-1` | 0.776637 | 0.50276 | picture | board scan, stripped top, fifth board top, third board top | 0.0018 | 0.0007 |
| `lamp.44.placement-1` | 0.7202 | 0.574973 | picture | board scan, stripped top, fifth board top, third board top | 0.0011 | 0.0015 |
| `lamp.45.placement-1` | 0.787091 | 0.585267 | picture | board scan, stripped top, fifth board top, third board top | 0.0016 | 0.0003 |
| `lamp.46.placement-1` | 0.402993 | 0.488925 | picture | board scan, stripped top, fifth board top, third board top | 0.0016 | 0.0001 |
| `lamp.47.placement-1` | 0.391336 | 0.458643 | picture | board scan, stripped top, fifth board top, third board top | 0.0029 | 0.0005 |
| `lamp.48.placement-1` | 0.379184 | 0.428479 | picture | board scan, stripped top, fifth board top, third board top | 0.0008 | 0.0005 |
| `lamp.59.placement-1` | 0.314632 | 0.52149 | picture | board scan, stripped top, fifth board top, third board top | 0.0015 | 0.0006 |
| `lamp.6.placement-1` | 0.808836 | 0.439381 | picture | board scan, stripped top, fifth board top, third board top | 0.0026 | 0.0009 |
| `lamp.7.placement-1` | 0.84163 | 0.406138 | picture | board scan, stripped top, fifth board top, third board top | 0.006 | 0.0006 |
| `switch.l-popper.placement-1` | 0.105599 | 0.183892 | picture | board scan, bare underside, fourth board underside | 0.0067 | 0.0017 |
| `switch.left-inlane.placement-1` | 0.14115 | 0.731005 | picture | board scan, bare underside, fourth board underside | 0.0033 | 0.002 |
| `switch.left-outlane.placement-1` | 0.056985 | 0.737434 | picture | board scan, bare underside | 0.0026 | 0.0024 |
| `switch.left-sling.placement-1` | 0.214 | 0.705 | picture | board scan, stripped top, fifth board top, third board top, bare underside, fourth board underside | 0.0049 |  |
| `switch.left-sling.placement-2` | 0.247 | 0.746 | picture | board scan, stripped top, fifth board top, third board top, bare underside, fourth board underside | 0.0024 |  |
| `switch.mid-bot10.placement-1` | 0.384983 | 0.359063 | picture | board scan, stripped top, fifth board top, third board top, labelled underside, bare underside, fourth board underside | 0.0031 | 0.005 |
| `switch.mid-mid10.placement-1` | 0.32697 | 0.312661 | picture | board scan, stripped top, fifth board top, third board top, labelled underside, bare underside, fourth board underside | 0.0022 | 0.0033 |
| `switch.mid-top10.placement-1` | 0.230755 | 0.28667 | picture | board scan, stripped top, fifth board top, third board top, labelled underside, bare underside, fourth board underside | 0.0025 | 0.0043 |
| `switch.out-hole.placement-1` | 0.536 | 0.938 | first wired underside | second wired underside, third wired underside | 0.0047 | 0.0577 |
| `switch.r-popper.placement-1` | 0.798673 | 0.311636 | picture | board scan, labelled underside, bare underside, fourth board underside | 0.0039 | 0.0018 |
| `switch.r-trough.placement-1` | 0.871943 | 0.85374 | first wired underside | second wired underside | 0.0018 | 0.0073 |
| `switch.right-inlane.placement-1` | 0.762294 | 0.731958 | picture | board scan, fourth board underside | 0.0011 | 0.005 |
| `switch.right-sling.placement-1` | 0.687 | 0.705 | picture | board scan, stripped top, fifth board top, third board top, bare underside, fourth board underside | 0.0018 |  |
| `switch.right-sling.placement-2` | 0.656 | 0.746 | picture | board scan, stripped top, fifth board top, third board top, bare underside, fourth board underside | 0.0023 |  |
| `switch.top-left10.placement-1` | 0.164746 | 0.199762 | picture | board scan, stripped top, fifth board top, third board top, bare underside, fourth board underside | 0.0025 | 0.0028 |

### Placements outside the controls

These places lie outside the controls of every photograph. Each is accepted because photographs of two boards agree and because controls held out over at least twice the distance come out within the limit. Of the pairs of photographs that meet the terms, the one with the smallest held-out error is recorded.

- `coil.trough.placement-1`: 0.1302 outside the controls on the bare underside (controls held out as far as 0.2814 from the rest come out within 0.0039) and 0.1205 outside the controls on the scan of a bare board (controls held out as far as 0.2505 from the rest come out within 0.0043), where photographs of two boards differ by 0.0043.
- `gi.playfield.placement-10`: 0.0083 outside the controls on the scan of a bare board (controls held out as far as 0.0671 from the rest come out within 0.0017) and 0.0087 outside the controls on the third board top (controls held out as far as 0.0539 from the rest come out within 0.0012), where photographs of two boards differ by 0.0018.
- `gi.playfield.placement-14`: 0.0097 outside the controls on the scan of a bare board (controls held out as far as 0.022 from the rest come out within 0.0019) and 0.0123 outside the controls on the third board top (controls held out as far as 0.0408 from the rest come out within 0.0008), where photographs of two boards differ by 0.0023.
- `gi.playfield.placement-2`: 0.0105 outside the controls on the scan of a bare board (controls held out as far as 0.0384 from the rest come out within 0.0011) and 0.0364 outside the controls on the third board top (controls held out as far as 0.0761 from the rest come out within 0.0019), where photographs of two boards differ by 0.0025.
- `gi.playfield.placement-25`: 0.0942 outside the controls on the labelled underside (controls held out as far as 0.2389 from the rest come out within 0.0022) and 0.0704 outside the controls on the third board top (controls held out as far as 0.1589 from the rest come out within 0.0019), where photographs of two boards differ by 0.0007.
- `gi.playfield.placement-29`: 0.0601 outside the controls on the bare underside (controls held out as far as 0.15 from the rest come out within 0.0016) and 0.0588 outside the controls on the scan of a bare board (controls held out as far as 0.15 from the rest come out within 0.0011), where photographs of two boards differ by 0.0018.
- `gi.playfield.placement-30`: 0.0433 outside the controls on the bare underside (controls held out as far as 0.1972 from the rest come out within 0.002) and 0.0427 outside the controls on the scan of a bare board (controls held out as far as 0.2541 from the rest come out within 0.0029), where photographs of two boards differ by 0.001.
- `gi.playfield.placement-6`: 0.0149 outside the controls on the scan of a bare board (controls held out as far as 0.0663 from the rest come out within 0.0022) and 0.0238 outside the controls on the third board top (controls held out as far as 0.0663 from the rest come out within 0.0035), where photographs of two boards differ by 0.0022.
- `switch.left-outlane.placement-1`: 0.0608 outside the controls on the bare underside (controls held out as far as 0.1268 from the rest come out within 0.0066) and 0.0304 outside the controls on the scan of a bare board (controls held out as far as 0.0705 from the rest come out within 0.0012), where photographs of two boards differ by 0.0022.

### Landmarks

| Landmark | x | y | Measured on | Seen on | Largest offset | Outside the controls | Held-out error |
| --- | ---: | ---: | --- | --- | ---: | ---: | ---: |
| cable hole | 0.801 | 0.94 | board scan | bare underside | 0.0052 | 0.162 | 0.012 |
| left brace front bolt | 0.103 | 0.952 | board scan | bare underside | 0.0128 | 0.176 | 0.0078 |
| left brace rear bolt | 0.101 | 0.923 | board scan | bare underside | 0.0106 | 0.1453 | 0.0076 |
| left step | 0.06 | 0.906 | board scan | bare underside | 0.0106 | 0.1482 | 0.0065 |
| mixmaster mount left | 0.561 | 0.279 | board scan | stripped top, bare underside, third board top, fifth board top | 0.0014 |  |  |
| mixmaster mount right | 0.897 | 0.233 | board scan | stripped top, bare underside, third board top, fifth board top | 0.0071 |  |  |
| mixmaster mount top | 0.642 | 0.111 | board scan | stripped top, bare underside, third board top, fifth board top | 0.006 |  |  |
| plate front | 0.693 | 0.915 | first wired underside | second wired underside, third wired underside | 0.0019 |  |  |
| plate oblong | 0.846 | 0.884 | first wired underside | second wired underside | 0.0013 |  |  |
| plate rear | 0.659 | 0.889 | first wired underside | second wired underside, third wired underside | 0.0032 |  |  |
| plate slot | 0.741 | 0.887 | first wired underside | second wired underside, third wired underside | 0.0039 |  |  |
| right brace front bolt | 0.874 | 0.953 | board scan | bare underside | 0.0075 | 0.2089 | 0.0079 |
| right brace rear bolt | 0.874 | 0.921 | board scan | bare underside | 0.0055 | 0.1821 | 0.0051 |
| right step | 0.906 | 0.892 | board scan | bare underside | 0.0059 | 0.1865 | 0.0122 |
| wire 11 | 0.873 | 0.861 | first wired underside | second wired underside | 0.0018 |  |  |

### Places from assembly drawings

The trough drawing (PDF 79) and the drawing of the mini-playfield (PDF 87) are to scale. A similarity ties each to its landmarks; the trough is drawn from below and therefore mirrored. A part inside the landmarks is validated on that one drawing, a part outside them is observed. No other source shows these parts, except that the table has an object for the motor's axis.

| Drawing | Landmarks | Largest residual | Largest leave-one-out error |
| --- | ---: | ---: | ---: |
| mini-playfield drawing | 3 | 0.0039 | 0.0114 |
| trough drawing | 5 | 0.0089 | 0.0176 |

| Placement | x | y | Drawing | Inside the landmarks | Offset from the table |
| --- | ---: | ---: | --- | --- | ---: |
| `coil.motor.placement-1` | 0.708563 | 0.204158 | mini-playfield drawing | yes | 0.0085 |
| `flasher.mixmaster-gab.placement-1` | 0.898 | 0.248 | mini-playfield drawing | no |  |
| `flasher.mixmaster-heart.placement-1` | 0.682 | 0.109 | mini-playfield drawing | no |  |
| `flasher.mixmaster-magnet.placement-1` | 0.526 | 0.263 | mini-playfield drawing | no |  |
| `switch.c-trough.placement-1` | 0.841 | 0.861 | trough drawing | no | 0.0318 |
| `switch.l-trough.placement-1` | 0.794 | 0.872 | trough drawing | yes | 0.0801 |

### Lamps of the Mixmaster

The lamp location drawing (PDF 99) shades every lamp. An independent reader marked 27 shapes. 7 controls (the three bumpers, both flipper pivots and two target slots) have a largest leave-one-out error of 0.0374; 27 lamps support a second fit, whose largest leave-one-out error is 0.0541. The limit is .07 (`tools/drawing_callouts.py`).

| Lamp | Table's dome | Offset by controls | Offset by other lamps | #44 bulb on PDF 87 | Its offset |
| --- | --- | ---: | ---: | --- | ---: |
| 33 | 0.711701, 0.093397 | 0.026 | 0.0541 | 0.71, 0.094 | 0.0018 |
| 34 | 0.496331, 0.261491 | 0.0275 | 0.0192 | 0.484, 0.259 | 0.0126 |
| 35 | 0.924821, 0.261035 | 0.0143 | 0.0389 | 0.911, 0.266 | 0.0147 |

## Decisions

- **Switches 46 and 48.** Three leaf contacts stand along the rubber to the right of the left ramp. On the location drawing the leaders of 48, 46 and 47 end at them in this order from the rear, which an independent reader confirmed, and the names Middle Top, Middle Middle and Middle Bottom say the same. One owner's bare board bears S46 beside the middle one. The table gives its rear wall 46 and its middle wall 48, so this record exchanges the two objects.
- **General illumination.** Every one of the table's 32 bulbs stands at an opening of the board. Yellow, purple and white-violet wires reach the sockets on photographs of wired undersides; the sockets behind the drop targets are hidden there and are named by their equal openings with the same bracket screw, one of them labelled G21. The bulbs of the three jet bumpers are not in the lamp matrix and complete the string at 35.
- **Flashers 28, 30 and 31.** The openings hold neither a matrix lamp nor a G.I. bulb. Orange supply wires of the C side reach 28 and 30; an owner's labels name 30 and 31.
- **Slingshots.** Each address has two leaf contacts, one before and one behind the arm.
- **Lamp 37.** Its bulb stands above the board on a bracket; the table's object keeps the coordinate.
- **Return lanes 19 and 20** follow the physical sides established by the matrix, the parts list and the ROM names; the misnumbered drawing and the reversed table binding are documented defects.
- **Ball trough.** The order from the left is 13, 12, 11, as the leaders of the location drawing (PDF 101) and the ROM's feed order say. The wire of 11 is visible where it enters the slot; those of 12 and 13 are hidden behind the harness on every photograph. Both reads of the drawing put 13 inside its landmarks and 12 outside them, each by a few thousandths. Outhole switch 10 and coil 1 share the hole in the trough's plate where the drained ball lies. Coil 2 acts at the other end of the slot.
- **Second reads.** A second reader read the trough on all three wired undersides and all three drawings without knowing the first reads or any coordinate; `reads.json` holds both sets. The hole, the wire and the plate's corners differ by at most .006 on the board. On the second underside that reader left the end of the plate's slot and its oblong hole open as unclear spots; the first reader recognizes both there.
- **Mixmaster.** Three holes of its mini-playfield match three holes in the main board, which lie at the same places on five bare boards. That ties the factory drawing to the board. The table draws the mini-playfield about five percent larger than the factory does; its domes for 34 and 35 therefore lie .013 and .015 outward of the drawn bulbs, and the table's coordinates are kept within the limit.
- **Lower balloon 01C.** It points at the feed end of the ball trough, and the page prints no 02A, so it stands for the trough feeder.

## Blockers

- Trough switch 12 has its place from the trough drawing alone, just outside the points that tie the drawing to the board. Resolution path: a square photograph of the trough's plate from below with the harness folded aside, or of a loose A-8643 plate with its switches.
- Flashers 25, 26 and 27: the place of each #906 bulb comes from the drawing of the mini-playfield and lies outside its mounting holes, so it is only observed. The three #89 sockets under the disc have no placement, because no source shows which circuit feeds which. Resolution path: a photograph of the mini-playfield straight from above with the domes off, and a close one of the gear assembly from below that shows the drive wire at each socket.
- Flashers 15 (at the Big Shot figure) and 29 (on a bracket beside the Gift of Gab targets) stand above the board and are not measured. Resolution path: two photographs of a complete machine from above that show the bulbs.
- Lamps 1 to 5 and 9 to 12 shine through windows of the back panel; the table's sprites do not give their sockets. Resolution path: a photograph of the front of the panel, straight on, and one of its sockets from behind.

The complete semantic inventory remains present. Missing coordinates never remove a fitted lamp or coil.
