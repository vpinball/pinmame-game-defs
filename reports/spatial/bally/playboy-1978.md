# Playboy (Bally 1978) spatial audit

Coverage: **author_ready**. 108 placements, all validated. Cabinet, back box, option-switch, virtual and unused devices carry controlled `not_applicable` records (29 cabinet_or_service, 32 dip_switch, 35 unused, 2 virtual).

## Coordinate frame

The frame is the retained `Playboy (Bally 1978).vpx` (HiRez00 and Apophis, version 5.0, saved 2025-08-27) at SHA-256 `fe8d6199fbeaf1b5ed7673e3420897fa2a7d2776f53898e2f5cc0daa473eb8f6`, bounds `left=0 top=0 right=952 bottom=1980.3`: a table object is x/952 and y/1980.3 rounded to six places. It was extracted with vpxtool into `extracted-vpxtool` (1,525 files, 74,890,868 bytes), whose `manifest.json` has the canonical digest `5fc91e7d76757343856a7c843d809b584b907f16f4d28cae6d843a1553102a69`. Its embedded script equals the pinned known-working script except for whitespace. The table's playfield picture is a retouched picture of a whole bare board and fills the bounds, so an opening on it is its pixel divided by the picture's size.

Photographs of real boards, bare and with their parts, are registered to that frame by the lamp inserts, lane slots and round openings they share with it. Every placement is an object of the table that lies within 0.02 of its opening, or the opening itself; each opening is read on at least one photograph besides the one that gives its position. Openings and parts were read on enlarged crops with a pixel grid, by readers who had not seen the table data; the pairing of the reads and the fits are the curator's.

## Fits of the photographs

| Photograph | Board | Controls | Largest offset | Largest offset when left out |
| --- | --- | ---: | ---: | ---: |
| c-top | C | 97 | 0.0071 | 0.0075 |
| b-top | B | 97 | 0.0047 | 0.0049 |
| a-top-front | A | 47 | 0.0048 | 0.0061 |
| b-underside | B | 87 | 0.0056 | 0.0063 |
| d-underside | D | 85 | 0.0095 | 0.0108 |
| e-underside | E | 24 | 0.0082 | 0.0132 |
| f-underside | F | 66 | 0.0132 | 0.0143 |
| g-underside | G | 51 | 0.0162 | 0.0192 |
| h-underside | H | 16 | 0.0039 | 0.0055 |
| k-top | K | 35 | 0.0104 | 0.013 |
| l-top | L | 32 | 0.0067 | 0.0072 |
| j-drop-bank | J | 18 | 0.006 | 0.0131 |

## Evidence decisions

- The table's walls for the five Playmate targets stand at their faces, about 0.023 to the right of the slots in the board. The placements are the slots. A label on one restored board names the switches from the front, SW25 to SW28, which confirms the order.
- Each slingshot has two leaf switches, in the inner round openings beside the kicker's arm. The outer round openings hold bulbs of the general illumination.
- The Grotto opening has a narrow rear part, in which the leaf switch 32 stands, and a wide front part above the bracket of the kicker 8.
- The rebound switch 33 is the blade behind the drop targets; it stands through the stem of the T-shaped opening behind the bank.
- The reset coil is placed at the middle of the drop target bank it lifts, read on five views of bare boards. That is a projection: the coil itself hangs elsewhere below the board. Photographs of two boards from below show it near (0.715, 0.476), 0.11 from the middle of the bank, and two photographs of a third board 0.014 from there. That place is not confirmed. With the lenses that the controls allow, the coil moves up to 0.028 with all reads off by the two readers' largest difference of 20.9 pixels, and the third board's place, with its own reads off by up to 5.6 pixels, up to 0.024. When both move, the two places stand up to 0.025 apart over every mixture of the two readers' reads and up to 0.062 with all reads off, where the limit is 0.02.
- Of the three contacts on public 7 only the panel tilt is on the playfield assembly. Its weighted leaf switch hangs from a bracket to the right of the outhole; the placement is the bracket's front screw, because the weight itself lies outside the controls of the camera views.
- The outhole switch and the outhole kicker share the middle of the outhole cut-out.
- The general illumination has 26 bulbs on the playfield: nineteen in round openings, four beside the slingshots and three in the bumpers.
- The script crosses two bumper handlers: Bumper2_Hit, the upper right bumper, pulses 38 and Bumper1_Hit, the bottom bumper, pulses 39. Figure V, the playfield sheet and the ROM's responses (coil 11 for 38, coil 10 for 39) place 38 at the bottom and 39 at the upper right, so the placements follow the machine and the defect is stated on both switches.
- Figure V is a second check only. Of the 26 placements whose number it prints on or beside the part, 22 lie within 0.07 of it under both fits. The other callouts lie farther off, and the drawing has only two flipper pivots and three bumper rings to be fitted by.

## Openings outside the controls of a photograph

Each is claimed on photographs of two different boards, whose fits predict the outermost controls when those are left out:

- `grotto-slot-wide-middle`: the boards agree within 0.0009; b-underside: 0.0101 beyond its controls, 6 controls held out over 0.0324, worst error 0.0034; d-underside: 0.0109 beyond its controls, 6 controls held out over 0.0324, worst error 0.0048.
- `hole-rear-right-big`: the boards agree within 0.0033; c-top: 0.0728 beyond its controls, 5 controls held out over 0.188, worst error 0.0039; b-top: 0.0739 beyond its controls, 5 controls held out over 0.188, worst error 0.0032.
- `insert-grotto-1`: the boards agree within 0.0002; c-top: 0.0071 beyond its controls, 2 controls held out over 0.0492, worst error 0.0059; b-top: 0.0071 beyond its controls, 2 controls held out over 0.0492, worst error 0.0046.
- `lane-left-outer`: the boards agree within 0.0019; c-top: 0.0254 beyond its controls, 2 controls held out over 0.0702, worst error 0.0057; b-top: 0.0272 beyond its controls, 2 controls held out over 0.0702, worst error 0.0042.
- `lane-right-outer`: the boards agree within 0.0006; c-top: 0.0281 beyond its controls, 5 controls held out over 0.0764, worst error 0.0024; b-top: 0.0277 beyond its controls, 5 controls held out over 0.0764, worst error 0.0027.
- `outhole`: the boards agree within 0.0022; c-top: 0.0226 beyond its controls, 5 controls held out over 0.0837, worst error 0.0037; b-top: 0.0242 beyond its controls, 5 controls held out over 0.0837, worst error 0.0034.
- `socket-rear-left-inner`: the boards agree within 0.0015; c-top: 0.0336 beyond its controls, 2 controls held out over 0.1032, worst error 0.0064; b-top: 0.0328 beyond its controls, 2 controls held out over 0.1032, worst error 0.0051.
- `socket-rear-left-outer`: the boards agree within 0.0014; c-top: 0.0547 beyond its controls, 2 controls held out over 0.1135, worst error 0.0059; b-top: 0.0533 beyond its controls, 2 controls held out over 0.1135, worst error 0.0044.
- `socket-rear-right`: the boards agree within 0.0019; c-top: 0.0313 beyond its controls, 2 controls held out over 0.1221, worst error 0.0051; b-top: 0.0314 beyond its controls, 2 controls held out over 0.1221, worst error 0.0036.
- `target-foot-a`: the boards agree within 0.014; j-drop-bank: 0.0204 beyond its controls, 6 controls held out over 0.0478, worst error 0.0105; k-top: 0.0191 beyond its controls, 2 controls held out over 0.04, worst error 0.0129.
- `tilt-bracket-screw-front`: the boards agree within 0.0011; f-underside: 0.1132 beyond its controls, 22 controls held out over 0.2292, worst error 0.0165; g-underside: 0.1132 beyond its controls, 18 controls held out over 0.3498, worst error 0.0047.

## Openings of the board

A reader listed the open holes and slots of the bare board that are not inserts, 62 in all. Those that are no position of the register:

- (0.305, 0.25): Screw opening beside the left bumper.
- (0.374, 0.25): Screw opening beside the left bumper.
- (0.526, 0.25): Screw opening beside the right bumper.
- (0.594, 0.25): Screw opening beside the right bumper.
- (0.417, 0.347): Screw opening beside the bottom bumper.
- (0.485, 0.347): Screw opening beside the bottom bumper.
- (0.178, 0.281): Threaded insert of a post, seen from below on three boards.
- (0.78, 0.428): Threaded insert of a post beside the drop target bank, seen from below on a board without the bank.
- (0.738, 0.881): Drawn by the table picture under the apron; the photographed boards have no hole there.
- (0.945, 0.941): Slot of the shooter alley at the front edge, which holds the ball shooter and no matrix part.

| Opening | x | y | Offsets of the checks |
| --- | ---: | ---: | --- |
| socket-rear-left-inner | 0.182 | 0.033 | c-top 0.0051, b-top 0.0036, b-underside 0.0039, d-underside 0.0023, g-underside 0.0041 |
| socket-rear-left-outer | 0.101 | 0.069 | c-top 0.0059, b-top 0.0045, b-underside 0.0045, d-underside 0.0037, f-underside 0.0053 |
| insert-5keys-special | 0.455 | 0.058 | c-top 0.0014, b-top 0.0013, b-underside 0.0003, d-underside 0.0037, f-underside 0.0057, l51 0.0032 |
| insert-key-1 | 0.297 | 0.093 | c-top 0.0075, b-top 0.0049, b-underside 0.0032, d-underside 0.0018, f-underside 0.0041, g-underside 0.004, l4 0.0036 |
| insert-key-2 | 0.402 | 0.094 | c-top 0.0043, b-top 0.003, b-underside 0.0029, d-underside 0.0011, f-underside 0.0022, g-underside 0.0008, l20 0.0038 |
| insert-key-3 | 0.509 | 0.094 | c-top 0.0038, b-top 0.0035, b-underside 0.004, d-underside 0.0036, f-underside 0.0025, g-underside 0.0043, l36 0.0036 |
| insert-key-4 | 0.614 | 0.094 | c-top 0.0022, b-top 0.0018, b-underside 0.0028, d-underside 0.0032, f-underside 0.0023, g-underside 0.0038, l52 0.0035 |
| lane-1 | 0.294 | 0.146 | c-top 0.001, b-top 0.0017, b-underside 0.0014, d-underside 0.0011, e-underside 0.0077, f-underside 0.0009, g-underside 0.007, sw21 0.0004 |
| lane-2 | 0.401 | 0.147 | c-top 0.002, b-top 0.0011, b-underside 0.0023, d-underside 0.001, e-underside 0.0021, f-underside 0.0018, g-underside 0.0042, sw20 0.0005 |
| lane-3 | 0.506 | 0.147 | c-top 0.0019, b-top 0.0003, b-underside 0.0016, d-underside 0.0019, e-underside 0.0041, f-underside 0.0009, g-underside 0.0023, sw19 0.0005 |
| lane-4 | 0.611 | 0.147 | c-top 0.0017, b-top 0.0016, b-underside 0.0023, d-underside 0.0012, e-underside 0.0053, f-underside 0.0008, g-underside 0.0025, sw18 0.0001 |
| socket-lanes-1 | 0.224 | 0.148 | c-top 0.0014, b-top 0.0007, b-underside 0.0013, d-underside 0.001, e-underside 0.0021, f-underside 0.0011, g-underside 0.0016 |
| socket-lanes-2 | 0.348 | 0.148 | c-top 0.0018, b-top 0.0011, b-underside 0.0024, d-underside 0.0031, e-underside 0.0048, f-underside 0.002, g-underside 0.0036 |
| socket-lanes-3 | 0.455 | 0.148 | c-top 0.0016, b-top 0.0004, b-underside 0.0019, d-underside 0.0015, e-underside 0.0057, f-underside 0.0036 |
| socket-lanes-4 | 0.559 | 0.148 | c-top 0.0004, b-top 0.0003, b-underside 0.0013, d-underside 0.0036, e-underside 0.0015, f-underside 0.0009, g-underside 0.0046 |
| socket-lanes-5 | 0.675 | 0.148 | c-top 0.0028, b-top 0.0005, b-underside 0.0022, d-underside 0.0029, e-underside 0.0054, f-underside 0.001, g-underside 0.0017 |
| socket-arch-right-rear | 0.778 | 0.123 | c-top 0.0016, b-top 0.0008, b-underside 0.0011, d-underside 0.0041, e-underside 0.0015, f-underside 0.0017, g-underside 0.0018 |
| socket-arch-right-front | 0.852 | 0.185 | c-top 0.0016, b-top 0.0014, b-underside 0.0017, d-underside 0.0042, e-underside 0.0021, f-underside 0.0017, g-underside 0.0012 |
| socket-rear-right | 0.824 | 0.034 | c-top 0.0029, b-top 0.0011, b-underside 0.0018, d-underside 0.0108, e-underside 0.0034, f-underside 0.0041, g-underside 0.002 |
| hole-rear-right-big | 0.905 | 0.069 | c-top 0.0025, b-top 0.0012, b-underside 0.0026, d-underside 0.0104, f-underside 0.0035, g-underside 0.0072 |
| insert-grotto-25000 | 0.082 | 0.19 | c-top 0.0008, b-top 0.0017, b-underside 0.003, d-underside 0.0039, f-underside 0.0013, g-underside 0.0055, l21 0.0027 |
| socket-left-1 | 0.153 | 0.247 | c-top 0.002, b-top 0.0027, b-underside 0.0014, d-underside 0.0017, e-underside 0.0012, f-underside 0.0019, g-underside 0.0021 |
| socket-left-2 | 0.113 | 0.302 | c-top 0.0003, b-top 0.0019, b-underside 0.0004, d-underside 0.0032, e-underside 0.0009, g-underside 0.0021 |
| socket-left-3 | 0.101 | 0.359 | c-top 0.0009, b-top 0.001, b-underside 0.0008, d-underside 0.0031, e-underside 0.0051 |
| socket-right-1 | 0.747 | 0.246 | c-top 0.0003, b-top 0.0015, b-underside 0.0013, d-underside 0.0033, e-underside 0.0028, f-underside 0.0037, g-underside 0.0036 |
| socket-right-2 | 0.786 | 0.302 | c-top 0.0013, b-top 0.0021, b-underside 0.0018, d-underside 0.0057, e-underside 0.0001, f-underside 0.0024, g-underside 0.0057 |
| socket-right-3 | 0.786 | 0.362 | c-top 0.0015, b-top 0.0024, b-underside 0.0024, d-underside 0.0054, e-underside 0.0035, f-underside 0.0037 |
| socket-right-wall-rear | 0.863 | 0.518 | c-top 0.0018, b-top 0.0022, a-top-front 0.0058, b-underside 0.0013, d-underside 0.0053, e-underside 0.0003, f-underside 0.0007, g-underside 0.0037 |
| socket-right-wall-front | 0.826 | 0.582 | c-top 0.0008, b-top 0.0016, a-top-front 0.0019, b-underside 0.0019, d-underside 0.0065, e-underside 0.003, f-underside 0.0023, g-underside 0.0007, h-underside 0.0028 |
| insert-grotto-1 | 0.045 | 0.259 | c-top 0.001, b-top 0.0011, b-underside 0.0026, d-underside 0.0041, f-underside 0.0009, g-underside 0.007, l6 0.0014 |
| insert-grotto-2 | 0.045 | 0.285 | c-top 0.0006, b-top 0.0011, b-underside 0.0022, d-underside 0.0031, f-underside 0.0002, g-underside 0.0063, l22 0.0013 |
| insert-grotto-3 | 0.045 | 0.312 | c-top 0.0008, b-top 0.0015, b-underside 0.0027, d-underside 0.0027, f-underside 0.0016, g-underside 0.0086, l38 0.0015 |
| insert-grotto-4 | 0.045 | 0.339 | c-top 0.001, b-top 0.0015, b-underside 0.0027, d-underside 0.002, f-underside 0.0015, g-underside 0.0081, l54 0.0016 |
| insert-grotto-5 | 0.045 | 0.366 | c-top 0.0012, b-top 0.0008, b-underside 0.002, d-underside 0.0015, f-underside 0.0029, l7 0.0017 |
| star-button | 0.155 | 0.336 | c-top 0.0038, b-top 0.0034, b-underside 0.0011, d-underside 0.0009, f-underside 0.0017, g-underside 0.0127, l25 0.0005, sw30 0.001 |
| insert-arrow-special | 0.218 | 0.294 | c-top 0.0019, b-top 0.0032, b-underside 0.0025, d-underside 0.0035, f-underside 0.0007, l41 0.0024 |
| insert-arrow-extra-ball | 0.218 | 0.381 | c-top 0.0013, b-top 0.0047, b-underside 0.0005, d-underside 0.0017, f-underside 0.0061, l57 0.0008 |
| insert-target-special | 0.623 | 0.378 | c-top 0.0011, b-top 0.0029, b-underside 0.0051, d-underside 0.004, k-top 0.0015, l-top 0.003, j-drop-bank 0.0131, l53 0.0019 |
| insert-key-5 | 0.452 | 0.438 | c-top 0.0015, b-top 0.0033, b-underside 0.0012, d-underside 0.0024, f-underside 0.005, g-underside 0.0055, k-top 0.0016, l-top 0.0011, l5 0.0014 |
| insert-march | 0.22 | 0.425 | c-top 0.0041, b-top 0.0034, b-underside 0.0024, d-underside 0.0012, f-underside 0.0094, l8 0.0009 |
| insert-may | 0.204 | 0.461 | c-top 0.0015, b-top 0.0015, b-underside 0.0001, d-underside 0.0033, f-underside 0.0028, l24 0.0009 |
| insert-january | 0.181 | 0.495 | c-top 0.0045, b-top 0.0043, b-underside 0.0038, d-underside 0.0011, f-underside 0.0105, l40 0.0005 |
| insert-july | 0.165 | 0.53 | c-top 0.0011, b-top 0.0034, a-top-front 0.0019, b-underside 0.0006, d-underside 0.0039, f-underside 0.0074, l56 0.0016 |
| insert-september | 0.144 | 0.565 | c-top 0.0032, b-top 0.0011, a-top-front 0.0002, b-underside 0.0016, d-underside 0.0025, f-underside 0.0091, l9 0.0007 |
| target-march | 0.125 | 0.414 | c-top 0.0021, b-top 0.0037, b-underside 0.0013, d-underside 0.0022 |
| target-may | 0.106 | 0.448 | c-top 0.0029, b-top 0.0027, b-underside 0.0006, d-underside 0.0026 |
| target-january | 0.087 | 0.483 | c-top 0.0025, b-top 0.0033, b-underside 0.0005, d-underside 0.0022 |
| target-july | 0.067 | 0.518 | c-top 0.0026, b-top 0.0022, a-top-front 0.0029, b-underside 0.0016, d-underside 0.0017 |
| target-september | 0.048 | 0.553 | c-top 0.0029, b-top 0.0012, a-top-front 0.0059, b-underside 0.0007, d-underside 0.0006 |
| target-key-5 | 0.449 | 0.39 | c-top 0.0032, b-top 0.0025, b-underside 0.0019, d-underside 0.0019, sw17 0.0025 |
| bumper-left | 0.341 | 0.25 | c-top 0.0022, b-top 0.0019, b-underside 0.0013, Bumper3 0.0012 |
| bumper-right | 0.56 | 0.25 | c-top 0.0012, b-top 0.0021, b-underside 0.0021, Bumper2 0.0019 |
| bumper-bottom | 0.452 | 0.347 | c-top 0.0021, b-top 0.0005, b-underside 0.0005, d-underside 0.0024, Bumper1 0.0016 |
| lane-right-upper | 0.848 | 0.32 | c-top 0.0042, b-top 0.003, b-underside 0.0037, d-underside 0.004, e-underside 0.0046, sw31 0.0011 |
| lane-left-outer | 0.053 | 0.712 | c-top 0.0028, b-top 0.0047, a-top-front 0.0024, b-underside 0.0063, d-underside 0.0003, f-underside 0.0036, g-underside 0.0035, sw23 0.0032 |
| lane-left-inner | 0.12 | 0.712 | c-top 0.0018, b-top 0.0023, a-top-front 0.0021, b-underside 0.0039, d-underside 0.0002, f-underside 0.0032, g-underside 0.0033, sw24 0.003 |
| lane-right-inner | 0.782 | 0.711 | c-top 0.0013, b-top 0.0011, a-top-front 0.0027, b-underside 0.0019, d-underside 0.0022, f-underside 0.0001, g-underside 0.0023, h-underside 0.0054, sw24a 0.0039 |
| lane-right-outer | 0.851 | 0.711 | c-top 0.0014, b-top 0.0009, a-top-front 0.0022, b-underside 0.0019, d-underside 0.0046, f-underside 0.0008, g-underside 0.0045, h-underside 0.0021, sw22 0.0042 |
| insert-left-25000 | 0.053 | 0.626 | c-top 0.0006, b-top 0.0019, a-top-front 0.0013, b-underside 0.0016, d-underside 0.0015, f-underside 0.0143, g-underside 0.0192, h-underside 0.0043, l60 0.0002 |
| insert-right-25000 | 0.851 | 0.637 | c-top 0.0013, b-top 0.0021, a-top-front 0.002, b-underside 0.0015, d-underside 0.0018, f-underside 0.0013, g-underside 0.004, h-underside 0.0055, k-top 0.004, l44 0.0001 |
| insert-5000-arrow | 0.818 | 0.48 | c-top 0.0003, b-top 0.0014, b-underside 0.0029, d-underside 0.0041, f-underside 0.014, k-top 0.013, l-top 0.0058, l37 0.0029 |
| insert-2x | 0.376 | 0.612 | c-top 0.0028, b-top 0.0026, a-top-front 0.0019, b-underside 0.0023, d-underside 0.0024, f-underside 0.0048, g-underside 0.0048, h-underside 0.0032, k-top 0.0036, l-top 0.0016, l55 0.0001 |
| insert-5x | 0.451 | 0.596 | c-top 0.0016, b-top 0.002, a-top-front 0.0031, b-underside 0.0014, d-underside 0.0027, f-underside 0.0033, g-underside 0.0047, k-top 0.0012, l-top 0.0002, l23 0.0008 |
| insert-20 | 0.451 | 0.629 | c-top 0.0015, b-top 0.0037, a-top-front 0.0012, b-underside 0.0002, d-underside 0.0024, f-underside 0.0019, g-underside 0.0021, k-top 0.0002, l-top 0.0014, l35 0.0006 |
| insert-3x | 0.524 | 0.612 | c-top 0.0015, b-top 0.0022, a-top-front 0.0032, b-underside 0.0007, d-underside 0.0017, f-underside 0.0028, g-underside 0.0041, h-underside 0.0017, k-top 0.0006, l-top 0.0008, l39 0.0001 |
| insert-1 | 0.338 | 0.765 | c-top 0.0029, b-top 0.0027, a-top-front 0.0034, b-underside 0.0008, d-underside 0.0009, f-underside 0.0024, g-underside 0.0051, h-underside 0.0037, k-top 0.0011, l-top 0.0013, l1 0.0002 |
| insert-2 | 0.338 | 0.738 | c-top 0.0016, b-top 0.0026, a-top-front 0.004, b-underside 0.0007, d-underside 0.0008, f-underside 0.0033, g-underside 0.0045, h-underside 0.0013, k-top 0.0015, l-top 0.0007, l17 0.0006 |
| insert-3 | 0.336 | 0.67 | c-top 0.0019, b-top 0.0013, a-top-front 0.0013, b-underside 0.0028, d-underside 0.0031, f-underside 0.0014, g-underside 0.0017, h-underside 0.0025, k-top 0.0004, l-top 0.0014, l33 0.0006 |
| insert-4 | 0.337 | 0.644 | c-top 0.0016, b-top 0.0026, a-top-front 0.0007, b-underside 0.0021, d-underside 0.0027, f-underside 0.0016, g-underside 0.0028, h-underside 0.0011, k-top 0.0018, l-top 0.0015, l49 0.0011 |
| insert-5 | 0.392 | 0.644 | c-top 0.0012, b-top 0.0021, a-top-front 0.0016, b-underside 0.0024, d-underside 0.003, f-underside 0.0018, g-underside 0.0025, h-underside 0.0003, k-top 0.0005, l-top 0.0008, l2 0.0009 |
| insert-10 | 0.567 | 0.766 | c-top 0.001, b-top 0.0015, a-top-front 0.001, b-underside 0.0011, d-underside 0.002, f-underside 0.0014, g-underside 0.001, h-underside 0.0033, k-top 0.0014, l-top 0.0006, l19 0.0018 |
| insert-9 | 0.567 | 0.739 | c-top 0.0027, b-top 0.0011, a-top-front 0.001, b-underside 0.0005, d-underside 0.0015, f-underside 0.003, g-underside 0.0024, h-underside 0.0024, k-top 0.0012, l-top 0.001, l3 0.0006 |
| insert-8 | 0.566 | 0.67 | c-top 0.0013, b-top 0.0012, a-top-front 0.0019, b-underside 0.0004, d-underside 0.0035, f-underside 0.0014, g-underside 0.0026, k-top 0.0013, l-top 0.001, l50 0.0022 |
| insert-7 | 0.567 | 0.644 | c-top 0.0011, b-top 0.0024, a-top-front 0.0024, b-underside 0.0011, d-underside 0.0028, f-underside 0.0018, g-underside 0.0023, k-top 0.0015, l-top 0.001, l34 0.0004 |
| insert-6 | 0.512 | 0.644 | c-top 0.0001, b-top 0.0031, a-top-front 0.0017, b-underside 0.0006, d-underside 0.0033, f-underside 0.0007, g-underside 0.0015, h-underside 0.0027, k-top 0.0015, l-top 0.0016, l18 0.0003 |
| insert-shoot-again | 0.452 | 0.809 | c-top 0.0022, b-top 0.001, a-top-front 0.0005, b-underside 0.0017, d-underside 0.0042, f-underside 0.0026, g-underside 0.0047, h-underside 0.0024, k-top 0.0033, l-top 0.0011, l43 0.0016 |
| sling-left-kicker | 0.216 | 0.72 | c-top 0.0006, b-top 0.0014, a-top-front 0.0034, b-underside 0.0005, d-underside 0.0011 |
| sling-right-kicker | 0.684 | 0.72 | c-top 0.0014, b-top 0.0006, a-top-front 0.0031, b-underside 0.0017, d-underside 0.0012 |
| sling-left-rear-outer | 0.174 | 0.701 | c-top 0.0003, b-top 0.001, a-top-front 0.0037, b-underside 0.0004, d-underside 0.0014, e-underside 0.001, f-underside 0.006 |
| sling-left-rear-inner | 0.206 | 0.694 | c-top 0.0008, b-top 0.0003, a-top-front 0.003, b-underside 0.0017, d-underside 0.0014 |
| sling-left-front-outer | 0.218 | 0.745 | c-top 0.0011, b-top 0.0025, a-top-front 0.0044, b-underside 0.0012, d-underside 0.0006, e-underside 0.0132, f-underside 0.0132 |
| sling-left-front-inner | 0.248 | 0.739 | c-top 0.0011, b-top 0.0004, a-top-front 0.0044, b-underside 0.0005, d-underside 0.0008 |
| sling-right-rear-outer | 0.723 | 0.703 | c-top 0.0015, b-top 0.0017, a-top-front 0.0026, b-underside 0.0008, d-underside 0.0008, e-underside 0.0091, f-underside 0.0042 |
| sling-right-rear-inner | 0.692 | 0.697 | c-top 0.0015, b-top 0.003, a-top-front 0.0039, b-underside 0.0012, d-underside 0.001 |
| sling-right-front-outer | 0.681 | 0.748 | c-top 0.0008, b-top 0.001, a-top-front 0.0017, b-underside 0.0016, d-underside 0.003, f-underside 0.0075 |
| sling-right-front-inner | 0.651 | 0.742 | c-top 0.0011, b-top 0.0016, a-top-front 0.0024, b-underside 0.0029, d-underside 0.0021 |
| flipper-left | 0.279 | 0.831 | c-top 0.002, b-top 0.0026, a-top-front 0.0034, b-underside 0.0031, d-underside 0.0054, LeftFlipper 0.0006 |
| flipper-right | 0.625 | 0.831 | c-top 0.0008, b-top 0.0025, a-top-front 0.0005, b-underside 0.0011, d-underside 0.0065, RightFlipper 0.0008 |
| grotto-slot-narrow-middle | 0.046 | 0.414 | c-top 0.0031, b-top 0.0036, b-underside 0.0039, d-underside 0.0048 |
| bank-stem-centre | 0.738 | 0.348 | c-top 0.0032, b-top 0.0023, b-underside 0.0042, d-underside 0.0067 |
| target-foot-a | 0.661 | 0.314 | k-top 0.0143, l-top 0.0176, sw1 0.0137 |
| target-foot-b | 0.678 | 0.341 | k-top 0.0104, l-top 0.0151, sw2 0.0127 |
| target-foot-c | 0.695 | 0.37 | k-top 0.0071, l-top 0.0102, sw3 0.0126 |
| target-foot-d | 0.712 | 0.398 | k-top 0.003, l-top 0.0078, sw4 0.0121 |
| target-foot-e | 0.728 | 0.424 | k-top 0.003, l-top 0.0055, sw5 0.0124 |
| outhole | 0.462 | 0.959 | b-top 0.0022, a-top-front 0.003, b-underside 0.0025 |
| socket-credit | 0.165 | 0.882 | b-top 0.0003, a-top-front 0.0022, b-underside 0.0029, f-underside 0.0033, g-underside 0.0017, h-underside 0.0017, creditlight_prim 0.0103 |
| tilt-bracket-screw-front | 0.586 | 0.893 | g-underside 0.0011, h-underside 0.0061 |
| grotto-slot-wide-middle | 0.036 | 0.448 | d-underside 0.0009 |
| slot-drop-targets | 0.708 | 0.366 | c-top 0.0023, b-top 0.0024, b-underside 0.0058, d-underside 0.0054 |

## The coil below the board

| Photograph | Controls | RMS (pixels) | Largest (pixels) |
| --- | ---: | ---: | ---: |
| g-underside | 50 | 5.2 | 12.5 |
| h-underside | 16 | 3.6 | 5.3 |
| i-underside-front | 28 | 2.3 | 5.1 |
| i-underside-bank | 19 | 3.4 | 6.7 |

| Part | x | y | Height (table units) | Photographs | Largest miss (pixels) |
| --- | ---: | ---: | ---: | ---: | ---: |
| drop-bank-reset-coil | 0.715 | 0.476 | -48 | 2 | 4.7 |
| drop-bank-reset-coil-third-board | 0.702 | 0.478 | -77 | 2 | 8.1 |

The focal lengths tried, in lengths of each photograph's long side: `g-underside` 0.5 to 1.598; `h-underside` 0.726 to 0.875; `i-underside-front` 0.5 to 0.638; `i-underside-bank` 0.653 to 0.715. A range ends where the residual of the controls has grown by 10 %, but for the short end of `g-underside` and the short end of `i-underside-front`: there the controls allow every ordinary lens on that side and the range ends at 0.5 or 3.0.

## Objects not used

The table excerpt `evidence/excerpts/bally.playboy.1978/vpx-table.md` lists them: the Grotto's visible wire rollover Trigger001 (sound only), the flipper helpers, the BallRelease kicker, the G.I. and back glass player lights, and the drop and stand-up target animation parts.
