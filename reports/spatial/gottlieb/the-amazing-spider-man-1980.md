# The Amazing Spider-Man (Gottlieb, 1980) spatial audit

Retained VPX SHA-256 `a91a0ad625aa3a4c6a8179397967861c0980c7c2e8bb12550394fef59723e134`; script `12d853ec7471f194d12ecbcad1d11419a3c2620b96925cf11289898b9927babb`; 729-file extraction manifest `904736aa9f37834f19681be6d8de6a7412a7f1f56f04b4f69f8bb83d52715d5f`.

Bounds: `left=0 top=0 right=952 bottom=1974`. Coordinates are x/952 and y/1974.

70 devices have 118 placements; 134 devices have a controlled `not_applicable` record.

## Method

The factory's location drawing (printed page 6) says which part is where, but is too coarse to measure. The table stretches a flat scan of a bare board over its whole playfield, so that holes, slots and inserts read in it have table coordinates directly. Photographs of two other boards from above and of two complete undersides are fitted to those readings ([tool](../../../tools/playfield_register.py), [seed](../../../tools/seeds/gottlieb/the-amazing-spider-man-1980-photo-register.json)). The fits: first board, front 68 controls, residual at most 0.0034, each predicted by the others within 0.0038; first board, rear 67 controls, residual at most 0.0034, each predicted by the others within 0.0035; second board 111 controls, residual at most 0.0042, each predicted by the others within 0.0047; second board, other picture 85 controls, residual at most 0.0035, each predicted by the others within 0.0037; first underside 19 controls, residual at most 0.004, each predicted by the others within 0.006; second underside 14 controls, residual at most 0.0157, each predicted by the others within 0.0447. Each position has to agree with at least one more photograph within 0.015.

Reading: curator, 2027-01-01. A second reader, who did not know these values, read the holes, slots, openings, flipper shafts, drop targets and the weighted tilt switch again on the five pictures, 139 reads in all: the mean difference is 0.0012 of the playfield, the largest 0.0070. The reader could not read the kicker slot of the outhole on the underside, where it runs out of the tile.

The table's own objects are compared as well, so that no number can change places: an insert, rollover, hole, bumper, flipper or drop target has to stand within 0.01 of the part, the object of a standup target or of a leaf contact within 0.025. Those stand off on purpose: the record places the opening or the contact's hole.

The outhole's and the spinning target's objects are not compared. The table's drain is a wide trigger at the front edge, and its spinner stands in the middle of the lane, while the record places the hole of the wire beside it.

## Positions

`*` marks a check whose photograph has no controls all round the part. A position for which that is so everywhere is an extrapolation; its figures follow below.

| Part | x | y | Measured on | Checked on | Table object |
| --- | ---: | ---: | --- | --- | ---: |
| 10-point contact 1 | 0.14 | 0.158 | table's picture | second board 0.0009, first board, rear 0.0015 | 0.0084 |
| 10-point contact 2 | 0.222 | 0.308 | table's picture | second board 0.0006, first board, rear 0.0035 | 0.0131 |
| 10-point contact 3 | 0.311 | 0.384 | table's picture | second board 0.0015, first board, rear 0.0019, first board, front 0.0007 | 0.0075 |
| 10-point contact 4 | 0.383 | 0.377 | table's picture | second board 0.0021, first board, rear 0.0018, first board, front 0.0011 | 0.0059 |
| 50-point contact 1 | 0.52 | 0.134 | table's picture | second board 0.0019, first board, rear 0.0005 | 0.0066 |
| 50-point contact 2 | 0.657 | 0.137 | table's picture | second board 0.0018, first board, rear 0.0007 | 0.0043 |
| 50-point contact 3 | 0.784 | 0.334 | table's picture | second board 0.0015, first board, rear 0.0009, first board, front 0.0024 * | 0.0047 |
| 50-point contact 4 | 0.85 | 0.55 | table's picture | second board 0.0007, first board, rear 0.003, first board, front 0.0013 | 0.0055 |
| hole 1 | 0.204 | 0.143 | table's picture | second board 0.0029, first board, rear 0.0015 | 0.0019 |
| hole 2 | 0.303 | 0.139 | table's picture | second board 0.0021, first board, rear 0.0007 | 0.0011 |
| hole 3 | 0.405 | 0.138 | table's picture | second board 0.0031, first board, rear 0.0027 | 0.0002 |
| insert L12 | 0.191 | 0.105 | table's picture | second board 0.0012, first board, rear 0.0014 | 0.0007 |
| insert L13 | 0.306 | 0.104 | table's picture | second board 0.0041, first board, rear 0.0025 | 0.0005 |
| insert L14 | 0.417 | 0.102 | table's picture | first board, rear 0.0009 | 0.0008 |
| insert L15 | 0.61 | 0.4 | table's picture | second board 0.0008, first board, rear 0.002, first board, front 0.0009 | 0.0011 |
| insert L16 | 0.63 | 0.426 | table's picture | second board 0.0042, first board, rear 0.0035, first board, front 0.0029 | 0.0004 |
| insert L17 | 0.645 | 0.452 | table's picture | second board 0.0002, first board, rear 0.0024, first board, front 0.0017 | 0.0003 |
| insert L18 | 0.664 | 0.477 | table's picture | second board 0.0035, first board, rear 0.0021, first board, front 0.0012 | 0.0007 |
| insert L19 | 0.681 | 0.503 | table's picture | second board 0.0024, first board, rear 0.0019, first board, front 0.0015 | 0.0003 |
| insert L20 | 0.482 | 0.268 | table's picture | second board 0.0016, first board, rear 0.0011 | 0.0003 |
| insert L21 | 0.489 | 0.24 | table's picture | second board 0.0019, first board, rear 0.0026 | 0.0002 |
| insert L22 | 0.497 | 0.212 | table's picture | second board 0.0023, first board, rear 0.0014 | 0.0003 |
| insert L23 | 0.237 | 0.487 | table's picture | second board 0.0005, first board, rear 0.0003, first board, front 0.0006 | 0.001 |
| insert L24 | 0.382 | 0.482 | table's picture | second board 0.0019, first board, rear 0.0023, first board, front 0.0012 | 0.001 |
| insert L25 left | 0.041 | 0.484 | table's picture | second board 0.003, first board, rear 0.002 *, first board, front 0.0013 | 0.0002 |
| insert L25 rear | 0.782 | 0.211 | table's picture | second board 0.0018, first board, rear 0.0013 | 0.0012 |
| insert L25 right | 0.815 | 0.511 | table's picture | second board 0.0026, first board, rear 0.0009, first board, front 0.0025 | 0.0004 |
| insert L26 | 0.607 | 0.474 | table's picture | second board 0.0024, first board, rear 0.0013, first board, front 0.0003 | 0.001 |
| insert L27 | 0.395 | 0.511 | table's picture | second board 0.0008, first board, rear 0.0005, first board, front 0.0013 | 0.0002 |
| insert L28 | 0.205 | 0.385 | table's picture | second board 0.0004, first board, rear 0.001, first board, front 0.0009 | 0.0002 |
| insert L29 | 0.466 | 0.716 | table's picture | second board 0.0014, first board, front 0.0018 | 0.0005 |
| insert L3 | 0.458 | 0.852 | table's picture | second board 0.0014, first board, front 0.0005 | 0.0008 |
| insert L30 | 0.433 | 0.687 | table's picture | second board 0.0024, first board, front 0.002 | 0.0008 |
| insert L31 | 0.45 | 0.655 | table's picture | second board 0.0036, first board, front 0.0009 | 0.0004 |
| insert L32 | 0.417 | 0.625 | table's picture | second board 0.0014, first board, front 0.0016 | 0.0003 |
| insert L33 | 0.364 | 0.614 | table's picture | second board 0.0034, first board, front 0.0014 | 0.0003 |
| insert L34 | 0.351 | 0.651 | table's picture | second board 0.003, first board, front 0.0004 | 0.0006 |
| insert L35 | 0.358 | 0.688 | table's picture | second board 0.0019 | 0.0005 |
| insert L36 | 0.381 | 0.723 | table's picture | second board 0.0014, first board, front 0.001 | 0.0008 |
| insert L37 | 0.43 | 0.754 | table's picture | second board 0.003, first board, front 0.002 | 0.0003 |
| insert L38 | 0.507 | 0.747 | table's picture | second board 0.0043, first board, front 0.0014 | 0.0005 |
| insert L39 | 0.535 | 0.714 | table's picture | second board 0.0035, first board, front 0.0017 | 0.0006 |
| insert L40 | 0.534 | 0.676 | table's picture | second board 0.0033, first board, front 0.0027 | 0.0004 |
| insert L41 | 0.52 | 0.639 | table's picture | second board 0.0025, first board, front 0.0014 | 0.0004 |
| insert L42 | 0.488 | 0.605 | table's picture | second board 0.0019, first board, rear 0.0009 *, first board, front 0.001 | 0.0006 |
| insert L43 | 0.42 | 0.589 | table's picture | second board 0.0016, first board, rear 0.0018, first board, front 0.0034 | 0.0003 |
| insert L44 | 0.276 | 0.177 | table's picture | second board 0.0021, first board, rear 0.002 | 0.0005 |
| insert L45 outside | 0.042 | 0.668 | table's picture | second board 0.0037, first board, front 0.0038 | 0.0023 |
| insert L45 return | 0.821 | 0.626 | table's picture | second board 0.001, first board, front 0.0035 | 0.0012 |
| insert L46 outside | 0.878 | 0.649 | table's picture | second board 0.0023, first board, front 0.0033 | 0.0007 |
| insert L46 return | 0.097 | 0.656 | table's picture | second board 0.0004, first board, front 0.001 | 0.0003 |
| insert L49 rear | 0.746 | 0.108 | table's picture | second board 0.0009, first board, rear 0.0012 | 0.0002 |
| insert L49 side | 0.871 | 0.48 | table's picture | second board 0.0027, first board, rear 0.0021, first board, front 0.0036 | 0.0003 |
| insert L50 rear | 0.838 | 0.114 | table's picture | second board 0.0012, first board, rear 0.0028 | 0.001 |
| insert L50 side | 0.148 | 0.42 | table's picture | second board 0.0026, first board, rear 0.0009, first board, front 0.0012 | 0.0004 |
| lane A rear | 0.745 | 0.155 | table's picture | second board 0.0023, first board, rear 0.001 | 0.0003 |
| lane A side | 0.877 | 0.404 | table's picture | second board 0.0029, first board, rear 0.0019, first board, front 0.0029 * | 0.0004 |
| lane B rear | 0.836 | 0.161 | table's picture | second board 0.0029, first board, rear 0.0009 | 0.0007 |
| lane B side | 0.04 | 0.444 | table's picture | second board 0.0024, first board, rear 0.0019, first board, front 0.0021 * | 0.0007 |
| left bank contact | 0.375 | 0.396 | table's picture | second board 0.0025, first board, front 0.0028 |  |
| left drop target 1 | 0.306 | 0.42 | second board | second board, other picture 0.0004 | 0.0042 |
| left drop target 2 | 0.356 | 0.413 | second board | second board, other picture 0.0019 | 0.0034 |
| left drop target 3 | 0.407 | 0.409 | second board | second board, other picture 0.001 | 0.0047 |
| left kicking rubber arm | 0.217 | 0.711 | table's picture | second board 0.0025, first board, front 0.0016 |  |
| left kicking rubber contact 1 | 0.194 | 0.693 | table's picture | second board 0.0043, first board, front 0.0013 |  |
| left kicking rubber contact 2 | 0.25 | 0.735 | table's picture | second board 0.0028, first board, front 0.0013 |  |
| left outside lane | 0.039 | 0.711 | table's picture | second board 0.0027 *, first board, front 0.0014 * | 0.0001 |
| left pop bumper | 0.352 | 0.267 | table's picture | second board 0.0034, first board, rear 0.002 | 0.0027 |
| left return lane | 0.096 | 0.706 | table's picture | second board 0.0031, first board, front 0.0008 | 0.0003 |
| light hole 1 | 0.087 | 0.041 | second board | first board, rear 0.0024 * |  |
| light hole 10 | 0.873 | 0.268 | table's picture | second board 0.0026, first board, rear 0.0023 |  |
| light hole 11 | 0.201 | 0.288 | table's picture | second board 0.0004, first board, rear 0.003 |  |
| light hole 12 | 0.059 | 0.339 | table's picture | second board 0.0021, first board, rear 0.0015, first board, front 0.0013 * |  |
| light hole 13 | 0.795 | 0.354 | table's picture | second board 0.0015, first board, rear 0.0022, first board, front 0.0011 |  |
| light hole 14 | 0.338 | 0.386 | table's picture | second board 0.0011, first board, rear 0.0022, first board, front 0.0006 |  |
| light hole 15 | 0.82 | 0.409 | table's picture | second board 0.0016, first board, rear 0.0013, first board, front 0.001 |  |
| light hole 16 | 0.872 | 0.569 | table's picture | second board 0.0009, first board, rear 0.0024 *, first board, front 0.0022 |  |
| light hole 17 | 0.039 | 0.601 | table's picture | second board 0.003, first board, front 0.0005 * |  |
| light hole 18 | 0.777 | 0.655 | table's picture | second board 0.0009, first board, front 0.0009 |  |
| light hole 19 | 0.143 | 0.696 | table's picture | second board 0.0029, first board, front 0.0009 |  |
| light hole 2 | 0.259 | 0.03 | second board | first board, rear 0.0017 * |  |
| light hole 20 | 0.199 | 0.741 | table's picture | second board 0.0025, first board, front 0.0008 |  |
| light hole 21 | 0.788 | 0.773 | table's picture | second board 0.0007, first board, front 0.0009 * |  |
| light hole 3 | 0.733 | 0.032 | second board | first board, rear 0.0012 * |  |
| light hole 4 | 0.865 | 0.032 | table's picture | second board 0.0013 *, first board, rear 0.0007 * |  |
| light hole 5 | 0.694 | 0.147 | table's picture | second board 0.002, first board, rear 0.0003 |  |
| light hole 6 | 0.789 | 0.156 | table's picture | second board 0.0023, first board, rear 0.0006 |  |
| light hole 7 | 0.881 | 0.155 | table's picture | second board 0.0028, first board, rear 0.0023 |  |
| light hole 8 | 0.135 | 0.184 | table's picture | second board 0.002, first board, rear 0.0028 |  |
| light hole 9 | 0.04 | 0.274 | table's picture | second board 0.0023, first board, rear 0.0024 |  |
| lower left flipper | 0.308 | 0.83 | table's picture | second board 0.0029, first board, front 0.0009 | 0.0009 |
| lower right flipper | 0.608 | 0.83 | table's picture | second board 0.0018, first board, front 0.0013 | 0.0023 |
| outhole kicker slot | 0.572 | 0.949 | second board | first underside 0.003 |  |
| right bank contact | 0.779 | 0.38 | table's picture | second board 0.002, first board, front 0.003 | 0.0117 |
| right drop target 1 | 0.719 | 0.348 | second board | second board, other picture 0.0012 | 0.0032 |
| right drop target 2 | 0.736 | 0.373 | second board | second board, other picture 0.0021 | 0.0042 |
| right drop target 3 | 0.754 | 0.399 | second board | second board, other picture 0.0022 | 0.0048 |
| right drop target 4 | 0.772 | 0.424 | second board | second board, other picture 0.0023 | 0.0044 |
| right drop target 5 | 0.789 | 0.449 | second board | second board, other picture 0.0035 | 0.0048 |
| right kicking rubber arm | 0.739 | 0.69 | table's picture | second board 0.0018, first board, front 0.0007 |  |
| right kicking rubber contact | 0.749 | 0.669 | table's picture | second board 0.0022, first board, front 0.0012 |  |
| right outside lane | 0.877 | 0.692 | table's picture | second board 0.0014, first board, front 0.0024 * | 0.0004 |
| right pop bumper | 0.627 | 0.255 | table's picture | second board 0.0035, first board, rear 0.0016 | 0.0011 |
| right return lane | 0.82 | 0.687 | table's picture | second board 0.0009, first board, front 0.0011 | 0.0011 |
| rollover button | 0.632 | 0.166 | table's picture | second board 0.0026, first board, rear 0.0014 | 0.0007 |
| side target opening | 0.086 | 0.45 | table's picture | second board 0.0037, first board, rear 0.001, first board, front 0.0022 | 0.0204 |
| spinning target wire hole | 0.225 | 0.352 | table's picture | second board 0.0016, first board, rear 0.0019, first board, front 0.0016 |  |
| top target opening | 0.509 | 0.155 | table's picture | second board 0.0024, first board, rear 0.0021 | 0.0123 |
| upper left flipper | 0.053 | 0.555 | table's picture | second board 0.0018, first board, rear 0.0021 *, first board, front 0.001 | 0.0036 |
| upper right flipper | 0.726 | 0.792 | table's picture | second board 0.0028, first board, front 0.001 | 0.0005 |
| weighted tilt switch | 0.662 | 0.631 | first underside | second underside 0.005 |  |

## Extrapolated positions

These lie at the edge of the board, a little outside the controls of every photograph. For each, the controls nearest to it were left out and had to be predicted from the rest across a distance at least as large.

- left outside lane: restored: 0.0084 beyond its controls, 2 controls held out over 0.1892, worst error 0.0037; front: 0.0355 beyond its controls, 2 controls held out over 0.0781, worst error 0.0041.
- light hole 1: restored: 0.0266 beyond its controls, 4 controls held out over 0.1141, worst error 0.0037; rear: 0.0266 beyond its controls, 4 controls held out over 0.1141, worst error 0.0024.
- light hole 2: restored: 0.0298 beyond its controls, 4 controls held out over 0.1141, worst error 0.0037; rear: 0.0302 beyond its controls, 4 controls held out over 0.1141, worst error 0.0024.
- light hole 3: restored: 0.0065 beyond its controls, 2 controls held out over 0.0135, worst error 0.002; rear: 0.0077 beyond its controls, 3 controls held out over 0.043, worst error 0.0017.
- light hole 4: restored: 0.0006 beyond its controls, 2 controls held out over 0.043, worst error 0.002; rear: 0.0012 beyond its controls, 2 controls held out over 0.043, worst error 0.0017.

## Placements

A coil is placed where it acts; its note says where it hangs. The firing contacts of the kicking rubbers and the flipper shafts belong to no PinMAME address and are named in the mechanisms.

| Placement | Part | x | y |
| --- | --- | ---: | ---: |
| `switch.right-drop-1.sensor` | right drop target 1 | 0.719 | 0.348 |
| `switch.left-drop-1.sensor` | left drop target 1 | 0.306 | 0.42 |
| `switch.hole-1.sensor` | hole 1 | 0.204 | 0.143 |
| `switch.right-drop-2.sensor` | right drop target 2 | 0.736 | 0.373 |
| `switch.left-drop-2.sensor` | left drop target 2 | 0.356 | 0.413 |
| `switch.hole-2.sensor` | hole 2 | 0.303 | 0.139 |
| `switch.right-drop-3.sensor` | right drop target 3 | 0.754 | 0.399 |
| `switch.left-drop-3.sensor` | left drop target 3 | 0.407 | 0.409 |
| `switch.hole-3.sensor` | hole 3 | 0.405 | 0.138 |
| `switch.right-drop-4.sensor` | right drop target 4 | 0.772 | 0.424 |
| `switch.a-rollovers.sensor-1` | lane A rear | 0.745 | 0.155 |
| `switch.a-rollovers.sensor-2` | lane A side | 0.877 | 0.404 |
| `switch.ten-point-contacts.sensor-1` | 10-point contact 1 | 0.14 | 0.158 |
| `switch.ten-point-contacts.sensor-2` | 10-point contact 2 | 0.222 | 0.308 |
| `switch.ten-point-contacts.sensor-3` | 10-point contact 3 | 0.311 | 0.384 |
| `switch.ten-point-contacts.sensor-4` | 10-point contact 4 | 0.383 | 0.377 |
| `switch.right-drop-5.sensor` | right drop target 5 | 0.789 | 0.449 |
| `switch.b-rollovers.sensor-1` | lane B rear | 0.836 | 0.161 |
| `switch.b-rollovers.sensor-2` | lane B side | 0.04 | 0.444 |
| `switch.fifty-point-contacts-and-kicking-rubbers.sensor-1` | 50-point contact 1 | 0.52 | 0.134 |
| `switch.fifty-point-contacts-and-kicking-rubbers.sensor-2` | 50-point contact 2 | 0.657 | 0.137 |
| `switch.fifty-point-contacts-and-kicking-rubbers.sensor-3` | 50-point contact 3 | 0.784 | 0.334 |
| `switch.fifty-point-contacts-and-kicking-rubbers.sensor-4` | 50-point contact 4 | 0.85 | 0.55 |
| `switch.fifty-point-contacts-and-kicking-rubbers.sensor-5` | left bank contact | 0.375 | 0.396 |
| `switch.fifty-point-contacts-and-kicking-rubbers.sensor-6` | right bank contact | 0.779 | 0.38 |
| `switch.fifty-point-contacts-and-kicking-rubbers.sensor-7` | left kicking rubber arm | 0.217 | 0.711 |
| `switch.fifty-point-contacts-and-kicking-rubbers.sensor-8` | right kicking rubber arm | 0.739 | 0.69 |
| `switch.rollover-button.sensor` | rollover button | 0.632 | 0.166 |
| `switch.right-return-and-left-outside-rollovers.sensor-1` | left outside lane | 0.039 | 0.711 |
| `switch.right-return-and-left-outside-rollovers.sensor-2` | right return lane | 0.82 | 0.687 |
| `switch.tilt.sensor` | weighted tilt switch | 0.662 | 0.631 |
| `switch.spinning-target.sensor` | spinning target wire hole | 0.225 | 0.352 |
| `switch.left-return-and-right-outside-rollovers.sensor-1` | left return lane | 0.096 | 0.706 |
| `switch.left-return-and-right-outside-rollovers.sensor-2` | right outside lane | 0.877 | 0.692 |
| `switch.outhole.sensor` | outhole kicker slot | 0.572 | 0.949 |
| `switch.top-target.sensor` | top target opening | 0.509 | 0.155 |
| `switch.side-target.sensor` | side target opening | 0.086 | 0.45 |
| `switch.pop-bumpers.sensor-1` | left pop bumper | 0.352 | 0.267 |
| `switch.pop-bumpers.sensor-2` | right pop bumper | 0.627 | 0.255 |
| `coil.hole-2.effect` | hole 2 | 0.303 | 0.139 |
| `coil.holes-1-and-3.effect-1` | hole 1 | 0.204 | 0.143 |
| `coil.holes-1-and-3.effect-2` | hole 3 | 0.405 | 0.138 |
| `coil.left-bank-reset.effect` | left drop target 2 | 0.356 | 0.413 |
| `coil.right-bank-reset.effect` | right drop target 3 | 0.754 | 0.399 |
| `coil.outhole.effect` | outhole kicker slot | 0.572 | 0.949 |
| `lamp.shoot-again.emitter` | insert L3 | 0.458 | 0.852 |
| `lamp.hole-1.emitter` | insert L12 | 0.191 | 0.105 |
| `lamp.hole-2.emitter` | insert L13 | 0.306 | 0.104 |
| `lamp.hole-3.emitter` | insert L14 | 0.417 | 0.102 |
| `lamp.right-drop-1-spot.emitter` | insert L15 | 0.61 | 0.4 |
| `lamp.right-drop-2-spot.emitter` | insert L16 | 0.63 | 0.426 |
| `lamp.right-drop-3-spot.emitter` | insert L17 | 0.645 | 0.452 |
| `lamp.right-drop-4-spot.emitter` | insert L18 | 0.664 | 0.477 |
| `lamp.right-drop-5-spot.emitter` | insert L19 | 0.681 | 0.503 |
| `lamp.top-target-multi-bonus.emitter` | insert L20 | 0.482 | 0.268 |
| `lamp.top-target-advance-multiplier.emitter` | insert L21 | 0.489 | 0.24 |
| `lamp.top-target-special.emitter` | insert L22 | 0.497 | 0.212 |
| `lamp.special.emitter` | insert L23 | 0.237 | 0.487 |
| `lamp.advance-multiplier.emitter` | insert L24 | 0.382 | 0.482 |
| `lamp.multi-bonus.emitter-1` | insert L25 left | 0.041 | 0.484 |
| `lamp.multi-bonus.emitter-2` | insert L25 rear | 0.782 | 0.211 |
| `lamp.multi-bonus.emitter-3` | insert L25 right | 0.815 | 0.511 |
| `lamp.right-extra-ball.emitter` | insert L26 | 0.607 | 0.474 |
| `lamp.left-extra-ball.emitter` | insert L27 | 0.395 | 0.511 |
| `lamp.spinning-target.emitter` | insert L28 | 0.205 | 0.385 |
| `lamp.multiplier-2x.emitter` | insert L29 | 0.466 | 0.716 |
| `lamp.multiplier-3x.emitter` | insert L30 | 0.433 | 0.687 |
| `lamp.multiplier-4x.emitter` | insert L31 | 0.45 | 0.655 |
| `lamp.multiplier-5x.emitter` | insert L32 | 0.417 | 0.625 |
| `lamp.bonus-1000.emitter` | insert L33 | 0.364 | 0.614 |
| `lamp.bonus-2000.emitter` | insert L34 | 0.351 | 0.651 |
| `lamp.bonus-3000.emitter` | insert L35 | 0.358 | 0.688 |
| `lamp.bonus-4000.emitter` | insert L36 | 0.381 | 0.723 |
| `lamp.bonus-5000.emitter` | insert L37 | 0.43 | 0.754 |
| `lamp.bonus-6000.emitter` | insert L38 | 0.507 | 0.747 |
| `lamp.bonus-7000.emitter` | insert L39 | 0.535 | 0.714 |
| `lamp.bonus-8000.emitter` | insert L40 | 0.534 | 0.676 |
| `lamp.bonus-9000.emitter` | insert L41 | 0.52 | 0.639 |
| `lamp.bonus-10000.emitter` | insert L42 | 0.488 | 0.605 |
| `lamp.bonus-20000.emitter` | insert L43 | 0.42 | 0.589 |
| `lamp.score-bonus.emitter` | insert L44 | 0.276 | 0.177 |
| `lamp.right-return-and-left-outside-rollovers.emitter-1` | insert L45 outside | 0.042 | 0.668 |
| `lamp.right-return-and-left-outside-rollovers.emitter-2` | insert L45 return | 0.821 | 0.626 |
| `lamp.left-return-and-right-outside-rollovers.emitter-1` | insert L46 return | 0.097 | 0.656 |
| `lamp.left-return-and-right-outside-rollovers.emitter-2` | insert L46 outside | 0.878 | 0.649 |
| `lamp.pop-bumpers.emitter-1` | left pop bumper | 0.352 | 0.267 |
| `lamp.pop-bumpers.emitter-2` | right pop bumper | 0.627 | 0.255 |
| `lamp.a-rollovers.emitter-1` | insert L49 rear | 0.746 | 0.108 |
| `lamp.a-rollovers.emitter-2` | insert L49 side | 0.871 | 0.48 |
| `lamp.b-rollovers.emitter-1` | insert L50 rear | 0.838 | 0.114 |
| `lamp.b-rollovers.emitter-2` | insert L50 side | 0.148 | 0.42 |
| `lamp.rollover-button.emitter` | rollover button | 0.632 | 0.166 |
| `gi.playboard-illumination.hole-1` | light hole 1 | 0.087 | 0.041 |
| `gi.playboard-illumination.hole-2` | light hole 2 | 0.259 | 0.03 |
| `gi.playboard-illumination.hole-3` | light hole 3 | 0.733 | 0.032 |
| `gi.playboard-illumination.hole-4` | light hole 4 | 0.865 | 0.032 |
| `gi.playboard-illumination.hole-5` | light hole 5 | 0.694 | 0.147 |
| `gi.playboard-illumination.hole-6` | light hole 6 | 0.789 | 0.156 |
| `gi.playboard-illumination.hole-7` | light hole 7 | 0.881 | 0.155 |
| `gi.playboard-illumination.hole-8` | light hole 8 | 0.135 | 0.184 |
| `gi.playboard-illumination.hole-9` | light hole 9 | 0.04 | 0.274 |
| `gi.playboard-illumination.hole-10` | light hole 10 | 0.873 | 0.268 |
| `gi.playboard-illumination.hole-11` | light hole 11 | 0.201 | 0.288 |
| `gi.playboard-illumination.hole-12` | light hole 12 | 0.059 | 0.339 |
| `gi.playboard-illumination.hole-13` | light hole 13 | 0.795 | 0.354 |
| `gi.playboard-illumination.hole-14` | light hole 14 | 0.338 | 0.386 |
| `gi.playboard-illumination.hole-15` | light hole 15 | 0.82 | 0.409 |
| `gi.playboard-illumination.hole-16` | light hole 16 | 0.872 | 0.569 |
| `gi.playboard-illumination.hole-17` | light hole 17 | 0.039 | 0.601 |
| `gi.playboard-illumination.hole-18` | light hole 18 | 0.777 | 0.655 |
| `gi.playboard-illumination.hole-19` | light hole 19 | 0.143 | 0.696 |
| `gi.playboard-illumination.hole-20` | light hole 20 | 0.199 | 0.741 |
| `gi.playboard-illumination.hole-21` | light hole 21 | 0.788 | 0.773 |
| `gi.playboard-illumination.top-target` | top target opening | 0.509 | 0.155 |
| `gi.playboard-illumination.side-target` | side target opening | 0.086 | 0.45 |
| `gi.playboard-illumination.kicker-hole-1` | hole 1 | 0.204 | 0.143 |
| `gi.playboard-illumination.kicker-hole-2` | hole 2 | 0.303 | 0.139 |
| `gi.playboard-illumination.kicker-hole-3` | hole 3 | 0.405 | 0.138 |

## Decision

author_ready: every used playfield device has a placement that was measured on a picture of a real playfield and agrees with at least one other. Every other device has a controlled not-applicable record.
