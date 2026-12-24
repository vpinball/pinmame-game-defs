# Nine Ball (Stern, 1980) spatial review

Coverage: **author_ready**. 143 placements on 111 devices, all validated. Cabinet, backbox, option-switch, virtual and unused devices carry controlled `not_applicable` records (24 cabinet_or_service, 32 dip_switch, 1 internal_nonvisual, 2 unused, 2 virtual).

## Coordinate frame

The frame is the retained `Nine Ball (Stern 1980).vpx` (bord, 1.0, June 2017) at SHA-256 `fdd7e6c53a9046e29d96b4acbbf01743d892447851b28f880df5367af2759270`; its embedded script (SHA-256 `db63ad0f77f1361e34ee49b13ad852ae34a972de6d64c6331d1f6cfba181e902`) binds the same devices as the two pinned corpus scripts, apart from the defects listed below. Exact playfield bounds are left 0, top 0, right 952, bottom 1927, and a table object is x/952 and y/1927 rounded to six decimal places. Coordinate convention: x=0 left, x=1 right; y=0 rear/backglass, y=1 apron, in normalized VPX/player view.

Photographs of real boards are registered to that frame. Every point was read from enlarged tiles of the photographs in separate reading passes, one for the bare boards from above, one for the bare boards from below and one for the wired boards, without the coordinates of the table. Each photograph is fitted by the table objects its controls name. A control at or near a position takes no part in measuring or checking it. A placement is a table object that lies within 0.02 of its opening, or the opening itself; each opening is read on at least two photographs.

## Fits of the photographs

| Photograph | What it shows | Controls | Largest offset | Largest offset when left out |
| --- | --- | ---: | ---: | ---: |
| a-front | Pinside post 7418604: the front half of the same wired board from below | 20 | 0.0044 | 0.0078 |
| a-top | Pinside post 7418604: a new bare board from above | 94 | 0.0061 | 0.0065 |
| a-underside | Pinside post 7418604: the same new board, bare, from below | 94 | 0.0082 | 0.0085 |
| a-wired | Pinside post 7418604: the new board from below, complete and wired | 47 | 0.0043 | 0.0046 |
| b-left | Pinside post 7418604: the left side of the old board from below, partly stripped, with the lock lane's switches | 23 | 0.004 | 0.0059 |
| b-top | Pinside post 7418604: the machine's old board from above, stripped, with its lighting bulbs still fitted | 94 | 0.0086 | 0.009 |
| b-underside | Pinside post 7418604: the same old board, bare, from below | 92 | 0.0082 | 0.0088 |
| c-top | Pinside post 4690477: a second original board, bare, from above | 94 | 0.006 | 0.0063 |
| c-underside | Pinside post 4690477: the same second original board from below, stripped, with lighting sockets still fitted | 94 | 0.0073 | 0.0076 |
| d-top | Pinside post 3124449: a third original board, bare, from above | 94 | 0.0065 | 0.0069 |
| d-underside | Pinside post 3124449: the same third original board from below, stripped except for the slingshot and kick-out assemblies | 94 | 0.005 | 0.0054 |
| g-wired | Pinside post 4232533: the complete, wired underside of another machine | 37 | 0.0064 | 0.0101 |

## Evidence decisions

- Lamps: the scripts bind 59 lights, one for each window of the board, to the 55 playfield lamps with windows, and the feature printed at the window is the one the light list names for that output. Lamps 9, 11, 29 and 57 light two windows each, the two features of their row. Lamps 46 and 62 name two features of one window. Lamp 30 stands in the top dead bumper.
- Drop targets: each stands in the slot of its bank, so its table object is checked against its even share of the slot between the slot's two ends.
- Spinner: its table object is checked by the end of its wire at the round opening of the switch.
- Slingshots: each has two leaf switches in its two inner round openings and its kicker's arm in the opening between them; the outer two openings hold general-illumination bulbs.
- Lock lane: the balls rest one behind the other from the kick-out hole, so the table's two triggers are checked against the places of the second and third ball over the lane's slot. The wire of the middle switch was also read on one underside.
- Trough: two microswitches (36 and 37) sit beside the long slot under the apron, and the outhole switch (33) reaches into its round right end. The slot was read on bare boards and the switches on three photographs of two wired machines. Those photographs' fits put the nearest opening within 0.018 of its place on the bare boards.
- General illumination: 27 bulbs. One board photographed from below with only its sockets shows every board-mounted one of the 25 the table models. The window `7000 ADVANCE SPINNER TO TOP VALUE` has a 26th: no row of the light list names it, its socket carries the general-illumination wires and no feature-lamp supply lead on three wired undersides, and it is lit on a machine with all its lamps on. On another machine in play it is dark while the dead bumper is lit, so it does not follow the dead bumper's lamp, as the retained table has it; its bulb is out there. The pop bumper's cap has the 27th: a red and a white lead reach it from below, no controlled lamp names it, and it is lit on photographs of two machines.
- Two table objects are not used: Gate `sw4` lies 0.037 from the opening of the roll-under gate's switch and Trigger `sw40` 0.039 from the slot in the shooter lane. The openings place both.

## Explicit projections

- pinmame.output.solenoid 3: The coil hangs under its bank, so its place is the middle of the targets it raises, a projection.
- pinmame.output.solenoid 4: The coil hangs under its bank, so its place is the middle of the targets it raises, a projection.
- pinmame.output.solenoid 9: The coil sits behind the target under the board, so its place is the target it knocks down, a projection.
- pinmame.output.solenoid 10: The coil sits behind the target under the board, so its place is the target it knocks down, a projection.
- pinmame.output.solenoid 11: The coil sits behind the target under the board, so its place is the target it knocks down, a projection.
- pinmame.output.solenoid 12: The coil sits behind the target under the board, so its place is the target it knocks down, a projection.
- pinmame.output.solenoid 13: The coil sits behind the target under the board, so its place is the target it knocks down, a projection.
- pinmame.output.solenoid 14: The coil sits behind the target under the board, so its place is the target it knocks down, a projection.
- pinmame.output.solenoid 15: The coil sits behind the target under the board, so its place is the target it knocks down, a projection.
- pinmame.output.solenoid 17: The coil hangs under its bank, so its place is the middle of the targets it raises, a projection.
- pinmame.output.solenoid 20: The coil hangs under the target it raises, so its place is that target, a projection.
- pinmame.output.solenoid 1: Placed at the opening of the kicker's arm; the coil lies beside it under the board.
- pinmame.output.solenoid 2: Placed at the opening of the kicker's arm; the coil lies beside it under the board.
- pinmame.output.solenoid 7: Placed at the outhole, where its plunger lifts the ball.
- pinmame.input.switch 36: Placed on the outhole's slot beside the microswitch's body, the mean of three photographs of two machines; the body stands off the board.
- pinmame.input.switch 37: Placed on the outhole's slot beside the microswitch's body, the mean of three photographs of two machines; the body stands off the board.
- physical.input.direct 1: Placed at the left flipper's shaft: the end-of-stroke contact is mounted on its assembly.
- physical.input.direct 2: Placed at the right flipper's shaft: the end-of-stroke contact is mounted on its assembly.

## Openings outside the controls of a photograph

Each is claimed on photographs of two different boards, whose fits predict the outermost controls when those are left out:

- `apron-hole`: the boards agree within 0.0046; a-top: 0.1498 beyond its controls, 28 controls held out over 0.3021, worst error 0.007; b-top: 0.1498 beyond its controls, 28 controls held out over 0.3021, worst error 0.0065.
- `collect-left`: the boards agree within 0.0009; a-top: 0.06 beyond its controls, 6 controls held out over 0.1326, worst error 0.0043; b-top: 0.06 beyond its controls, 6 controls held out over 0.1326, worst error 0.0038.
- `collect-right`: the boards agree within 0.0021; a-top: 0.0587 beyond its controls, 7 controls held out over 0.1397, worst error 0.0036; b-top: 0.0598 beyond its controls, 7 controls held out over 0.1397, worst error 0.0033.
- `flipper-left`: the boards agree within 0.0048; a-top: 0.0335 beyond its controls, 3 controls held out over 0.0686, worst error 0.0049; b-top: 0.0335 beyond its controls, 3 controls held out over 0.0686, worst error 0.0046.
- `flipper-right`: the boards agree within 0.0025; a-top: 0.0328 beyond its controls, 2 controls held out over 0.0678, worst error 0.0046; b-top: 0.0328 beyond its controls, 2 controls held out over 0.0678, worst error 0.0019.
- `gate-hole`: the boards agree within 0.0041; a-top: 0.0388 beyond its controls, 2 controls held out over 0.0938, worst error 0.0062; b-top: 0.0423 beyond its controls, 2 controls held out over 0.0938, worst error 0.0067.
- `gi-left-rear`: the boards agree within 0.0051; a-top: 0.0594 beyond its controls, 14 controls held out over 0.184, worst error 0.0089; b-top: 0.0618 beyond its controls, 14 controls held out over 0.184, worst error 0.0075.
- `gi-rear-1`: the boards agree within 0.006; a-top: 0.061 beyond its controls, 4 controls held out over 0.1352, worst error 0.0058; b-top: 0.066 beyond its controls, 4 controls held out over 0.1352, worst error 0.0073.
- `gi-rear-3`: the boards agree within 0.0026; a-top: 0.014 beyond its controls, 2 controls held out over 0.088, worst error 0.0038; b-top: 0.0159 beyond its controls, 2 controls held out over 0.088, worst error 0.0064.
- `gi-rear-4`: the boards agree within 0.0034; a-top: 0.0735 beyond its controls, 5 controls held out over 0.1643, worst error 0.0055; b-top: 0.0735 beyond its controls, 5 controls held out over 0.1643, worst error 0.0077.
- `lane-left-outer`: the boards agree within 0.0011; a-top: 0.0114 beyond its controls, 2 controls held out over 0.095, worst error 0.0054; b-top: 0.0114 beyond its controls, 2 controls held out over 0.095, worst error 0.0049.
- `lane-right-outer`: the boards agree within 0.0023; a-top: 0.0041 beyond its controls, 2 controls held out over 0.0979, worst error 0.0036; b-top: 0.0064 beyond its controls, 2 controls held out over 0.0979, worst error 0.0015.
- `outhole`: the boards agree within 0.006; a-top: 0.1349 beyond its controls, 26 controls held out over 0.2937, worst error 0.0059; b-top: 0.1349 beyond its controls, 26 controls held out over 0.2937, worst error 0.0055.
- `outhole-slot-end`: the boards agree within 0.0016; a-top: 0.1075 beyond its controls, 23 controls held out over 0.2213, worst error 0.0058; b-top: 0.1075 beyond its controls, 23 controls held out over 0.2213, worst error 0.0057.
- `shooter-slot`: the boards agree within 0.004; a-top: 0.1584 beyond its controls, 18 controls held out over 0.3187, worst error 0.0064; b-top: 0.1584 beyond its controls, 18 controls held out over 0.3187, worst error 0.0104.
- `spinner-hole`: the boards agree within 0.0094; a-top: 0.0079 beyond its controls, 2 controls held out over 0.0716, worst error 0.0036; b-top: 0.0079 beyond its controls, 2 controls held out over 0.0716, worst error 0.0015.

## Openings that place nothing

- (0.933, 0.025): a large hole in the rear right corner, whose use no source names; it holds no lamp socket on the board photographed from below with its sockets.

## Openings of the board

| Opening | x | y | Offsets of the checks |
| --- | ---: | ---: | --- |
| apron-hole | 0.117 | 0.934 | b-top 0.0046, c-top 0.0029, d-top 0.0021, a-underside 0.0027, b-underside 0.0049, c-underside 0.0042, d-underside 0.005 |
| bank-a-end-front | 0.141 | 0.377 | b-top 0.0021, c-top 0.0007, d-top 0.0013, a-underside 0.0018, b-underside 0.0022, c-underside 0.0045, d-underside 0.0016 |
| bank-a-end-rear | 0.143 | 0.274 | b-top 0.0038, c-top 0.0041, d-top 0.0041, a-underside 0.0016, b-underside 0.0057, c-underside 0.0014, d-underside 0.0028 |
| bank-b-end-front | 0.142 | 0.52 | b-top 0.002, c-top 0.0034, d-top 0.0013, a-underside 0.0021, b-underside 0.0016, c-underside 0.004, d-underside 0.0004 |
| bank-b-end-rear | 0.141 | 0.416 | b-top 0.0046, c-top 0.0029, d-top 0.0033, a-underside 0.0015, b-underside 0.0018, c-underside 0.0023, d-underside 0.001 |
| bonus-1 | 0.453 | 0.727 | b-top 0.0012, c-top 0.0018, d-top 0.001, a-underside 0.0011, b-underside 0.002, c-underside 0.0026, d-underside 0.0017, L58 0.0026 |
| bonus-2 | 0.406 | 0.695 | b-top 0.001, c-top 0.0015, d-top 0.0014, a-underside 0.0011, b-underside 0.0046, c-underside 0.002, d-underside 0.0017, L42 0.0017 |
| bonus-3 | 0.496 | 0.697 | b-top 0.0017, c-top 0.0016, d-top 0.0017, a-underside 0.0001, b-underside 0.0032, c-underside 0.0012, d-underside 0.0011, L26 0.0009 |
| bonus-4 | 0.364 | 0.667 | b-top 0.0011, c-top 0.0012, d-top 0.0003, a-underside 0.0003, b-underside 0.002, c-underside 0.0011, d-underside 0.0007, L10 0.001 |
| bonus-5 | 0.538 | 0.668 | b-top 0.0008, c-top 0.0007, d-top 0.0015, a-underside 0.0009, b-underside 0.003, c-underside 0.0022, d-underside 0.0022, L57 0.001 |
| bonus-6 | 0.406 | 0.638 | b-top 0.0007, c-top 0.0019, d-top 0.0014, a-underside 0.0005, b-underside 0.0027, c-underside 0.0008, d-underside 0.001, L41 0.0012 |
| bonus-7 | 0.496 | 0.639 | b-top 0.0004, c-top 0.0012, d-top 0.0009, a-underside 0.0013, b-underside 0.0022, c-underside 0.0011, d-underside 0.0002, L25 0.0009 |
| bonus-8 | 0.452 | 0.607 | b-top 0.0028, c-top 0.0014, d-top 0.0005, a-underside 0.0012, b-underside 0.0015, c-underside 0.0012, d-underside 0.0014, L9 0.0013 |
| bonus-9 | 0.45 | 0.668 | b-top 0.0008, c-top 0.0012, d-top 0.0011, a-underside 0.001, b-underside 0.0031, c-underside 0.001, d-underside 0.0016, L5 0.0006 |
| bumper-hole | 0.563 | 0.243 | b-top 0.0017, c-top 0.0034, d-top 0.0023, a-underside 0.0034, b-underside 0.0032, c-underside 0.0024, d-underside 0.0032, sw31 0.0052 |
| capture-wedge | 0.168 | 0.227 | b-top 0.005, c-top 0.0091, d-top 0.0103, a-underside 0.0035, b-underside 0.0025, c-underside 0.0009, d-underside 0.0024, L57a 0.0055 |
| cb-end-left | 0.366 | 0.151 | b-top 0.0013, c-top 0.0019, d-top 0.0016, a-underside 0.0029, b-underside 0.0008, c-underside 0.0024, d-underside 0.0024 |
| cb-end-right | 0.516 | 0.112 | b-top 0.0018, c-top 0.002, d-top 0.003, a-underside 0.0034, b-underside 0.0019, c-underside 0.0034, d-underside 0.0016 |
| cb-left | 0.414 | 0.167 | b-top 0.0031, c-top 0.0043, d-top 0.0027, a-underside 0.0046, b-underside 0.0037, c-underside 0.0028, d-underside 0.0019, L43 0.0035 |
| cb-middle | 0.482 | 0.167 | b-top 0.0007, c-top 0.0013, d-top 0.0006, a-underside 0.0017, b-underside 0.0008, c-underside 0.0022, d-underside 0.0018, l29a 0.002 |
| cb-right | 0.522 | 0.141 | b-top 0.002, c-top 0.0024, d-top 0.0021, a-underside 0.0021, b-underside 0.001, c-underside 0.004, d-underside 0.0025, L47 0.0034 |
| collect-left | 0.066 | 0.77 | b-top 0.0009, c-top 0.0022, d-top 0.0009, a-underside 0.0015, b-underside 0.0007, c-underside 0.0029, d-underside 0.0011, L11 0.0048 |
| collect-right | 0.833 | 0.773 | b-top 0.0021, c-top 0.0022, d-top 0.0033, a-underside 0.003, b-underside 0.002, c-underside 0.0027, d-underside 0.0022, L29 0.0021 |
| dead-bumper | 0.764 | 0.149 | b-top 0.0028, c-top 0.0023, d-top 0.0013, a-underside 0.001, b-underside 0.0018, c-underside 0.0014, d-underside 0.0013, sw17 0.0065 |
| drop-1 | 0.251 | 0.511 | b-top 0.0022, c-top 0.0005, d-top 0.0016, a-underside 0.0016, b-underside 0.0012, c-underside 0.0005, d-underside 0.0027, L1 0.0012 |
| drop-2 | 0.253 | 0.282 | b-top 0.0012, c-top 0.0024, d-top 0.003, a-underside 0.0021, b-underside 0.0008, c-underside 0.0007, d-underside 0.0014, L17 0.0005 |
| drop-3 | 0.251 | 0.482 | b-top 0.0024, c-top 0.0014, d-top 0.0017, a-underside 0.0003, b-underside 0.0027, c-underside 0.0009, d-underside 0.0024, L33 0.0021 |
| drop-4 | 0.251 | 0.311 | b-top 0.001, c-top 0.0004, d-top 0.0019, a-underside 0.002, b-underside 0.0053, c-underside 0.0022, d-underside 0.0029, L49 0.0037 |
| drop-5 | 0.252 | 0.452 | b-top 0.0015, c-top 0.0006, d-top 0.0013, a-underside 0.001, b-underside 0.0008, c-underside 0.0003, d-underside 0.0009, L2 0.0014 |
| drop-6 | 0.251 | 0.339 | b-top 0.0005, c-top 0.0008, d-top 0.0016, a-underside 0.0014, b-underside 0.0031, c-underside 0.001, d-underside 0.0028, L18 0.0034 |
| drop-7 | 0.252 | 0.424 | b-top 0.0017, c-top 0.0011, d-top 0.0022, a-underside 0.0007, b-underside 0.0013, c-underside 0.0003, d-underside 0.0013, L34 0.002 |
| drop-8 | 0.253 | 0.367 | b-top 0.0014, c-top 0.0008, d-top 0.0015, a-underside 0.0012, b-underside 0.0018, c-underside 0.0005, d-underside 0.0015, L50 0.003 |
| flipper-left | 0.271 | 0.819 | b-top 0.0048, c-top 0.0027, d-top 0.0027, a-underside 0.0038, c-underside 0.0031, d-underside 0.0035, LeftFlipper 0.0044 |
| flipper-right | 0.635 | 0.821 | b-top 0.0025, c-top 0.0032, d-top 0.0033, a-underside 0.0002, c-underside 0.0039, d-underside 0.0031, RightFlipper 0.0036 |
| gate-hole | 0.082 | 0.052 | b-top 0.0041, c-top 0.0045, d-top 0.0037, a-underside 0.005, b-underside 0.0022, c-underside 0.0026, d-underside 0.001 |
| gi-bank-1 | 0.109 | 0.289 | b-top 0.0038, c-top 0.0018, d-top 0.0037, a-underside 0.0026, b-underside 0.003, c-underside 0.0027, d-underside 0.0028, BulbFil20 0.0031 |
| gi-bank-2 | 0.11 | 0.322 | b-top 0.0026, c-top 0.0012, d-top 0.0043, a-underside 0.0023, b-underside 0.0039, c-underside 0.0036, d-underside 0.0026, BulbFil21 0.0039 |
| gi-bank-3 | 0.106 | 0.432 | b-top 0.0033, c-top 0.001, d-top 0.0006, a-underside 0.0014, b-underside 0.0003, c-underside 0.0012, d-underside 0.0015, BulbFil22 0.001 |
| gi-bank-4 | 0.107 | 0.467 | b-top 0.0033, c-top 0.0015, d-top 0.0024, a-underside 0.0014, b-underside 0.002, c-underside 0.0037, d-underside 0.0012, BulbFil23 0.0019 |
| gi-bank-5 | 0.106 | 0.503 | b-top 0.0039, c-top 0.0003, d-top 0.0007, a-underside 0.0014, b-underside 0.001, c-underside 0.0023, d-underside 0.0007, BulbFil24 0.0014 |
| gi-left-front | 0.064 | 0.581 | b-top 0.0007, c-top 0.001, d-top 0.0008, a-underside 0.0014, b-underside 0.0012, c-underside 0.0068, d-underside 0.0008, BulbFil5 0.0002 |
| gi-left-rear | 0.055 | 0.174 | b-top 0.0051, c-top 0.0041, d-top 0.0029, a-underside 0.0029, b-underside 0.0019, c-underside 0.0017, d-underside 0.0036, BulbFil19 0.0031 |
| gi-loop-island | 0.183 | 0.113 | b-top 0.0021, c-top 0.0024, d-top 0.0021, a-underside 0.0023, b-underside 0.002, c-underside 0.0022, d-underside 0.0029, BulbFil18 0.0045 |
| gi-rear-1 | 0.149 | 0.029 | b-top 0.006, c-top 0.0045, d-top 0.0032, a-underside 0.0071, b-underside 0.0038, c-underside 0.0024, d-underside 0.0019, BulbFil17 0.0058 |
| gi-rear-2 | 0.258 | 0.028 | b-top 0.0054, c-top 0.0025, d-top 0.0031, a-underside 0.0052, b-underside 0.0024, c-underside 0.0018, d-underside 0.0029, BulbFil14 0.0032 |
| gi-rear-3 | 0.764 | 0.021 | b-top 0.0026, c-top 0.002, d-top 0.0034, a-underside 0.0035, b-underside 0.0035, c-underside 0.0041, d-underside 0.002, BulbFil12 0.0039 |
| gi-rear-4 | 0.878 | 0.038 | b-top 0.0034, c-top 0.003, d-top 0.0016, a-underside 0.004, b-underside 0.0013, c-underside 0.0038, d-underside 0.0028, BulbFil13 0.0036 |
| gi-right-1 | 0.856 | 0.123 | b-top 0.0009, c-top 0.0026, d-top 0.0021, a-underside 0.003, b-underside 0.0014, c-underside 0.0005, d-underside 0.0013, BulbFil11 0.0016 |
| gi-right-2 | 0.869 | 0.182 | b-top 0.0019, c-top 0.003, d-top 0.0025, a-underside 0.0025, b-underside 0.0022, c-underside 0.0004, d-underside 0.0033, BulbFil10 0.0027 |
| gi-right-3 | 0.867 | 0.23 | b-top 0.0018, c-top 0.0018, d-top 0.0016, a-underside 0.0021, b-underside 0.001, c-underside 0.0018, d-underside 0.0003, BulbFil9 0.0047 |
| gi-right-4 | 0.834 | 0.355 | b-top 0.0031, c-top 0.0008, d-top 0.0018, a-underside 0.0011, b-underside 0.0016, c-underside 0.0008, d-underside 0.0032, BulbFil8 0.0016 |
| gi-right-5 | 0.845 | 0.408 | b-top 0.0011, c-top 0.0007, d-top 0.001, a-underside 0.001, b-underside 0.0012, c-underside 0.0005, d-underside 0.0018, BulbFil7 0.0014 |
| gi-right-6 | 0.845 | 0.533 | b-top 0.0075, c-top 0.0009, d-top 0.0016, a-underside 0.0017, b-underside 0.0024, c-underside 0.0012, d-underside 0.0014, BulbFil25 0.0023 |
| gi-right-7 | 0.839 | 0.583 | b-top 0.0056, c-top 0.0005, d-top 0.0017, a-underside 0.0019, b-underside 0.0013, c-underside 0.0033, d-underside 0.0017, BulbFil6 0.0012 |
| gi-target-1 | 0.341 | 0.091 | b-top 0.0013, c-top 0.0008, d-top 0.0007, a-underside 0.0023, b-underside 0.0018, c-underside 0.004, d-underside 0.0015, BulbFil15 0.0021 |
| gi-target-2 | 0.442 | 0.081 | b-top 0.0015, c-top 0.001, d-top 0.0009, a-underside 0.0005, b-underside 0.001, c-underside 0.0048, d-underside 0.004, BulbFil16 0.0028 |
| lane-left-inner | 0.132 | 0.695 | b-top 0.0012, c-top 0.0005, d-top 0.0008, a-underside 0.0006, b-underside 0.0018, c-underside 0.0009, d-underside 0.0017, sw28 0.0018 |
| lane-left-outer | 0.056 | 0.695 | b-top 0.0011, c-top 0.0005, d-top 0.0006, a-underside 0.0012, b-underside 0.0005, c-underside 0.0033, d-underside 0.0009, sw26 0.003 |
| lane-right-inner | 0.768 | 0.697 | b-top 0.0031, c-top 0.0027, d-top 0.0026, a-underside 0.0018, b-underside 0.0029, c-underside 0.0029, d-underside 0.0047, sw27 0.0022 |
| lane-right-outer | 0.842 | 0.697 | b-top 0.0023, c-top 0.0024, d-top 0.0029, a-underside 0.0031, b-underside 0.0041, c-underside 0.0038, d-underside 0.0054, sw25 0.0033 |
| left-lane | 0.056 | 0.472 | b-top 0.0016, c-top 0.0013, d-top 0.0018, a-underside 0.0012, b-underside 0.0013, c-underside 0.0016, d-underside 0.0037, sw32 0.0016 |
| lites-special | 0.419 | 0.397 | b-top 0.004, c-top 0.0028, d-top 0.0009, a-underside 0.0029, b-underside 0.0046, c-underside 0.0009, d-underside 0.0028, L59 0.0012 |
| lock-hole | 0.059 | 0.313 | b-top 0.0015, c-top 0.0034, d-top 0.0013, a-underside 0.0023, b-underside 0.0036, c-underside 0.0027 |
| lock-slot-end | 0.057 | 0.252 | b-underside 0.002, c-underside 0.0031, d-underside 0.0014 |
| loop-10 | 0.413 | 0.243 | b-top 0.0005, c-top 0.0007, d-top 0.0022, a-underside 0.0027, b-underside 0.0038, c-underside 0.0023, d-underside 0.0012, L55 0.0019 |
| loop-173 | 0.243 | 0.185 | b-top 0.0023, c-top 0.0011, d-top 0.0008, a-underside 0.0018, b-underside 0.0021, c-underside 0.0012, d-underside 0.0026, L56 0.0028 |
| loop-20 | 0.368 | 0.234 | b-top 0.0004, c-top 0.0018, d-top 0.0022, a-underside 0.001, b-underside 0.0023, c-underside 0.0012, d-underside 0.0011, L8 0.0018 |
| loop-30 | 0.323 | 0.223 | b-top 0.0018, c-top 0.0017, d-top 0.0014, a-underside 0.002, b-underside 0.0025, c-underside 0.0012, d-underside 0.002, L24 0.0015 |
| loop-40 | 0.279 | 0.207 | b-top 0.0016, c-top 0.0014, d-top 0.0009, a-underside 0.0019, b-underside 0.0012, c-underside 0.0017, d-underside 0.002, L40 0.0015 |
| loop-end-left | 0.184 | 0.161 | b-top 0.0026, c-top 0.003, d-top 0.005, a-underside 0.0045, b-underside 0.0048, c-underside 0.0047, d-underside 0.008 |
| loop-end-right | 0.253 | 0.148 | b-top 0.0015, c-top 0.0046, d-top 0.0012, a-underside 0.0062, b-underside 0.0057, c-underside 0.0094, d-underside 0.0086 |
| mult-1 | 0.595 | 0.438 | b-top 0.0013, c-top 0.0005, d-top 0.0006, a-underside 0.001, b-underside 0.0034, c-underside 0.0003, d-underside 0.0009, L7 0.0023 |
| mult-2 | 0.596 | 0.408 | b-top 0.0013, c-top 0.0007, d-top 0.0008, a-underside 0.0015, b-underside 0.004, c-underside 0.0009, d-underside 0.0011, L23 0.0024 |
| mult-4 | 0.596 | 0.379 | b-top 0.002, c-top 0.0007, d-top 0.001, a-underside 0.0003, b-underside 0.0035, c-underside 0.0013, d-underside 0.0011, L39 0.0034 |
| outhole | 0.604 | 0.953 | b-top 0.006, c-top 0.0048, d-top 0.001, a-underside 0.0019, b-underside 0.0063, c-underside 0.004, d-underside 0.0029 |
| outhole-slot-end | 0.457 | 0.925 | b-top 0.0016, c-top 0.0039, d-top 0.0007, a-underside 0.0034, b-underside 0.0038, c-underside 0.0041, d-underside 0.0029 |
| rb-end-front | 0.821 | 0.282 | b-top 0.0072, c-top 0.0018, d-top 0.0023, a-underside 0.0055, b-underside 0.0033, c-underside 0.0046, d-underside 0.0024 |
| rb-end-rear | 0.784 | 0.207 | b-top 0.0068, c-top 0.0038, d-top 0.0049, a-underside 0.0053, b-underside 0.0067, c-underside 0.0042, d-underside 0.0054 |
| rb-front | 0.76 | 0.276 | b-top 0.0039, c-top 0.0058, d-top 0.0027, a-underside 0.0029, b-underside 0.0036, c-underside 0.0028, d-underside 0.0027, L15 0.001 |
| rb-middle | 0.716 | 0.25 | b-top 0.0023, c-top 0.0022, d-top 0.0017, a-underside 0.0031, b-underside 0.0035, c-underside 0.0004, d-underside 0.0011, L11a 0.0014 |
| rb-rear | 0.732 | 0.219 | b-top 0.0033, c-top 0.0018, d-top 0.0015, a-underside 0.0026, b-underside 0.0045, c-underside 0.0036, d-underside 0.0047, L31 0.0013 |
| shoot-again | 0.454 | 0.8 | b-top 0.0025, c-top 0.0012, d-top 0.0015, a-underside 0.0015, b-underside 0.0033, c-underside 0.0036, d-underside 0.0035, L27 0.0025 |
| shooter-slot | 0.943 | 0.887 | b-top 0.004, c-top 0.0089, a-underside 0.0114, b-underside 0.0057, c-underside 0.0031, d-underside 0.0045 |
| sling-left-1 | 0.191 | 0.652 | b-top 0.0015, c-top 0.0015, d-top 0.0021, a-underside 0.001, b-underside 0.0025, c-underside 0.0005, d-underside 0.0026, BulbFil3 0.0008 |
| sling-left-2 | 0.217 | 0.667 | b-top 0.0014, c-top 0.0011, d-top 0.0016, a-underside 0.0007, b-underside 0.0014, c-underside 0.0015, d-underside 0.0015 |
| sling-left-3 | 0.246 | 0.713 | b-top 0.0027, c-top 0.0012, d-top 0.0014, a-underside 0.0014, b-underside 0.0021, c-underside 0.0018, d-underside 0.0027 |
| sling-left-4 | 0.235 | 0.731 | b-top 0.0013, c-top 0.0003, d-top 0.0013, a-underside 0.0027, b-underside 0.0012, c-underside 0.0006, d-underside 0.0018, BulbFil1 0.0006 |
| sling-left-kicker | 0.225 | 0.692 | b-top 0.0017, c-top 0.0021, d-top 0.0005, a-underside 0.0016, b-underside 0.0021, c-underside 0.0016 |
| sling-right-1 | 0.71 | 0.653 | b-top 0.0003, c-top 0.0016, d-top 0.0005, a-underside 0.0022, b-underside 0.0011, c-underside 0.0005, d-underside 0.0014, BulbFil4 0.0023 |
| sling-right-2 | 0.685 | 0.668 | b-top 0.003, c-top 0.0004, d-top 0.0013, a-underside 0.0009, b-underside 0.0006, c-underside 0.0007, d-underside 0.0008 |
| sling-right-3 | 0.657 | 0.713 | b-top 0.0013, c-top 0.0007, d-top 0.0018, a-underside 0.0015, b-underside 0.0013, c-underside 0.0017, d-underside 0.0017 |
| sling-right-4 | 0.666 | 0.733 | b-top 0.002, c-top 0.0014, d-top 0.002, a-underside 0.0013, b-underside 0.0017, c-underside 0.0018, d-underside 0.0024, BulbFil2 0.0022 |
| sling-right-kicker | 0.679 | 0.693 | b-top 0.0005, c-top 0.0014, d-top 0.0013, a-underside 0.0011, b-underside 0.0019, c-underside 0.0018 |
| special-2 | 0.376 | 0.282 | b-top 0.0008, c-top 0.001, d-top 0.0012, a-underside 0.0024, b-underside 0.0015, c-underside 0.0014, d-underside 0.0032, L21 0.0009 |
| special-3 | 0.375 | 0.481 | b-top 0.0012, c-top 0.0011, d-top 0.0007, a-underside 0.001, b-underside 0.0013, c-underside 0.0003, d-underside 0.0004, L37 0.0014 |
| special-4 | 0.376 | 0.311 | b-top 0.0011, c-top 0.0011, d-top 0.0022, a-underside 0.0016, b-underside 0.0018, c-underside 0.0004, d-underside 0.0016, L53 0.0028 |
| special-5 | 0.376 | 0.452 | b-top 0.001, c-top 0.001, d-top 0.0005, a-underside 0.0012, b-underside 0.0013, c-underside 0.0006, d-underside 0.0011, L6 0.0013 |
| special-6 | 0.376 | 0.339 | b-top 0.0011, c-top 0.0016, d-top 0.0013, a-underside 0.0018, b-underside 0.0018, c-underside 0.0002, d-underside 0.0023, L22 0.0024 |
| special-7 | 0.375 | 0.425 | b-top 0.0007, c-top 0.0019, d-top 0.0012, a-underside 0.0009, b-underside 0.0025, c-underside 0.0009, d-underside 0.0013, L38 0.0026 |
| special-8 | 0.377 | 0.367 | b-top 0.0012, c-top 0.0021, d-top 0.0022, a-underside 0.0017, b-underside 0.0006, c-underside 0.001, d-underside 0.0013, L54 0.0017 |
| spinner-1600 | 0.718 | 0.524 | b-top 0.0005, c-top 0.0009, d-top 0.0009, a-underside 0.0015, b-underside 0.0022, c-underside 0.0026, d-underside 0.0026, L44 0.0051 |
| spinner-2500 | 0.752 | 0.501 | b-top 0.0037, c-top 0.0011, d-top 0.0019, a-underside 0.001, b-underside 0.0005, c-underside 0.0004, d-underside 0.0012, L60 0.0016 |
| spinner-400 | 0.667 | 0.567 | b-top 0.0001, c-top 0.0035, d-top 0.0038, a-underside 0.0004, b-underside 0.0037, c-underside 0.0019, d-underside 0.0011, L12 0.0012 |
| spinner-900 | 0.693 | 0.547 | b-top 0.0009, c-top 0.0026, d-top 0.0008, a-underside 0.0019, b-underside 0.0017, c-underside 0.0011, d-underside 0.0008, L28 0.0029 |
| spinner-hole | 0.863 | 0.47 | b-top 0.0094, c-top 0.0016, d-top 0.0034, a-underside 0.0014, b-underside 0.0027, c-underside 0.0014, d-underside 0.0022 |
| spinner-wedge | 0.584 | 0.073 | b-top 0.0057, c-top 0.0059, d-top 0.0039, a-underside 0.0081, b-underside 0.0082, c-underside 0.0066, d-underside 0.0035, L30 0.0013 |
| spot-left | 0.132 | 0.639 | b-top 0.0009, c-top 0.0012, d-top 0.0006, a-underside 0.0007, b-underside 0.0061, c-underside 0.0018, d-underside 0.0018, L62 0.0003 |
| spot-right | 0.77 | 0.641 | b-top 0.0029, c-top 0.0011, d-top 0.0011, a-underside 0.0005, b-underside 0.0024, c-underside 0.0009, d-underside 0.0015, L46 0.0016 |
| stand-up | 0.478 | 0.075 | c-top 0.0008, d-top 0.0065, a-underside 0.0008, b-underside 0.0015, c-underside 0.0004, d-underside 0.0026 |
| super-bonus | 0.253 | 0.592 | b-top 0.0009, c-top 0.0013, d-top 0.0006, a-underside 0.001, b-underside 0.0027, c-underside 0.0025, d-underside 0.0007, L14 0.0016 |
| target-9 | 0.21 | 0.397 | b-top 0.0004, c-top 0.0014, d-top 0.0009, a-underside 0.0017, b-underside 0.0027, c-underside 0.0016, d-underside 0.0009, L9a 0.0006 |
| wow-1 | 0.315 | 0.51 | b-top 0.0027, c-top 0.0008, d-top 0.0019, a-underside 0.0004, b-underside 0.0024, c-underside 0.002, d-underside 0.0013, L3 0.0027 |
| wow-2 | 0.314 | 0.282 | b-top 0.001, c-top 0.0024, d-top 0.0012, a-underside 0.0035, b-underside 0.0022, c-underside 0.0006, d-underside 0.0028, L19 0.0009 |
| wow-3 | 0.315 | 0.482 | b-top 0.0016, c-top 0.0009, d-top 0.0007, a-underside 0.002, b-underside 0.0014, c-underside 0.0006, d-underside 0.0004, L35 0.0015 |
| wow-4 | 0.314 | 0.311 | b-top 0.0007, c-top 0.0008, d-top 0.0013, a-underside 0.0007, b-underside 0.0012, c-underside 0.0005, d-underside 0.0017, L51 0.0033 |
| wow-5 | 0.315 | 0.452 | b-top 0.0014, c-top 0.0012, d-top 0.0013, a-underside 0.0016, b-underside 0.0012, c-underside 0.0004, d-underside 0.0015, L4 0.0011 |
| wow-6 | 0.315 | 0.339 | b-top 0.0004, c-top 0.0005, d-top 0.0011, a-underside 0.0014, b-underside 0.0008, c-underside 0.0002, d-underside 0.0019, L20 0.0029 |
| wow-7 | 0.315 | 0.424 | b-top 0.0009, c-top 0.0016, d-top 0.0016, a-underside 0.0012, b-underside 0.0009, c-underside 0.0011, d-underside 0.0013, L36 0.0025 |
| wow-8 | 0.313 | 0.367 | b-top 0.0012, c-top 0.0019, d-top 0.0031, a-underside 0.0004, b-underside 0.0026, c-underside 0.0009, d-underside 0.0027, L52 0.0032 |

## Placements

| Placement | x | y | Checked by |
| --- | ---: | ---: | --- |
| `switch.loop-roll-under.sensor` | 0.082 | 0.052 | opening gate-hole |
| `switch.spinner.sensor` | 0.795444 | 0.46922 | right end at the switch's opening: 0.0151 |
| `switch.drop-target-1.sensor` | 0.142539 | 0.512991 | share 4 of 4 of the slot bank-b-end-rear to bank-b-end-front: 0.0060 |
| `switch.drop-target-2.sensor` | 0.143369 | 0.282965 | share 1 of 4 of the slot bank-a-end-rear to bank-a-end-front: 0.0040 |
| `switch.drop-target-3.sensor` | 0.142539 | 0.484084 | share 3 of 4 of the slot bank-b-end-rear to bank-b-end-front: 0.0032 |
| `switch.drop-target-4.sensor` | 0.143369 | 0.311462 | share 2 of 4 of the slot bank-a-end-rear to bank-a-end-front: 0.0016 |
| `switch.drop-target-5.sensor` | 0.142539 | 0.453947 | share 2 of 4 of the slot bank-b-end-rear to bank-b-end-front: 0.0016 |
| `switch.drop-target-6.sensor` | 0.142954 | 0.340164 | share 3 of 4 of the slot bank-a-end-rear to bank-a-end-front: 0.0022 |
| `switch.drop-target-7.sensor` | 0.142539 | 0.424732 | share 1 of 4 of the slot bank-b-end-rear to bank-b-end-front: 0.0045 |
| `switch.drop-target-8.sensor` | 0.143162 | 0.367841 | share 4 of 4 of the slot bank-a-end-rear to bank-a-end-front: 0.0042 |
| `switch.top-dead-bumper.sensor` | 0.769804 | 0.150675 | opening dead-bumper: 0.0060 |
| `switch.center-bank-left-target.sensor` | 0.390836 | 0.143966 | share 1 of 3 of the slot cb-end-left to cb-end-right: 0.0006 |
| `switch.center-bank-middle-target.sensor` | 0.442847 | 0.129751 | share 2 of 3 of the slot cb-end-left to cb-end-right: 0.0025 |
| `switch.center-bank-right-target.sensor` | 0.493014 | 0.116084 | share 3 of 3 of the slot cb-end-left to cb-end-right: 0.0031 |
| `switch.loop-drop-target.sensor` | 0.221041 | 0.159031 | share 1 of 1 of the slot loop-end-left to loop-end-right: 0.0052 |
| `switch.right-bank-top-target.sensor` | 0.78563 | 0.21285 | share 1 of 3 of the slot rb-end-rear to rb-end-front: 0.0081 |
| `switch.right-bank-middle-target.sensor` | 0.798909 | 0.240732 | share 2 of 3 of the slot rb-end-rear to rb-end-front: 0.0052 |
| `switch.right-bank-bottom-target.sensor` | 0.812189 | 0.268068 | share 3 of 3 of the slot rb-end-rear to rb-end-front: 0.0030 |
| `switch.right-outlane.sensor` | 0.845293 | 0.698775 | opening lane-right-outer: 0.0037 |
| `switch.left-outlane.sensor` | 0.058952 | 0.695896 | opening lane-left-outer: 0.0031 |
| `switch.right-return-lane.sensor` | 0.769859 | 0.697727 | opening lane-right-inner: 0.0020 |
| `switch.left-return-lane.sensor` | 0.133263 | 0.696336 | opening lane-left-inner: 0.0018 |
| `switch.right-slingshot.sensor` | 0.685 | 0.668 | opening sling-right-2 |
| `switch.right-slingshot.sensor-front` | 0.657 | 0.713 | opening sling-right-3 |
| `switch.left-slingshot.sensor` | 0.217 | 0.667 | opening sling-left-2 |
| `switch.left-slingshot.sensor-front` | 0.246 | 0.713 | opening sling-left-3 |
| `switch.pop-bumper.sensor` | 0.557929 | 0.241023 | opening bumper-hole: 0.0054 |
| `switch.left-lane-lower.sensor` | 0.057834 | 0.47242 | opening left-lane: 0.0019 |
| `switch.outhole.sensor` | 0.604 | 0.953 | opening outhole |
| `switch.kick-out-hole.sensor` | 0.057092 | 0.314136 | opening lock-hole: 0.0022 |
| `switch.advance-spinner-target.sensor` | 0.485797 | 0.073267 | opening stand-up: 0.0080 |
| `switch.middle-outhole.sensor` | 0.539 | 0.941 | on the slot, mean of a-wired, a-front, g-wired: largest difference 0.0152 |
| `switch.left-outhole.sensor` | 0.485 | 0.93 | on the slot, mean of a-wired, a-front, g-wired: largest difference 0.0025 |
| `switch.left-lane-middle.sensor` | 0.058103 | 0.284237 | ball 2 behind lock-hole: 0.0030; its wire at the slot on b-left: 0.0178 |
| `switch.left-lane-top.sensor` | 0.05811 | 0.263601 | ball 3 behind lock-hole: 0.0026 |
| `switch.shooter-lane.sensor` | 0.943 | 0.887 | opening shooter-slot |
| `switch.left-flipper-end-of-stroke-contact.sensor` | 0.26744 | 0.817223 | opening flipper-left: 0.0040 |
| `switch.right-flipper-end-of-stroke-contact.sensor` | 0.632455 | 0.817821 | opening flipper-right: 0.0041 |
| `gi.general-illumination.emitter.1` | 0.235454 | 0.730068 | opening sling-left-4: 0.0010 |
| `gi.general-illumination.emitter.2` | 0.663732 | 0.734078 | opening sling-right-4: 0.0025 |
| `gi.general-illumination.emitter.3` | 0.190936 | 0.651179 | opening sling-left-1: 0.0008 |
| `gi.general-illumination.emitter.4` | 0.709578 | 0.654881 | opening sling-right-1: 0.0019 |
| `gi.general-illumination.emitter.5` | 0.064453 | 0.581407 | opening gi-left-front: 0.0006 |
| `gi.general-illumination.emitter.6` | 0.837979 | 0.581988 | opening gi-right-7: 0.0014 |
| `gi.general-illumination.emitter.7` | 0.843322 | 0.408427 | opening gi-right-5: 0.0017 |
| `gi.general-illumination.emitter.8` | 0.83271 | 0.355983 | opening gi-right-4: 0.0016 |
| `gi.general-illumination.emitter.9` | 0.861945 | 0.229878 | opening gi-right-3: 0.0051 |
| `gi.general-illumination.emitter.10` | 0.866011 | 0.182451 | opening gi-right-2: 0.0030 |
| `gi.general-illumination.emitter.11` | 0.854795 | 0.122857 | opening gi-right-1: 0.0012 |
| `gi.general-illumination.emitter.12` | 0.76219 | 0.018162 | opening gi-rear-3: 0.0034 |
| `gi.general-illumination.emitter.13` | 0.874506 | 0.037052 | opening gi-rear-4: 0.0036 |
| `gi.general-illumination.emitter.14` | 0.254952 | 0.027644 | opening gi-rear-2: 0.0031 |
| `gi.general-illumination.emitter.15` | 0.340097 | 0.093088 | opening gi-target-1: 0.0023 |
| `gi.general-illumination.emitter.16` | 0.442321 | 0.083808 | opening gi-target-2: 0.0028 |
| `gi.general-illumination.emitter.17` | 0.143533 | 0.026834 | opening gi-rear-1: 0.0059 |
| `gi.general-illumination.emitter.18` | 0.178267 | 0.112299 | opening gi-loop-island: 0.0048 |
| `gi.general-illumination.emitter.19` | 0.051753 | 0.174245 | opening gi-left-rear: 0.0033 |
| `gi.general-illumination.emitter.20` | 0.10595 | 0.289766 | opening gi-bank-1: 0.0031 |
| `gi.general-illumination.emitter.21` | 0.105731 | 0.322091 | opening gi-bank-2: 0.0043 |
| `gi.general-illumination.emitter.22` | 0.105268 | 0.432545 | opening gi-bank-3: 0.0009 |
| `gi.general-illumination.emitter.23` | 0.104896 | 0.467962 | opening gi-bank-4: 0.0023 |
| `gi.general-illumination.emitter.24` | 0.105135 | 0.50347 | opening gi-bank-5: 0.0010 |
| `gi.general-illumination.emitter.25` | 0.84305 | 0.532273 | opening gi-right-6: 0.0021 |
| `gi.general-illumination.emitter.26` | 0.584487 | 0.072271 | opening spinner-wedge: 0.0009 |
| `gi.general-illumination.emitter.27` | 0.557929 | 0.241023 | opening bumper-hole: 0.0054 |
| `lamp.drop-target-1.emitter` | 0.249741 | 0.509975 | opening drop-1: 0.0016 |
| `lamp.drop-target-5.emitter` | 0.250986 | 0.451751 | opening drop-5: 0.0010 |
| `lamp.wow-target-1.emitter` | 0.311988 | 0.50936 | opening wow-1: 0.0031 |
| `lamp.wow-target-5.emitter` | 0.313648 | 0.451341 | opening wow-5: 0.0015 |
| `lamp.bonus-9.emitter` | 0.450094 | 0.668292 | opening bonus-9: 0.0003 |
| `lamp.special-target-5.emitter` | 0.375143 | 0.451341 | opening special-5: 0.0011 |
| `lamp.multiplier-1x.emitter` | 0.594656 | 0.435874 | opening mult-1: 0.0022 |
| `lamp.loop-20k.emitter` | 0.369565 | 0.234214 | opening loop-20: 0.0016 |
| `lamp.bonus-8-and-left-bank.emitter.1` | 0.452573 | 0.608211 | opening bonus-8: 0.0013 |
| `lamp.bonus-8-and-left-bank.emitter.2` | 0.210761 | 0.396402 | opening target-9: 0.0010 |
| `lamp.bonus-4.emitter` | 0.363666 | 0.668202 | opening bonus-4: 0.0012 |
| `lamp.right-bank-7000-and-left-outlane.emitter.1` | 0.71573 | 0.248828 | opening rb-middle: 0.0012 |
| `lamp.right-bank-7000-and-left-outlane.emitter.2` | 0.070962 | 0.768088 | opening collect-left: 0.0053 |
| `lamp.spinner-1.emitter` | 0.66869 | 0.566764 | opening spinner-400: 0.0017 |
| `lamp.super-bonus.emitter` | 0.252023 | 0.592801 | opening super-bonus: 0.0013 |
| `lamp.right-bank-bottom-wow.emitter` | 0.759121 | 0.275579 | opening rb-front: 0.0010 |
| `lamp.drop-target-2.emitter` | 0.253138 | 0.282843 | opening drop-2: 0.0009 |
| `lamp.drop-target-6.emitter` | 0.254522 | 0.338697 | opening drop-6: 0.0035 |
| `lamp.wow-target-2.emitter` | 0.314832 | 0.282205 | opening wow-2: 0.0009 |
| `lamp.wow-target-6.emitter` | 0.317414 | 0.338834 | opening wow-6: 0.0024 |
| `lamp.special-target-2.emitter` | 0.375696 | 0.282979 | opening special-2: 0.0010 |
| `lamp.special-target-6.emitter` | 0.377909 | 0.339062 | opening special-6: 0.0019 |
| `lamp.multiplier-2x.emitter` | 0.596189 | 0.406078 | opening mult-2: 0.0019 |
| `lamp.loop-30k.emitter` | 0.324851 | 0.223283 | opening loop-30: 0.0019 |
| `lamp.bonus-7.emitter` | 0.496407 | 0.639283 | opening bonus-7: 0.0005 |
| `lamp.bonus-3.emitter` | 0.495972 | 0.697516 | opening bonus-3: 0.0005 |
| `lamp.shoot-again.emitter` | 0.451407 | 0.799227 | opening shoot-again: 0.0027 |
| `lamp.spinner-2.emitter` | 0.695923 | 0.546468 | opening spinner-900: 0.0030 |
| `lamp.left-bank-7000-and-right-outlane.emitter.1` | 0.484034 | 0.167163 | opening cb-middle: 0.0020 |
| `lamp.left-bank-7000-and-right-outlane.emitter.2` | 0.834112 | 0.771573 | opening collect-right: 0.0018 |
| `lamp.top-dead-bumper.emitter` | 0.769804 | 0.150675 | opening dead-bumper: 0.0060 |
| `lamp.right-bank-top-wow.emitter` | 0.730746 | 0.21968 | opening rb-rear: 0.0014 |
| `lamp.drop-target-3.emitter` | 0.248988 | 0.481273 | opening drop-3: 0.0021 |
| `lamp.drop-target-7.emitter` | 0.249818 | 0.423664 | opening drop-7: 0.0022 |
| `lamp.wow-target-3.emitter` | 0.31331 | 0.480658 | opening wow-3: 0.0022 |
| `lamp.wow-target-7.emitter` | 0.312481 | 0.423049 | opening wow-7: 0.0027 |
| `lamp.special-target-3.emitter` | 0.373483 | 0.481478 | opening special-3: 0.0016 |
| `lamp.special-target-7.emitter` | 0.372653 | 0.423459 | opening special-7: 0.0028 |
| `lamp.multiplier-4x.emitter` | 0.598771 | 0.377194 | opening mult-4: 0.0033 |
| `lamp.loop-40k.emitter` | 0.280863 | 0.207414 | opening loop-40: 0.0019 |
| `lamp.bonus-6.emitter` | 0.406135 | 0.639465 | opening bonus-6: 0.0015 |
| `lamp.bonus-2.emitter` | 0.404472 | 0.696608 | opening bonus-2: 0.0022 |
| `lamp.center-bank-left-wow.emitter` | 0.415653 | 0.169591 | opening cb-left: 0.0031 |
| `lamp.spinner-3.emitter` | 0.723312 | 0.524941 | opening spinner-1600: 0.0054 |
| `lamp.right-return-lane-spot-number.emitter` | 0.771034 | 0.642027 | opening spot-right: 0.0015 |
| `lamp.center-bank-right-wow.emitter` | 0.52413 | 0.142866 | opening cb-right: 0.0028 |
| `lamp.drop-target-4.emitter` | 0.254522 | 0.31118 | opening drop-4: 0.0035 |
| `lamp.drop-target-8.emitter` | 0.25572 | 0.366852 | opening drop-8: 0.0027 |
| `lamp.wow-target-4.emitter` | 0.316953 | 0.31036 | opening wow-4: 0.0030 |
| `lamp.wow-target-8.emitter` | 0.316123 | 0.366351 | opening wow-8: 0.0032 |
| `lamp.special-target-4.emitter` | 0.37837 | 0.31118 | opening special-4: 0.0024 |
| `lamp.special-target-8.emitter` | 0.37837 | 0.367171 | opening special-8: 0.0014 |
| `lamp.loop-10k.emitter` | 0.414823 | 0.243689 | opening loop-10: 0.0019 |
| `lamp.loop-top-value.emitter` | 0.245175 | 0.184392 | opening loop-173: 0.0023 |
| `lamp.bonus-5-and-capture-ball.emitter.1` | 0.538317 | 0.668767 | opening bonus-5: 0.0008 |
| `lamp.bonus-5-and-capture-ball.emitter.2` | 0.173462 | 0.228309 | opening capture-wedge: 0.0056 |
| `lamp.bonus-1.emitter` | 0.449956 | 0.727423 | opening bonus-1: 0.0031 |
| `lamp.one-to-eight-lites-special.emitter` | 0.419038 | 0.395828 | opening lites-special: 0.0012 |
| `lamp.spinner-4.emitter` | 0.75319 | 0.500977 | opening spinner-2500: 0.0012 |
| `lamp.left-return-lane-spot-number.emitter` | 0.131549 | 0.639362 | opening spot-left: 0.0006 |
| `device.right-slingshot.effect` | 0.679 | 0.693 | opening sling-right-kicker |
| `device.left-slingshot.effect` | 0.225 | 0.692 | opening sling-left-kicker |
| `device.right-bank-reset.effect` | 0.798909 | 0.24055 | middle of rb-end-rear and rb-end-front: 0.0053 |
| `device.center-bank-reset.effect` | 0.442232 | 0.129934 | middle of cb-end-left and cb-end-right: 0.0020 |
| `device.pop-bumper.effect` | 0.557929 | 0.241023 | opening bumper-hole: 0.0054 |
| `device.outhole-kicker.effect` | 0.604 | 0.953 | opening outhole |
| `device.kick-out-hole.effect` | 0.057092 | 0.314136 | opening lock-hole: 0.0022 |
| `device.drop-target-7-knock-down.effect` | 0.142539 | 0.424732 | share 1 of 4 of the slot bank-b-end-rear to bank-b-end-front: 0.0045 |
| `device.drop-target-6-knock-down.effect` | 0.142954 | 0.340164 | share 3 of 4 of the slot bank-a-end-rear to bank-a-end-front: 0.0022 |
| `device.drop-target-5-knock-down.effect` | 0.142539 | 0.453947 | share 2 of 4 of the slot bank-b-end-rear to bank-b-end-front: 0.0016 |
| `device.drop-target-4-knock-down.effect` | 0.143369 | 0.311462 | share 2 of 4 of the slot bank-a-end-rear to bank-a-end-front: 0.0016 |
| `device.drop-target-3-knock-down.effect` | 0.142539 | 0.484084 | share 3 of 4 of the slot bank-b-end-rear to bank-b-end-front: 0.0032 |
| `device.drop-target-2-knock-down.effect` | 0.143369 | 0.282965 | share 1 of 4 of the slot bank-a-end-rear to bank-a-end-front: 0.0040 |
| `device.drop-target-1-knock-down.effect` | 0.142539 | 0.512991 | share 4 of 4 of the slot bank-b-end-rear to bank-b-end-front: 0.0060 |
| `device.eight-bank-reset.effect` | 0.142876 | 0.397273 | middle of bank-a-end-rear and bank-a-end-front and bank-b-end-rear and bank-b-end-front: 0.0012 |
| `device.loop-drop-target-reset.effect` | 0.221041 | 0.159031 | middle of loop-end-left and loop-end-right: 0.0052 |
| `device.right-flipper.effect` | 0.632455 | 0.817821 | opening flipper-right: 0.0041 |
| `device.left-flipper.effect` | 0.26744 | 0.817223 | opening flipper-left: 0.0040 |

## Defects of the retained table

- The retained table's trigger sw38 writes switch 39 and its trigger sw1 has no handler; the placements follow the manual's location drawing.
- The retained table shows the dead bumper's lamp on the window `7000 ADVANCE SPINNER TO TOP VALUE`, whose socket carries the general-illumination wires on three wired undersides.

## Excluded table objects

- The L<n>b, L<n>c, l27b and f<n> lights and flashers and Bumper1Light: glows and second lights of an insert; each window is placed at the one light that lies on it
- L30: placed as the general-illumination bulb of its window, not as the dead bumper's lamp the script binds it to
- LDrop<bank><n> lights (collection dtLeftLights): drop-target glows the script switches from the target hit events, not lamp outputs
- GI_<n> and Light<n> lights (collection GI): each general-illumination bulb is placed at its BulbFil<n> filament, not at its glow
- BulbTop<n> primitives: the glass tops of the same 25 general-illumination bulbs
- LED and led display-segment flashers, the BG backglass flashers and the Flasher<n> lighting overlays: backbox and render helpers, not playfield devices
- RightSlingShot and LeftSlingShot walls: the rubbers; the leaf switches and the kickers are placed at their openings
- Gate sw4 and Trigger sw40: each lies more than 0.02 from its opening, so the opening places the device
- Drain and BallRelease kickers: the virtual trough's entry and its shooter-lane exit, not physical trough positions
- Gate1, Gate2, Gate6, BallReleaseGate and the hidden Gate3: passive or helper gates with no controller binding

## Retained evidence

- Extraction manifest `external:pinmame-vpx-sources/stern/nine-ball-1980/archive/extracted-vpxtool.manifest.json`, SHA-256 `4a4b69caf8ad25f5e082e8581a5cbe97b9c453ea1d8b84f19d6cd309e2019f4f`, 1303 files, 93067588 bytes.
- Object-centre dump of every extracted game item at `external:pinmame-review-artifacts/nine-ball-1980/table-geometry.json`.
- Photographs `external:pinmame-manuals/by-machine/stern.nine-ball.1980/pinside/manifest.json`, SHA-256 `5a824f2fb13414ced28321a8099327ca56445b8c1ec8816979186232c9062132`.
