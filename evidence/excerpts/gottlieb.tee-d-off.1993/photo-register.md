# Playfield positions from photographs and drawings

The retained table shows a picture of the playfield of 2025 x 4600 pixels over its 952 x 2162 units. A pixel divided by that size is a table coordinate. Seven photographs and three location drawings of the manual are fitted to this picture, each by one homography. The reads, controls and checks are in `tools/seeds/gottlieb/tee-d-off-1993-photo-register.json`; `tools/playfield_register.py` evaluates them. The limit for two pictures of one part is 0.02.

| Page | What it shows | Controls | Largest residual | Largest leave-one-out miss |
| --- | --- | --- | --- | --- |
| bare-playfield | A restored board without parts | 64 | 0.0059 | 0.0061 |
| manual-lamp-drawing | Location drawing of the lamps, printed page 66 | 42 | 0.0063 | 0.0097 |
| manual-parts-drawing | Location drawing of the parts, printed page 67 | 38 | 0.005 | 0.0057 |
| manual-switch-drawing | Location drawing of the switches, printed page 65 | 35 | 0.005 | 0.0057 |
| overhead-1 | A complete machine, sale ad 189720 | 55 | 0.0059 | 0.0075 |
| rear-left-1 | Rear left of a complete machine | 9 | 0.0024 | 0.0133 |
| right-lane-1 | Right lane of the restored board | 11 | 0.0029 | 0.0036 |
| right-lane-2 | The same, second picture | 7 | 0.0016 | 0.0078 |
| table-picture | The table's picture of the playfield | frame |  |  |
| underside-1 | Wired underside, sale ad 185656 | 21 | 0.0074 | 0.009 |
| underside-2 | Wired underside, sale ad 225575 | 35 | 0.0079 | 0.0093 |

The controls are inserts, slots, holes and corners of the artwork. The register holds 122 positions. Nearly all are read on the table's picture and checked on photographs of other boards, mostly the restored one. The manual's drawings only check a position where they draw the part itself; a printed number does not count.

## Differences from the table's objects

These parts lie more than 0.005 from the table's object and take the measured place:

| Part | Table object | Distance |
| --- | --- | --- |
| lamp-11 | l11 | 0.0111 |
| right-bullseye | sw32 | 0.0100 |
| drop-target-3 | dt4 | 0.0086 |
| lamp-52 | l52 | 0.0085 |
| lamp-53 | l53 | 0.0076 |
| lamp-51 | l51 | 0.0070 |
| drop-target-5 | dt3 | 0.0069 |
| lamp-57 | l57 | 0.0066 |
| lamp-71 | l71 | 0.0065 |
| lamp-55 | l55 | 0.0064 |
| lamp-54 | l54 | 0.0064 |
| lamp-56 | l56 | 0.0063 |
| lamp-70 | l70 | 0.0059 |
| lamp-61 | l61 | 0.0051 |

The table's optical switch of the right lane, sw90, stands 0.07 from the opto that two pictures of the restored board show. It is no check of the register. The table's lights F13 and F15 lie 0.016 and 0.018 from the holes of these two flash lamps and are no checks either.

## Outside the controls

The outhole, the trough, the shooter lane switch, the ball release and the outhole kicker lie under the apron, in front of every feature that the undersides share with the table's picture. Each was read on both undersides; the two agree within 0.0069. The dome of flasher 16 stands in the rear right corner, just outside the controls of two pictures.

## Parts above and below the board

Thirteen photographs are solved as cameras, `tools/seeds/gottlieb/tee-d-off-1993-photo-cameras.json` and `tools/photo_cameras.py`. Their controls are points of the printed artwork or, from below, of the register.

| Photograph | Machine | Controls | Residual (rms), pixels |
| --- | --- | --- | --- |
| center-targets-1 | restorer | 38 | 1.2 |
| center-targets-2 | restorer | 25 | 1.6 |
| center-targets-3 | sale ad 147175 | 16 | 0.6 |
| front-view-1 | dealer | 60 | 1.3 |
| front-view-2 | dealer, same machine | 47 | 0.9 |
| left-targets-1 | sale ad 185656 | 42 | 2.6 |
| left-targets-2 | sale ad 178787 | 48 | 3.2 |
| overhead-1 | sale ad 189720 | 53 | 1.5 |
| overhead-2 | sale ad 183019 | 34 | 1.8 |
| overhead-3 | sale ad 217136 | 21 | 0.7 |
| overhead-4 | post 7739109 | 25 | 0.9 |
| underside-1 | sale ad 185656 | 21 | 8.9 |
| underside-2 | sale ad 225575 | 35 | 8.7 |

| Part | Measured | Height | From table or drawing | Worst case | With the readers' points |
| --- | --- | --- | --- | --- | --- |
| center-target-front | (0.579, 0.368) | 26 | 0.013 | 0.02 | 0.016 |
| center-target-middle | (0.589, 0.345) | 26 | 0.012 | 0.016 | 0.013 |
| center-target-rear | (0.6, 0.32) | 27 | 0.011 | 0.018 | 0.012 |
| golf-ball-1 | (0.404, 0.126) | 248 | 0.01 | 0.028 | 0.026 |
| golf-ball-2 | (0.488, 0.129) | 250 | 0.007 | 0.026 | 0.024 |
| golf-ball-3 | (0.572, 0.117) | 235 | 0.019 | 0.049 | 0.047 |
| golf-ball-4 | (0.653, 0.122) | 242 | 0.014 | 0.044 | 0.042 |
| golf-ball-5 | (0.74, 0.116) | 235 | 0.02 | 0.053 | 0.049 |
| led-12 | (0.534, 0.912) | 100 | 0.006 | 0.008 | 0.008 |
| led-13 | (0.577, 0.901) | 106 | 0.006 | 0.009 | 0.009 |
| led-14 | (0.621, 0.89) | 110 | 0.005 | 0.009 | 0.008 |
| led-15 | (0.665, 0.879) | 115 | 0.004 | 0.008 | 0.007 |
| led-16 | (0.707, 0.868) | 120 | 0.004 | 0.009 | 0.007 |
| led-17 | (0.75, 0.857) | 124 | 0.004 | 0.008 | 0.008 |
| led-2 | (0.072, 0.882) | 92 | 0.019 | 0.022 | 0.021 |
| led-3 | (0.104, 0.882) | 94 | 0.016 | 0.019 | 0.018 |
| led-4 | (0.136, 0.882) | 94 | 0.015 | 0.017 | 0.017 |
| led-5 | (0.168, 0.882) | 97 | 0.013 | 0.017 | 0.015 |
| led-6 | (0.2, 0.883) | 97 | 0.012 | 0.015 | 0.014 |
| led-7 | (0.232, 0.883) | 99 | 0.008 | 0.012 | 0.011 |
| left-target-blue | (0.122, 0.517) | 22 | 0.006 | 0.008 | 0.007 |
| left-target-green | (0.121, 0.568) | 26 | 0.006 | 0.01 | 0.008 |
| left-target-yellow | (0.123, 0.542) | 24 | 0.006 | 0.009 | 0.008 |
| wheel-lamp-front-left | (0.296, 0.644) | -26 |  | 0.019 | 0.007 |
| wheel-lamp-front-right | (0.584, 0.659) | -12 |  | 0.026 | 0.01 |
| wheel-lamp-rear-left | (0.296, 0.582) | -38 |  | 0.016 | 0.011 |
| wheel-lamp-rear-right | (0.605, 0.587) | -30 |  | 0.038 | 0.017 |

The height is in table units. The worst case moves all reads the worst way at once, over every lens that fits the controls.

- The round spot targets: 91, 101 and 111 at the left edge and 92, 102 and 112 in the middle. The cameras confirm the table's objects.
- The golf balls and the LED letters: the manual's lamp drawing draws them, and the centres of their outlines are their places. For the balls 1, 2, 3, 4 and 5 and the letter of lamp 2 the cameras leave more than 0.02 of room, so these rest on the drawing; the photographs measure them within 0.020 of it.
- The lamps of the gopher wheel, 90 to 93, hang on the fence below the window. Each was read on two undersides by two readers without sight of each other's points. In the manual's drawing the numbers stand at the same four corners: 90 front left, 91 rear left, 92 rear right, 93 front right.

## Open holes

- (0.743, 0.016): small hole at the rear edge; no list names a part for it
- (0.790, 0.122): large hole beside the right lane, a passage for wires
- (0.492, 0.263): small hole behind the center upkicker; no list names a part for it
- (0.177, 0.046): disc of bare wood in the artwork
- (0.176, 0.076): disc of bare wood in the artwork
- (0.960, 0.103): disc of bare wood in the artwork
