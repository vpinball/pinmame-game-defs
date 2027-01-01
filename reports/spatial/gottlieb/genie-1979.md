# Genie (Gottlieb, 1979) spatial audit

Retained VPX SHA-256 `4c3490711cc2b4c8417a232f531ea4a64ceedefef950f428c104ffb709576e4a`; script `1827b90b725c7806ea5f17c3de19ec007c74fe0150f7473c236c89a0ea72b417`; 840-file extraction manifest `6f761d4c8b858fee3fb07d2e02e2eef2866809deda1abb32d73d514250d77577`.

Bounds: `left=0 top=0 right=1116 bottom=2186`. Coordinates are x/1116 and y/2186.

79 devices have 145 placements; 165 devices have a controlled `not_applicable` record.

## Method

The table stretches a picture of a real board over its whole playfield, so that inserts, slots and star buttons read in it have table coordinates directly. Photographs of two other bare boards from above and of the back of another one are fitted to those readings ([tool](../../../tools/playfield_register.py), [seed](../../../tools/seeds/gottlieb/genie-1979-photo-register.json)). The fits: first board 58 controls, residual at most 0.0054, each predicted by the others within 0.0061; back 50 controls, residual at most 0.0072, each predicted by the others within 0.0094; second board 59 controls, residual at most 0.0037, each predicted by the others within 0.0047. Holes that the table's picture shows badly or covers, among them all round holes, contact holes, flipper shafts, bumper openings and slot ends, are measured on a bare board instead. Each position has to agree with at least one more board within 0.015.

Two parts hang below: the weighted tilt switch and the coil of the kicking rubber. They are measured on two photographs of undersides, fitted to the positions above ([seed](../../../tools/seeds/gottlieb/genie-1979-photo-register-below.json)): second underside 8 controls, residual at most 0.0052, each predicted by the others within 0.0129; first underside 20 controls, residual at most 0.0075, each predicted by the others within 0.0119.

A second reader, who did not know the first readings, read all light and contact holes and the flipper shafts again on both boards from above: 77 reads, mean difference 0.0007, largest 0.0022.

The table's own objects are compared as well, so that no number can change places: a rollover, insert, button, bumper or the kickout hole has to stand within 0.01 of the part, a standup target's or the spinning target's object and a flipper's pivot within 0.035. Those last stand off on purpose: the record places the hole or the shaft.

The eleven drop targets stand at the table's objects. They have to lie in order between the measured ends of their slot and within 0.015 of its line.

## Positions

`*` marks a check whose photograph has no controls all round the part. A position for which that is so everywhere is an extrapolation; its figures follow below.

| Part | x | y | Measured on | Checked on | Table object |
| --- | ---: | ---: | --- | --- | ---: |
| 10-point contact hole 1 | 0.469 | 0.129 | first board | second board 0.0003, back 0.0002 |  |
| 10-point contact hole 2 | 0.56 | 0.309 | first board | second board 0.0019, back 0.002 |  |
| 10-point contact hole 3 | 0.637 | 0.314 | first board | second board 0.0015, back 0.0019 |  |
| 10-point contact hole 4 | 0.813 | 0.313 | first board | second board 0.0018, back 0.0026 |  |
| 10-point contact hole 5 | 0.846 | 0.314 | first board | second board 0.0015 |  |
| 10-point contact hole 6 | 0.066 | 0.592 | first board | second board 0.0014, back 0.0025 * |  |
| 10-point contact hole 7 | 0.763 | 0.576 | first board | second board 0.0025, back 0.0018 |  |
| bottom bumper | 0.18 | 0.572 | first board | second board 0.0015, back 0.0021 | 0.0029 |
| centre target opening | 0.363 | 0.359 | first board | second board 0.0026, back 0.0016 | 0.001 |
| four-target bank notch | 0.592 | 0.339 | first board | second board 0.0022, back 0.0027 |  |
| four-target bank opening, left end | 0.498 | 0.354 | first board | second board 0.0034, back 0.0039 |  |
| four-target bank opening, right end | 0.686 | 0.353 | first board | second board 0.0026, back 0.0028 |  |
| insert L10 | 0.095 | 0.431 | table's picture | first board 0.0007, second board 0.0018, back 0.0001 | 0.0011 |
| insert L11 | 0.093 | 0.186 | table's picture | first board 0.0052 *, second board 0.0032 *, back 0.0036 * | 0.0007 |
| insert L12 | 0.216 | 0.135 | table's picture | first board 0.0024 *, second board 0.0012 *, back 0.0003 * | 0.0004 |
| insert L13 | 0.675 | 0.069 | table's picture | first board 0.0017, second board 0.0012 *, back 0.0012 | 0.0039 |
| insert L14 | 0.754 | 0.07 | table's picture | first board 0.0005 *, second board 0.0024 *, back 0.0015 * | 0.0012 |
| insert L15 | 0.594 | 0.069 | table's picture | first board 0.001 *, second board 0.0018, back 0.0018 * | 0.0029 |
| insert L16 | 0.514 | 0.07 | table's picture | first board 0.0027 *, second board 0.0021 *, back 0.0019 * | 0.0066 |
| insert L17 | 0.798 | 0.441 | table's picture | first board 0.0022, second board 0.0018, back 0.0007 | 0.0014 |
| insert L18 | 0.842 | 0.206 | table's picture | first board 0.0014, second board 0.001, back 0.0014 | 0.0002 |
| insert L19 | 0.481 | 0.587 | table's picture | first board 0.0021, second board 0.0012, back 0.0018 | 0.0021 |
| insert L20 | 0.461 | 0.617 | table's picture | first board 0.0033, second board 0.0016, back 0.0016 | 0.0005 |
| insert L21 | 0.423 | 0.677 | table's picture | first board 0.0041, second board 0.0022, back 0.0019 | 0.0004 |
| insert L22 | 0.442 | 0.646 | table's picture | first board 0.003, second board 0.0011, back 0.0016 | 0.0022 |
| insert L23 | 0.461 | 0.745 | table's picture | first board 0.0029, second board 0.0023, back 0.0019 | 0.0006 |
| insert L24 | 0.474 | 0.725 | table's picture | first board 0.0028, second board 0.0021, back 0.0015 | 0.0005 |
| insert L25 | 0.485 | 0.705 | table's picture | first board 0.0031, second board 0.002, back 0.0017 | 0.0013 |
| insert L26 | 0.499 | 0.686 | table's picture | first board 0.0033, second board 0.0024, back 0.0015 | 0.0012 |
| insert L27 | 0.512 | 0.666 | table's picture | first board 0.0025, second board 0.0016, back 0.0023 | 0.0002 |
| insert L28 | 0.525 | 0.646 | table's picture | first board 0.0025, second board 0.0019, back 0.0011 | 0.001 |
| insert L29 | 0.538 | 0.626 | table's picture | first board 0.0028, second board 0.0026, back 0.0028 | 0.0015 |
| insert L30 | 0.549 | 0.607 | table's picture | first board 0.0024, second board 0.0016, back 0.0014 | 0.0019 |
| insert L31 | 0.562 | 0.587 | table's picture | first board 0.0022, second board 0.0019, back 0.0015 | 0.0021 |
| insert L32 | 0.556 | 0.531 | table's picture | first board 0.0006, second board 0.0005, back 0.0009 | 0.0012 |
| insert L33 | 0.629 | 0.546 | table's picture | first board 0.0029, second board 0.0025, back 0.0025 | 0.0011 |
| insert L36 | 0.75 | 0.41 | table's picture | first board 0.0022, second board 0.0018, back 0.0025 | 0.001 |
| insert L4 | 0.462 | 0.809 | table's picture | first board 0.0021, second board 0.0008, back 0.0036 * | 0.0006 |
| insert L5 | 0.458 | 0.372 | table's picture | first board 0.0021, second board 0.0009, back 0.0007 | 0.0021 |
| insert L6 | 0.594 | 0.415 | table's picture | first board 0.0023, second board 0.0016, back 0.0013 | 0.0012 |
| insert L7 | 0.215 | 0.431 | table's picture | first board 0.0033, second board 0.0024, back 0.0033 | 0.0005 |
| insert L8 | 0.155 | 0.431 | table's picture | first board 0.0025, second board 0.0012, back 0.0016 | 0.0004 |
| insert L9 | 0.033 | 0.431 | table's picture | first board 0.0017, second board 0.0013, back 0.0007 | 0.0007 |
| kicking rubber arm slot | 0.271 | 0.685 | first board | second board 0.0026, back 0.0015 |  |
| kicking rubber contact hole, front | 0.285 | 0.713 | first board | second board 0.0021, back 0.0016 |  |
| kicking rubber contact hole, rear | 0.259 | 0.664 | first board | second board 0.0016, back 0.0023 |  |
| kickout hole | 0.848 | 0.148 | table's picture | first board 0.0026 *, second board 0.0025 *, back 0.0016 * | 0.0017 |
| lane 10A | 0.515 | 0.119 | table's picture | first board 0.0022, second board 0.0015, back 0.0003 | 0.0013 |
| lane 10B | 0.034 | 0.478 | table's picture | first board 0.0021 *, second board 0.0015, back 0.0029 * | 0.001 |
| lane 11A | 0.595 | 0.12 | table's picture | first board 0.0006, second board 0.0015, back 0.0008 | 0.0013 |
| lane 11B | 0.094 | 0.477 | table's picture | first board 0.0026, second board 0.0025, back 0.0018 | 0.0008 |
| lane 13A | 0.678 | 0.12 | table's picture | first board 0.0013, second board 0.0028, back 0.0033 | 0.0018 |
| lane 13B | 0.154 | 0.477 | table's picture | first board 0.0052, second board 0.0038, back 0.0027 | 0.0011 |
| lane 14A | 0.755 | 0.12 | table's picture | first board 0.0006, second board 0.0014, back 0.0008 | 0.0025 |
| lane 14B | 0.215 | 0.478 | table's picture | first board 0.0056, second board 0.0036, back 0.0025 | 0.0006 |
| lane 54A | 0.163 | 0.654 | table's picture | first board 0.0005, second board 0.0019 | 0.0009 |
| lane 54B | 0.887 | 0.581 | table's picture | first board 0.0031, second board 0.0014, back 0.0024 * | 0.0011 |
| lane 63A | 0.885 | 0.292 | table's picture | first board 0.0018 *, second board 0.0008 * | 0.0018 |
| lane 63B | 0.034 | 0.293 | table's picture | first board 0.0044 *, second board 0.0013 *, back 0.0019 * | 0.0007 |
| lane 63C | 0.833 | 0.569 | table's picture | first board 0.0021, second board 0.0007, back 0.0028 | 0.0023 |
| lane 73A | 0.125 | 0.723 | table's picture | first board 0.0061 *, second board 0.0017 | 0.0012 |
| lane 73B | 0.887 | 0.687 | table's picture | first board 0.0054 *, second board 0.0039 *, back 0.0094 * | 0.0008 |
| left target hole | 0.029 | 0.155 | first board | second board 0.0023 *, back 0.0045 * | 0.0169 |
| light hole 1 | 0.143 | 0.024 | second board | back 0.0031 * |  |
| light hole 10 | 0.074 | 0.29 | first board | second board 0.0031 |  |
| light hole 11 | 0.409 | 0.292 | first board | second board 0.0012, back 0.0012 |  |
| light hole 12 | 0.593 | 0.312 | first board | second board 0.0016, back 0.002 |  |
| light hole 13 | 0.062 | 0.479 | first board | second board 0.0028 |  |
| light hole 14 | 0.124 | 0.48 | first board | second board 0.0029 |  |
| light hole 15 | 0.188 | 0.481 | first board | second board 0.0023 |  |
| light hole 16 | 0.259 | 0.482 | first board | second board 0.0033 |  |
| light hole 17 | 0.886 | 0.486 | first board | second board 0.001 |  |
| light hole 18 | 0.785 | 0.555 | first board | second board 0.0019 |  |
| light hole 19 | 0.765 | 0.606 | first board | second board 0.0019 |  |
| light hole 2 | 0.232 | 0.025 | second board | back 0.0023 * |  |
| light hole 20 | 0.123 | 0.654 | first board | second board 0.0028, back 0.0011 * |  |
| light hole 21 | 0.203 | 0.654 | first board | second board 0.0016, back 0.0021 |  |
| light hole 22 | 0.247 | 0.714 | first board | second board 0.0012, back 0.0025 |  |
| light hole 23 | 0.08 | 0.723 | first board | second board 0.0048, back 0.0024 * |  |
| light hole 24 | 0.162 | 0.731 | first board | second board 0.0011, back 0.0025 * |  |
| light hole 25 | 0.856 | 0.689 | first board | second board 0.0015 |  |
| light hole 3 | 0.322 | 0.026 | second board | back 0.0026 * |  |
| light hole 4 | 0.045 | 0.121 | first board | second board 0.001 *, back 0.0018 * |  |
| light hole 5 | 0.475 | 0.113 | first board | second board 0.0004, back 0.0008 |  |
| light hole 6 | 0.555 | 0.114 | first board | second board 0.0008, back 0.0013 |  |
| light hole 7 | 0.635 | 0.115 | first board | second board 0.0007, back 0.0009 |  |
| light hole 8 | 0.716 | 0.115 | first board | second board 0.0009, back 0.0008 |  |
| light hole 9 | 0.794 | 0.115 | first board | second board 0.0015, back 0.0015 |  |
| lower left flipper shaft | 0.321 | 0.811 | first board | second board 0.0038, back 0.0007 * | 0.0127 |
| lower right flipper shaft | 0.595 | 0.812 | first board | second board 0.0027, back 0.0018 * | 0.028 |
| lower right target hole | 0.883 | 0.406 | table's picture | first board 0.0012, second board 0.0017, back 0.0009 * | 0.0117 |
| outhole opening, left arm | 0.472 | 0.928 | second board | back 0.0044 * |  |
| outhole opening, right part | 0.582 | 0.925 | second board | back 0.005 * |  |
| right middle flipper shaft | 0.725 | 0.695 | first board | second board 0.002, back 0.0029 | 0.0086 |
| seven-target bank opening, left end | 0.072 | 0.054 | second board | back 0.002 * |  |
| seven-target bank opening, right end | 0.396 | 0.056 | second board | back 0.0009 * |  |
| seven-target bank, left notch | 0.162 | 0.04 | second board | back 0.0022 * |  |
| seven-target bank, right notch | 0.303 | 0.04 | second board | back 0.0029 * |  |
| spinning target hole | 0.504 | 0.332 | first board | second board 0.0019, back 0.0021 | 0.0325 |
| star button 1 | 0.168 | 0.194 | table's picture | first board 0.0012, second board 0.0019, back 0.0005 | 0.001 |
| star button 2 | 0.21 | 0.274 | table's picture | first board 0.0013, second board 0.001, back 0.0019 | 0.0018 |
| star button 3 | 0.254 | 0.356 | table's picture | first board 0.0036, second board 0.0017, back 0.0026 | 0.0025 |
| star button 4 | 0.207 | 0.731 | table's picture | first board 0.002, second board 0.0025, back 0.0011 * | 0.0005 |
| star button 5 | 0.815 | 0.679 | table's picture | first board 0.0028, second board 0.0023 | 0.0008 |
| top left bumper | 0.525 | 0.225 | first board | second board 0.0016, back 0.0008 | 0.0039 |
| top right bumper | 0.712 | 0.21 | first board | second board 0.0014, back 0.0019 | 0.0029 |
| upper left flipper shaft | 0.111 | 0.327 | first board | second board 0.0027, back 0.0025 | 0.0018 |
| upper right flipper shaft | 0.371 | 0.331 | first board | second board 0.0025, back 0.0021 | 0.0082 |
| upper right target hole | 0.832 | 0.37 | table's picture | first board 0.0019, second board 0.0016, back 0.0029 | 0.0086 |
| kicking rubber coil | 0.316 | 0.673 | first underside | second underside 0.0109 |  |
| weighted tilt switch | 0.666 | 0.635 | first underside | second underside 0.0054 |  |

## Extrapolated positions

These lie at the edge of the board, a little outside the controls of every photograph. For each, the controls nearest to it were left out and had to be predicted from the rest across a distance at least as large.

- 10-point contact hole 6: above: 0.01 beyond its controls, 2 controls held out over 0.0674, worst error 0.0064; second: 0 beyond its controls, largest leave-one-out error 0.0047.
- insert L11: above: 0.0469 beyond its controls, 3 controls held out over 0.1126, worst error 0.0062; second: 0.0443 beyond its controls, 3 controls held out over 0.1126, worst error 0.0028.
- insert L12: above: 0.0191 beyond its controls, 2 controls held out over 0.0515, worst error 0.0057; second: 0.0177 beyond its controls, 2 controls held out over 0.0515, worst error 0.0034.
- insert L14: above: 0.0324 beyond its controls, 6 controls held out over 0.1043, worst error 0.0028; second: 0.0328 beyond its controls, 6 controls held out over 0.1043, worst error 0.0029.
- insert L16: above: 0.0139 beyond its controls, 3 controls held out over 0.029, worst error 0.0027; second: 0.0126 beyond its controls, 2 controls held out over 0.0258, worst error 0.0019.
- kickout hole: above: 0.0391 beyond its controls, 5 controls held out over 0.0918, worst error 0.0022; second: 0.0386 beyond its controls, 5 controls held out over 0.0918, worst error 0.0029.
- lane 63A: above: 0.0195 beyond its controls, 3 controls held out over 0.0711, worst error 0.003; second: 0.018 beyond its controls, 2 controls held out over 0.0366, worst error 0.0024.
- lane 63B: above: 0.036 beyond its controls, 3 controls held out over 0.0742, worst error 0.0064; second: 0.032 beyond its controls, 2 controls held out over 0.0716, worst error 0.0036.
- lane 73B: above: 0.0648 beyond its controls, 3 controls held out over 0.1512, worst error 0.009; second: 0.0634 beyond its controls, 3 controls held out over 0.1512, worst error 0.0061.
- left target hole: above: 0.0709 beyond its controls, 5 controls held out over 0.146, worst error 0.0073; second: 0.0709 beyond its controls, 5 controls held out over 0.146, worst error 0.0047.
- light hole 1: second: 0.1301 beyond its controls, 18 controls held out over 0.2676, worst error 0.009; back: 0.1301 beyond its controls, 18 controls held out over 0.2676, worst error 0.0098.
- light hole 2: second: 0.1039 beyond its controls, 13 controls held out over 0.22, worst error 0.0056; back: 0.1039 beyond its controls, 13 controls held out over 0.22, worst error 0.0061.
- light hole 23: above: 0.042 beyond its controls, 7 controls held out over 0.1176, worst error 0.0074; second: 0 beyond its controls, largest leave-one-out error 0.0047.
- light hole 3: second: 0.084 beyond its controls, 13 controls held out over 0.22, worst error 0.0056; back: 0.084 beyond its controls, 13 controls held out over 0.22, worst error 0.0061.
- light hole 4: above: 0.081 beyond its controls, 6 controls held out over 0.1732, worst error 0.0075; second: 0.081 beyond its controls, 6 controls held out over 0.1732, worst error 0.0042.
- outhole opening, left arm: second: 0.0891 beyond its controls, 10 controls held out over 0.188, worst error 0.0071; back: 0.1236 beyond its controls, 17 controls held out over 0.2476, worst error 0.0125.
- outhole opening, right part: second: 0.0944 beyond its controls, 12 controls held out over 0.1972, worst error 0.0078; back: 0.1493 beyond its controls, 20 controls held out over 0.3462, worst error 0.0113.
- seven-target bank opening, left end: second: 0.1299 beyond its controls, 18 controls held out over 0.2676, worst error 0.009; back: 0.1299 beyond its controls, 18 controls held out over 0.2676, worst error 0.0098.
- seven-target bank opening, right end: second: 0.0389 beyond its controls, 6 controls held out over 0.0874, worst error 0.0037; back: 0.0389 beyond its controls, 6 controls held out over 0.0874, worst error 0.0036.
- seven-target bank, left notch: second: 0.1083 beyond its controls, 13 controls held out over 0.22, worst error 0.0056; back: 0.1083 beyond its controls, 13 controls held out over 0.22, worst error 0.0061.
- seven-target bank, right notch: second: 0.074 beyond its controls, 13 controls held out over 0.22, worst error 0.0056; back: 0.074 beyond its controls, 13 controls held out over 0.22, worst error 0.0061.

## Comparison with the factory's location drawing

Printed page 5 of the manual draws the playfield with numbered lamps and switches. The drawing is a sketch and no source of a coordinate, but it shows which number belongs where. 65 symbols read on it, fitted to the placements, each stand within 0.02 of the part with that number and nearer to it than to any other of them. The largest differences:

- sw61: 0.0158
- sw74: 0.0134
- sw60: 0.0111
- insert L33: 0.01
- insert L32: 0.0092

## Drop targets

| Table object | x | y | Distance from the slot's line |
| --- | ---: | ---: | ---: |
| sw20 | 0.536626 | 0.350011 | 0.0038 |
| sw21 | 0.578069 | 0.349783 | 0.0038 |
| sw23 | 0.621528 | 0.349668 | 0.0037 |
| sw24 | 0.663418 | 0.34944 | 0.0037 |
| sw30 | 0.103383 | 0.060327 | 0.0061 |
| sw31 | 0.187388 | 0.05987 | 0.0052 |
| sw60 | 0.27901 | 0.059641 | 0.0044 |
| sw61 | 0.367047 | 0.059755 | 0.0039 |
| sw70 | 0.144825 | 0.059984 | 0.0055 |
| sw71 | 0.233311 | 0.059984 | 0.005 |
| sw74 | 0.323365 | 0.059641 | 0.0041 |

## Placements

A coil is placed where it acts or beside which part it hangs; its note says which.

| Placement | Part | x | y |
| --- | --- | ---: | ---: |
| `switch.tilt.sensor` | weighted tilt switch | 0.666 | 0.635 |
| `switch.a-rollovers.sensor-1` | lane 10A | 0.515 | 0.119 |
| `switch.a-rollovers.sensor-2` | lane 10B | 0.034 | 0.478 |
| `switch.b-rollovers.sensor-1` | lane 11A | 0.595 | 0.12 |
| `switch.b-rollovers.sensor-2` | lane 11B | 0.094 | 0.477 |
| `switch.c-rollovers.sensor-1` | lane 13A | 0.678 | 0.12 |
| `switch.c-rollovers.sensor-2` | lane 13B | 0.154 | 0.477 |
| `switch.d-rollovers.sensor-1` | lane 14A | 0.755 | 0.12 |
| `switch.d-rollovers.sensor-2` | lane 14B | 0.215 | 0.478 |
| `switch.yellow-drop-1.sensor` | sw20 | 0.536626 | 0.350011 |
| `switch.yellow-drop-2.sensor` | sw21 | 0.578069 | 0.349783 |
| `switch.yellow-drop-3.sensor` | sw23 | 0.621528 | 0.349668 |
| `switch.yellow-drop-4.sensor` | sw24 | 0.663418 | 0.34944 |
| `switch.red-drop-1.sensor` | sw30 | 0.103383 | 0.060327 |
| `switch.red-drop-3.sensor` | sw31 | 0.187388 | 0.05987 |
| `switch.spinning-target.sensor` | spinning target hole | 0.504 | 0.332 |
| `switch.special-target.sensor` | lower right target hole | 0.883 | 0.406 |
| `switch.kickout-hole.sensor` | kickout hole | 0.848 | 0.148 |
| `switch.bottom-pop-bumper.sensor` | bottom bumper | 0.18 | 0.572 |
| `switch.left-extra-ball-target.sensor` | left target hole | 0.029 | 0.155 |
| `switch.ten-point-contacts.sensor-1` | 10-point contact hole 1 | 0.469 | 0.129 |
| `switch.ten-point-contacts.sensor-2` | 10-point contact hole 2 | 0.56 | 0.309 |
| `switch.ten-point-contacts.sensor-3` | 10-point contact hole 3 | 0.637 | 0.314 |
| `switch.ten-point-contacts.sensor-4` | 10-point contact hole 4 | 0.813 | 0.313 |
| `switch.ten-point-contacts.sensor-5` | 10-point contact hole 5 | 0.846 | 0.314 |
| `switch.ten-point-contacts.sensor-6` | 10-point contact hole 6 | 0.066 | 0.592 |
| `switch.ten-point-contacts.sensor-7` | 10-point contact hole 7 | 0.763 | 0.576 |
| `switch.ten-point-contacts.sensor-8` | seven-target bank, left notch | 0.162 | 0.04 |
| `switch.ten-point-contacts.sensor-9` | seven-target bank, right notch | 0.303 | 0.04 |
| `switch.ten-point-contacts.sensor-10` | four-target bank notch | 0.592 | 0.339 |
| `switch.right-extra-ball-target.sensor` | upper right target hole | 0.832 | 0.37 |
| `switch.top-buttons-and-bumpers.sensor-1` | star button 1 | 0.168 | 0.194 |
| `switch.top-buttons-and-bumpers.sensor-2` | star button 2 | 0.21 | 0.274 |
| `switch.top-buttons-and-bumpers.sensor-3` | star button 3 | 0.254 | 0.356 |
| `switch.top-buttons-and-bumpers.sensor-4` | top left bumper | 0.525 | 0.225 |
| `switch.top-buttons-and-bumpers.sensor-5` | top right bumper | 0.712 | 0.21 |
| `switch.3000-point-rollovers.sensor-1` | lane 54A | 0.163 | 0.654 |
| `switch.3000-point-rollovers.sensor-2` | lane 54B | 0.887 | 0.581 |
| `switch.red-drop-5.sensor` | sw60 | 0.27901 | 0.059641 |
| `switch.red-drop-7.sensor` | sw61 | 0.367047 | 0.059755 |
| `switch.500-point-rollovers-center-target.sensor-1` | lane 63A | 0.885 | 0.292 |
| `switch.500-point-rollovers-center-target.sensor-2` | lane 63B | 0.034 | 0.293 |
| `switch.500-point-rollovers-center-target.sensor-3` | lane 63C | 0.833 | 0.569 |
| `switch.500-point-rollovers-center-target.sensor-4` | centre target opening | 0.363 | 0.359 |
| `switch.bottom-rollover-buttons.sensor-1` | star button 4 | 0.207 | 0.731 |
| `switch.bottom-rollover-buttons.sensor-2` | star button 5 | 0.815 | 0.679 |
| `switch.outhole.sensor` | outhole opening, left arm | 0.472 | 0.928 |
| `switch.white-drop-2.sensor` | sw70 | 0.144825 | 0.059984 |
| `switch.white-drop-4.sensor` | sw71 | 0.233311 | 0.059984 |
| `switch.outside-rollovers.sensor-1` | lane 73A | 0.125 | 0.723 |
| `switch.outside-rollovers.sensor-2` | lane 73B | 0.887 | 0.687 |
| `switch.white-drop-6.sensor` | sw74 | 0.323365 | 0.059641 |
| `switch.kicking-rubber.sensor-1` | kicking rubber contact hole, rear | 0.259 | 0.664 |
| `switch.kicking-rubber.sensor-2` | kicking rubber contact hole, front | 0.285 | 0.713 |
| `switch.top-left-pop-bumper-firing.sensor` | top left bumper | 0.525 | 0.225 |
| `switch.top-right-pop-bumper-firing.sensor` | top right bumper | 0.712 | 0.21 |
| `switch.bottom-pop-bumper-firing.sensor` | bottom bumper | 0.18 | 0.572 |
| `switch.top-left-flipper-feed.sensor` | lower left flipper shaft | 0.321 | 0.811 |
| `switch.top-right-flipper-feed.sensor` | lower right flipper shaft | 0.595 | 0.812 |
| `switch.left-flippers-end-of-stroke.sensor-1` | lower left flipper shaft | 0.321 | 0.811 |
| `switch.left-flippers-end-of-stroke.sensor-2` | upper left flipper shaft | 0.111 | 0.327 |
| `switch.right-flippers-end-of-stroke.sensor-1` | lower right flipper shaft | 0.595 | 0.812 |
| `switch.right-flippers-end-of-stroke.sensor-2` | right middle flipper shaft | 0.725 | 0.695 |
| `switch.right-flippers-end-of-stroke.sensor-3` | upper right flipper shaft | 0.371 | 0.331 |
| `coil.outhole.effect` | outhole opening, left arm | 0.472 | 0.928 |
| `coil.kickout-hole.effect` | kickout hole | 0.848 | 0.148 |
| `coil.yellow-bank-reset.effect` | four-target bank opening, right end | 0.686 | 0.353 |
| `coil.red-white-bank-reset.effect-1` | seven-target bank opening, left end | 0.072 | 0.054 |
| `coil.red-white-bank-reset.effect-2` | seven-target bank opening, right end | 0.396 | 0.056 |
| `coil.right-flippers.effect-1` | lower right flipper shaft | 0.595 | 0.812 |
| `coil.right-flippers.effect-2` | right middle flipper shaft | 0.725 | 0.695 |
| `coil.right-flippers.effect-3` | upper right flipper shaft | 0.371 | 0.331 |
| `coil.left-flippers.effect-1` | lower left flipper shaft | 0.321 | 0.811 |
| `coil.left-flippers.effect-2` | upper left flipper shaft | 0.111 | 0.327 |
| `lamp.shoot-again.emitter` | insert L4 | 0.462 | 0.809 |
| `lamp.spinning-target.emitter` | insert L5 | 0.458 | 0.372 |
| `lamp.advance-multiplier.emitter` | insert L6 | 0.594 | 0.415 |
| `lamp.left-d-rollover.emitter` | insert L7 | 0.215 | 0.431 |
| `lamp.left-c-rollover.emitter` | insert L8 | 0.155 | 0.431 |
| `lamp.left-a-rollover.emitter` | insert L9 | 0.033 | 0.431 |
| `lamp.left-b-rollover.emitter` | insert L10 | 0.095 | 0.431 |
| `lamp.left-extra-ball.emitter` | insert L11 | 0.093 | 0.186 |
| `lamp.white-targets-5000.emitter` | insert L12 | 0.216 | 0.135 |
| `lamp.top-c-rollover.emitter` | insert L13 | 0.675 | 0.069 |
| `lamp.top-d-rollover.emitter` | insert L14 | 0.754 | 0.07 |
| `lamp.top-b-rollover.emitter` | insert L15 | 0.594 | 0.069 |
| `lamp.top-a-rollover.emitter` | insert L16 | 0.514 | 0.07 |
| `lamp.special.emitter` | insert L17 | 0.798 | 0.441 |
| `lamp.score-bonus.emitter` | insert L18 | 0.842 | 0.206 |
| `lamp.bonus-5x.emitter` | insert L19 | 0.481 | 0.587 |
| `lamp.bonus-4x.emitter` | insert L20 | 0.461 | 0.617 |
| `lamp.bonus-2x.emitter` | insert L21 | 0.423 | 0.677 |
| `lamp.bonus-3x.emitter` | insert L22 | 0.442 | 0.646 |
| `lamp.bonus-1000.emitter` | insert L23 | 0.461 | 0.745 |
| `lamp.bonus-2000.emitter` | insert L24 | 0.474 | 0.725 |
| `lamp.bonus-3000.emitter` | insert L25 | 0.485 | 0.705 |
| `lamp.bonus-4000.emitter` | insert L26 | 0.499 | 0.686 |
| `lamp.bonus-5000.emitter` | insert L27 | 0.512 | 0.666 |
| `lamp.bonus-6000.emitter` | insert L28 | 0.525 | 0.646 |
| `lamp.bonus-7000.emitter` | insert L29 | 0.538 | 0.626 |
| `lamp.bonus-8000.emitter` | insert L30 | 0.549 | 0.607 |
| `lamp.bonus-9000.emitter` | insert L31 | 0.562 | 0.587 |
| `lamp.bonus-10000.emitter` | insert L32 | 0.556 | 0.531 |
| `lamp.bonus-20000.emitter` | insert L33 | 0.629 | 0.546 |
| `lamp.right-extra-ball.emitter` | insert L36 | 0.75 | 0.41 |
| `coil.kicking-rubber.effect` | kicking rubber arm slot | 0.271 | 0.685 |
| `coil.top-left-pop-bumper.effect` | top left bumper | 0.525 | 0.225 |
| `coil.top-right-pop-bumper.effect` | top right bumper | 0.712 | 0.21 |
| `coil.bottom-pop-bumper.effect` | bottom bumper | 0.18 | 0.572 |
| `gi.playfield.hole-1` | light hole 1 | 0.143 | 0.024 |
| `gi.playfield.hole-2` | light hole 2 | 0.232 | 0.025 |
| `gi.playfield.hole-3` | light hole 3 | 0.322 | 0.026 |
| `gi.playfield.hole-4` | light hole 4 | 0.045 | 0.121 |
| `gi.playfield.hole-5` | light hole 5 | 0.475 | 0.113 |
| `gi.playfield.hole-6` | light hole 6 | 0.555 | 0.114 |
| `gi.playfield.hole-7` | light hole 7 | 0.635 | 0.115 |
| `gi.playfield.hole-8` | light hole 8 | 0.716 | 0.115 |
| `gi.playfield.hole-9` | light hole 9 | 0.794 | 0.115 |
| `gi.playfield.hole-10` | light hole 10 | 0.074 | 0.29 |
| `gi.playfield.hole-11` | light hole 11 | 0.409 | 0.292 |
| `gi.playfield.hole-12` | light hole 12 | 0.593 | 0.312 |
| `gi.playfield.hole-13` | light hole 13 | 0.062 | 0.479 |
| `gi.playfield.hole-14` | light hole 14 | 0.124 | 0.48 |
| `gi.playfield.hole-15` | light hole 15 | 0.188 | 0.481 |
| `gi.playfield.hole-16` | light hole 16 | 0.259 | 0.482 |
| `gi.playfield.hole-17` | light hole 17 | 0.886 | 0.486 |
| `gi.playfield.hole-18` | light hole 18 | 0.785 | 0.555 |
| `gi.playfield.hole-19` | light hole 19 | 0.765 | 0.606 |
| `gi.playfield.hole-20` | light hole 20 | 0.123 | 0.654 |
| `gi.playfield.hole-21` | light hole 21 | 0.203 | 0.654 |
| `gi.playfield.hole-22` | light hole 22 | 0.247 | 0.714 |
| `gi.playfield.hole-23` | light hole 23 | 0.08 | 0.723 |
| `gi.playfield.hole-24` | light hole 24 | 0.162 | 0.731 |
| `gi.playfield.hole-25` | light hole 25 | 0.856 | 0.689 |
| `gi.playfield.star-button-1` | star button 1 | 0.168 | 0.194 |
| `gi.playfield.star-button-2` | star button 2 | 0.21 | 0.274 |
| `gi.playfield.star-button-3` | star button 3 | 0.254 | 0.356 |
| `gi.playfield.star-button-4` | star button 4 | 0.207 | 0.731 |
| `gi.playfield.star-button-5` | star button 5 | 0.815 | 0.679 |
| `gi.playfield.special-target` | lower right target hole | 0.883 | 0.406 |
| `gi.playfield.right-extra-ball-target` | upper right target hole | 0.832 | 0.37 |
| `gi.playfield.kickout-hole` | kickout hole | 0.848 | 0.148 |
| `gi.playfield.bottom-pop-bumper` | bottom bumper | 0.18 | 0.572 |
| `gi.playfield.top-left-pop-bumper` | top left bumper | 0.525 | 0.225 |
| `gi.playfield.top-right-pop-bumper` | top right bumper | 0.712 | 0.21 |

## Decision

author_ready: every used playfield device has a placement that was measured on a picture of a real playfield and agrees with at least one other, or, for the drop targets, stands in order inside a slot measured so. Every other device has a controlled not-applicable record.
