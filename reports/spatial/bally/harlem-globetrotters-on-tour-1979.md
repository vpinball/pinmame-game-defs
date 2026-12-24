# Harlem Globetrotters On Tour (Bally 1979) spatial audit

Coverage: **author_ready**.

The coordinate source is the retained `Harlem Globetrotters On Tour (Bally 1979).vpx` (JPSalas VPX version 1.0) at SHA-256 `c6503062d2c4d49f2a16866be4df0df85c5ef000e21f7eed5a3e7ae3de8ed81e`, extracted with vpxtool git:v0.33.3 (551 files, 10,339,644 bytes, canonical manifest `148b066da476d89ff9da2fcdba031a070f0de4fc2806b471a7dcef11949cc89d`). Its bounds are `left=0 top=0 right=952 bottom=1974`, so a coordinate taken from the table is x/952 and y/1974 rounded to six places. One measured on a photograph or on the table's playfield picture is rounded to three.

Placements by status: 123 validated. Cabinet, back box, option-switch, virtual and unused devices carry controlled `not_applicable` records (21 cabinet_or_service, 32 dip_switch, 29 unused, 2 virtual).

## Evidence decisions

- Switch, coil and lamp placements are the objects the script binds, each confirmed on photographs of a bare board by the register below. The outhole, the slingshot contacts, the panel tilt and the general illumination are measured there.
- They were also compared with the manual's Figure V with `tools/drawing_callouts.py`: 26 of 36 checked placements land within 0.07 normalized of their own callout under both the control fit and the leave-one-out callout fit. Figure V prints solenoid self-test numbers in squares and switch numbers in circles, so the two are checked as separate pages of one image. The rest miss by more than the limit under one fit or the other, so the drawing does not confirm them (`device.outhole-kicker.effect`, 0.114; `device.target-saucer-kicker.effect`, 0.074; `switch.center-left-spinner.sensor`, 0.076; `switch.left-side-spinner.sensor`, 0.113; `switch.left-slingshot.sensor`, 0.080; `switch.left-thumper-bumper.sensor`, 0.087; `switch.outhole.sensor`, 0.132; `switch.right-thumper-bumper.sensor`, 0.085; `switch.target-saucer.sensor`, 0.103; `switch.tilt-panel-plumb-bob-and-ball-tilts.panel`, 0.077); the photographs decide those.
- Each slingshot has two leaf switches on one address, placed at the two holes behind the rubber. The panel tilt is placed; the plumb bob and ball tilt on the same address are in the cabinet.
- Switch 34 has two parallel contacts, each placed on its rubber wall (Sling1 in the upper left, Sling2 on the right), beside the hole its blade comes through.
- The three spinners are the table's objects, each checked against the two posts that carry it: switch 17 lies 0.0021 from the line between them and 0.0035 from that line's middle; switch 25 lies 0.0008 from the line between them and 0.0052 from that line's middle; switch 33 lies 0.0008 from the line between them and 0.0046 from that line's middle. The side spinner's left post stands in the strip beside the wave picture, where the bare board has three small marks; the one taken is the one as far from the right post as the centre posts are from each other (157, 159, 156 table units).
- The drop-target reset is projected onto the centre of the four in-line targets; the coil is a hidden assembly under the bank.
- The right gate (17) is the invisible `RightLaneGate` flipper the script swings with `vpmSolDiverter`; its pivot lies on the hole of the gate's shaft.
- The thumper bumper lamps 26 and 42 are placed at the bumpers' centres.
- Back box lamps 13, 27, 29, 45 and 61, the knocker, the coin lockout, the K1 relay, every cabinet and service switch, the option switches and the displays take controlled `not_applicable` records.

## Positions measured on photographs

The frame is the table's own playfield picture, `pf.png`, which the table draws edge to edge. It is a redrawing, not a scan, and proves nothing about the machine by itself, so each position read on it must be confirmed on a photograph. 11 photographs are fitted to it through the inserts, cut-outs and holes they share with it, and independent readers took the pixels without seeing any table or definition data.

| Page | Photograph | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `table-playfield` | pf.png of the retained table: a flat, redrawn picture of the playfield without its apron, which the table draws edge to edge | the frame itself | - | - |
| `board-a` | Pinside restoration topic: a new, bare playfield board from above | 115 | 0.0082 | 0.0091 |
| `board-b` | Pinside restoration topic: the same bare board from the front | 107 | 0.0083 | 0.0095 |
| `board-c` | Pinside restoration topic: the same bare board, seen from nearer the front | 115 | 0.0078 | 0.0085 |
| `assembled` | Pinside restoration topic: the restored playfield in its cabinet from above, lamps off, plastics not yet fitted, bulbs and posts in place | 38 | 0.0022 | 0.0023 |
| `lit-whole` | Pinside restoration topic: the same playfield from above, lit, before its plastics were fitted | 35 | 0.0014 | 0.0015 |
| `under-whole` | Pinside restoration topic: the restored machine's whole wired underside | 74 | 0.011 | 0.0123 |
| `under-rear` | Pinside restoration topic: the rear of the same wired underside | 59 | 0.0109 | 0.0117 |
| `under-front` | Pinside restoration topic: the front of the same wired underside | 55 | 0.0081 | 0.0084 |
| `under-old` | Pinside undersides topic: the whole wired underside of another machine | 80 | 0.0115 | 0.0139 |
| `under-b` | Pinside Harlem Globetrotters gallery: the wired underside of a further playfield | 56 | 0.0093 | 0.011 |
| `stripped-rear` | Pinside Harlem Globetrotters gallery: the rear of a playfield from above, plastics off | 27 | 0.007 | 0.0075 |

The largest offset between a measured position and any of its checks is 0.0188, against a limit of 0.02 normalized; generation fails beyond it. Controls enclose every position, both where it is measured and in a photograph that checks it.

The picture leaves out the wood under the apron and ends short of the board's rear corners, so by itself it has no controls around the outhole, the credit lamp and the rear corner bulbs. A first register measures 10 points of the board's edge and its apron on one photograph of the bare board and requires the other two to agree within 0.01; the photo register then uses them as controls. These points lie outside the picture's own controls, so the first fit extrapolates to them. Its outside test is the two rear corners, which must also land on the corners of the table: they miss by 0.008 and 0.0079.

| Board point | x | y | Check offsets |
| --- | ---: | ---: | --- |
| `board.front-right-corner` | 0.916 | 0.998 | 0.0019, 0.0042 |
| `board.large-hole` | 0.095 | 0.933 | 0.0013, 0.0013 |
| `board.left-notch` | 0.045 | 0.922 | 0.0025, 0.0021 |
| `board.long-slot-front-end` | 0.245 | 0.975 | 0.0005, 0.0021 |
| `board.long-slot-rear-end` | 0.227 | 0.934 | 0.0012, 0.0024 |
| `board.outhole-opening-rear-corner` | 0.513 | 0.939 | 0.0034, 0.0028 |
| `board.outhole-opening-right-corner` | 0.535 | 0.962 | 0.0014, 0.0012 |
| `board.rear-left-corner` | 0.005 | 0.007 | 0.004, 0.0041, 0.008 |
| `board.rear-right-corner` | 1.006 | 0.005 | 0.0015, 0.0037, 0.0079 |
| `board.right-notch` | 0.923 | 0.885 | 0.0013, 0.0015 |

The photo register's positions:

| Position | x | y | Check offsets |
| --- | ---: | ---: | --- |
| `bumper.bottom` | 0.459 | 0.267 | 0.0018, 0.0017, 0.0018, 0.0009, 0.0012, 0.0012 |
| `bumper.left` | 0.249 | 0.213 | 0.0015, 0.0013, 0.002, 0.0049, 0.0021, 0.0008 |
| `bumper.right` | 0.669 | 0.213 | 0.0018, 0.0017, 0.0022, 0.0031, 0.0006, 0.0022 |
| `dunk-shot-target` | 0.886 | 0.431 | 0.0019, 0.0019, 0.0017, 0.0183 |
| `flipper.lower-left` | 0.282 | 0.827 | 0.0006, 0.0003, 0.0009, 0.0023, 0.0167, 0.0009 |
| `flipper.lower-right` | 0.632 | 0.826 | 0.0009, 0.0005, 0.0023, 0.0028, 0.0088, 0.0158, 0.0141, 0.0006 |
| `flipper.upper-left` | 0.18 | 0.76 | 0.0007, 0.0009, 0.0012, 0.002, 0.015, 0.0009 |
| `gate` | 0.827 | 0.746 | 0.0009, 0.0011, 0.0007, 0.0033, 0.0077, 0.0007 |
| `in-line-target.1` | 0.839 | 0.227 | 0.0034, 0.0033, 0.0044, 0.0141, 0.0011 |
| `in-line-target.2` | 0.819 | 0.262 | 0.004, 0.0037, 0.0033, 0.0021, 0.0007 |
| `in-line-target.3` | 0.8 | 0.295 | 0.0026, 0.0035, 0.0036, 0.0034, 0.0011 |
| `in-line-target.4` | 0.78 | 0.328 | 0.0016, 0.0025, 0.0032, 0.0031, 0.0017 |
| `lane.left-outlane` | 0.058 | 0.682 | 0.0012, 0.0003, 0.0007, 0.0034 |
| `lane.right-flipper-feed` | 0.792 | 0.682 | 0.0019, 0.0018, 0.001, 0.0025 |
| `lane.right-outlane` | 0.861 | 0.682 | 0.0018, 0.0018, 0.0017, 0.0026 |
| `outhole` | 0.466 | 0.964 | 0.0004, 0.0008 |
| `panel-tilt` | 0.776 | 0.884 | 0.0072, 0.0071 |
| `rebound.right` | 0.832 | 0.558 | 0.0021, 0.0019, 0.0017, 0.0015, 0.0062 |
| `rebound.upper-left` | 0.293 | 0.133 | 0.0019, 0.0005, 0.0012, 0.0023, 0.0024, 0.0013 |
| `saucer.globe` | 0.459 | 0.125 | 0.0069, 0.0089, 0.0077, 0.0093, 0.001, 0.0005 |
| `saucer.target` | 0.716 | 0.126 | 0.0056, 0.0061, 0.0062, 0.0141, 0.0017, 0.0014 |
| `side-target.1` | 0.113 | 0.546 | 0.0012, 0.001, 0.0009, 0.0018, 0.0046 |
| `side-target.2` | 0.114 | 0.51 | 0.001, 0.0007, 0.0006, 0.0014, 0.0036 |
| `side-target.3` | 0.114 | 0.475 | 0.0007, 0.0008, 0.0008, 0.0011, 0.0036 |
| `side-target.4` | 0.115 | 0.439 | 0.0004, 0.0009, 0.0008, 0.0028, 0.0027 |
| `side-target.5` | 0.115 | 0.403 | 0.0006, 0.0006, 0.0008, 0.0027, 0.0027 |
| `slingshot-switch.left-front` | 0.16 | 0.708 | 0.0017, 0.0015, 0.0017, 0.0019, 0.0019 |
| `slingshot-switch.left-rear` | 0.134 | 0.661 | 0.0004, 0.0004, 0.0001, 0.0014, 0.0014 |
| `slingshot-switch.right-front` | 0.667 | 0.728 | 0.0024, 0.0022, 0.002, 0.001, 0.0015 |
| `slingshot-switch.right-rear` | 0.703 | 0.683 | 0.0013, 0.0014, 0.0013, 0.0024, 0.0018 |
| `slingshot.left` | 0.137 | 0.692 | 0.0054, 0.0053, 0.0061, 0.0174 |
| `slingshot.right` | 0.697 | 0.704 | 0.0017, 0.0023, 0.0024, 0.0188 |
| `spinner-post.center-outer-left` | 0.292 | 0.374 | 0.0019, 0.002, 0.0016 |
| `spinner-post.center-outer-right` | 0.623 | 0.374 | 0.0018, 0.002, 0.0015 |
| `spinner-post.center-shared` | 0.456 | 0.374 | 0.0019, 0.0018, 0.0015 |
| `spinner-post.side-left` | 0.052 | 0.318 | 0.0002, 0.0012 |
| `spinner-post.side-right` | 0.203 | 0.286 | 0.002, 0.0014, 0.0017 |
| `spinner-switch.center-left` | 0.428 | 0.375 | 0.0009, 0.0011, 0.0008, 0.005, 0.0033, 0.0039 |
| `spinner-switch.center-right` | 0.487 | 0.375 | 0.0024, 0.001, 0.0003, 0.0043, 0.003, 0.0075 |
| `spinner-switch.left-side` | 0.176 | 0.293 | 0.0019, 0.0015, 0.0008, 0.0011, 0.0043, 0.0022 |

The 57 lamp positions check the table's lights, whose own coordinates the definition keeps; their offsets are in the JSON report. The rebound rows are the switch holes beside the two rubbers, the flipper rows the shaft holes and the slingshot rows the slots of the kicker arms.

7 checks were tried and left out because they miss by more than the limit. All are on undersides, where a socket stands well below the wood and leans out of place on a photograph taken at an angle; each of these positions keeps its checks on the bare board: `gi.rear-lane-right` on `under-old`, 0.0244; `gi.rear-right-corner` on `under-old`, 0.0461; `gi.rear-right-corner` on `under-whole`, 0.021; `gi.left-slingshot` on `under-whole`, 0.0226; `gi.left-slingshot` on `under-old`, 0.0204; `lamp.8` on `under-old`, 0.0294; `lamp.37` on `under-b`, 0.02004.

## General illumination

The playfield string `gi.general-illumination` has 21 bulbs. The back box and coin door strings have their own devices and no playfield position.

| Socket | x | y | Check offsets | What shows a socket there |
| --- | ---: | ---: | --- | --- |
| `gi.dunk-shot-target` | 0.821 | 0.425 | 0.003, 0.0028, 0.0023, 0.0029, 0.0034, 0.0052, 0.002, 0.0052, 0.0004 | the socket from below (`under-old`); a glass bulb (`assembled`); a burning bulb (`lit-whole`) |
| `gi.left-bumper-front` | 0.184 | 0.263 | 0.0016, 0.0014, 0.0013, 0.002, 0.0038, 0.0038, 0.0079, 0.0006, 0.0021, 0.0066, 0.0007 | the socket from below (`under-whole`); the socket from below (`under-rear`); the socket from below (`under-old`); the socket from below (`under-b`); a glass bulb (`assembled`); a burning bulb (`lit-whole`) |
| `gi.left-bumper-outer` | 0.181 | 0.181 | 0.0015, 0.0006, 0.0014, 0.0054, 0.0021, 0.0055, 0.0075, 0.0053, 0.0023 | the socket from below (`under-whole`); the socket from below (`under-old`); the socket from below (`under-b`) |
| `gi.left-slingshot` | 0.149 | 0.722 | 0.0006, 0.0007, 0.0006, 0.0045, 0.0137, 0.0007 | the socket from below (`under-front`); a strong light, its bulb hidden (`lit-whole`) |
| `gi.left-wall-rear` | 0.065 | 0.338 | 0.0021, 0.002, 0.0019, 0.0182, 0.0032, 0.0047, 0.002, 0.0007 | the socket from below (`under-whole`); the socket from below (`under-rear`); the socket from below (`under-old`); the socket from below (`under-b`) |
| `gi.rear-lane-left` | 0.192 | 0.04 | 0.006, 0.0063, 0.0055, 0.0123, 0.0119, 0.001 | the socket from below (`under-whole`); the socket from below (`under-old`) |
| `gi.rear-lane-right` | 0.817 | 0.039 | 0.0057, 0.0032, 0.0058, 0.0093, 0.0144, 0.0079, 0.0008 | the socket from below (`under-whole`); a glass bulb (`assembled`); a burning bulb (`lit-whole`) |
| `gi.rear-left-corner` | 0.11 | 0.074 | 0.0053, 0.0058, 0.0018, 0.006, 0.0056, 0.0086, 0.0132, 0.0015 | the socket from below (`under-whole`); the socket from below (`under-old`); a glass bulb (`assembled`); a burning bulb (`lit-whole`) |
| `gi.rear-right-corner` | 0.897 | 0.078 | 0.0091, 0.0095, 0.0085, 0.0047, 0.0007 | a glass bulb (`assembled`) |
| `gi.right-bumper-front` | 0.735 | 0.255 | 0.0012, 0.0011, 0.0019, 0.0011, 0.0073, 0.0005, 0.0009 | a socket in the hole (`stripped-rear`); a glass bulb (`assembled`); a burning bulb (`lit-whole`) |
| `gi.right-bumper-outer` | 0.734 | 0.189 | 0.0003, 0.0005, 0.0016, 0.003, 0.0003, 0.0108 | the socket from below (`under-whole`); the socket from below (`under-rear`); the socket from below (`under-old`) |
| `gi.right-slingshot-front` | 0.698 | 0.734 | 0.0027, 0.0025, 0.0021, 0.0019, 0.0015, 0.0069, 0.0066, 0.0052, 0.0009, 0.0002 | the socket from below (`under-whole`); the socket from below (`under-rear`); the socket from below (`under-front`); the socket from below (`under-old`); a glass bulb (`assembled`); a burning bulb (`lit-whole`) |
| `gi.right-slingshot-rear` | 0.734 | 0.676 | 0.0028, 0.0025, 0.0024, 0.0017, 0.0025, 0.0092, 0.0031, 0.0004, 0.0049, 0.0008 | the socket from below (`under-whole`); the socket from below (`under-rear`); the socket from below (`under-front`); the socket from below (`under-old`); a glass bulb (`assembled`); a burning bulb (`lit-whole`) |
| `gi.right-wall-front` | 0.86 | 0.582 | 0.0031, 0.0027, 0.0024, 0.0091, 0.0035, 0.0013, 0.0024, 0.0026, 0.0019, 0.0032, 0.0005 | the socket from below (`under-whole`); the socket from below (`under-rear`); the socket from below (`under-front`); the socket from below (`under-old`); the socket from below (`under-b`); a glass bulb (`assembled`); a burning bulb (`lit-whole`) |
| `gi.right-wall-middle` | 0.869 | 0.509 | 0.0025, 0.0025, 0.0021, 0.0093, 0.0035, 0.0025, 0.0032, 0.0016, 0.0004, 0.011, 0.0006 | the socket from below (`under-whole`); the socket from below (`under-rear`); the socket from below (`under-front`); the socket from below (`under-old`); the socket from below (`under-b`); a glass bulb (`assembled`); a burning bulb (`lit-whole`) |
| `gi.right-wall-rear` | 0.89 | 0.378 | 0.0018, 0.0022, 0.0019, 0.0083, 0.0017, 0.0035, 0.0012 | the socket from below (`under-old`); a burning bulb, partly hidden (`lit-whole`) |
| `gi.side-targets-front` | 0.057 | 0.527 | 0.0009, 0.0008, 0.0004, 0.0041, 0.0054, 0.0026, 0.0024, 0.0056, 0.0032, 0.0021, 0.0012 | the socket from below (`under-whole`); the socket from below (`under-rear`); the socket from below (`under-front`); the socket from below (`under-old`); the socket from below (`under-b`); a glass bulb (`assembled`); a burning bulb (`lit-whole`) |
| `gi.side-targets-middle` | 0.057 | 0.457 | 0.0012, 0.0006, 0.0006, 0.0021, 0.0049, 0.0042, 0.0027, 0.0019, 0.0042, 0.0023, 0.0016 | the socket from below (`under-whole`); the socket from below (`under-rear`); the socket from below (`under-front`); the socket from below (`under-old`); the socket from below (`under-b`); a glass bulb (`assembled`); a burning bulb (`lit-whole`) |
| `gi.side-targets-rear` | 0.057 | 0.386 | 0.0018, 0.0009, 0.0006, 0.004, 0.0039, 0.0048, 0.0022, 0.0043, 0.0089, 0.0012 | the socket from below (`under-whole`); the socket from below (`under-rear`); the socket from below (`under-old`); the socket from below (`under-b`); a glass bulb (`assembled`); a burning bulb (`lit-whole`) |
| `gi.top-left-triangle` | 0.267 | 0.152 | 0.0014, 0.0001, 0.0012, 0.0053, 0.0008, 0.0004 | the socket from below (`under-old`); a socket in the hole (`stripped-rear`) |
| `gi.top-right-triangle` | 0.614 | 0.153 | 0.0019, 0.0016, 0.0021, 0.0016, 0.0031, 0.0055, 0.0096, 0.0044, 0.0026, 0.001 | the socket from below (`under-whole`); the socket from below (`under-old`); the socket from below (`under-b`); a socket in the hole (`stripped-rear`); a glass bulb (`assembled`); a bulb, not burning (`lit-whole`) |

The burning bulbs were read on the lit photograph by a reader who had seen neither the table, nor the other photographs, nor any list of holes. The reader also marked two faint glows with low confidence, which are not used.

The inventory is closed from the wood's side. A reader listed the bare board's round holes of lamp size or larger that are not inserts, and the openings of its apron, 39 in all; the cut-outs for the saucers, targets and other mechanisms are not in the list. 21 are illumination sockets and 15 are other positions of the register. The rest:

- the large round hole at the front left, under the apron: empty on the photograph of the machine with its apron off.
- the long slot beside the outhole coil, under the apron: the wires of the coil come up through it.
- the round hole below the outhole switch, under the apron: its terminals and wires reach through it.

## Excluded objects

- Lights `gi1`-`gi20`: the table's general illumination. They serve as checks of the sockets measured on the photographs, which show one more.
- `BallRelease`: the trough's kick object in the shooter lane, a table helper. `Drain`, which the script uses for the outhole, lies in front of the outhole's cut-out in the wood, so switch 8 and the outhole kicker take the measured cut-out instead.
- The cap lights `bumper1l`, `bumper2l` and `bumper3l` of lamps 26 and 42: the bumper objects carry the checked positions.
