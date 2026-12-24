# Meteor (Stern, 1979) spatial review

Coverage: **author_ready**. 133 placements on 106 devices, all validated. Cabinet, backbox, option-switch, virtual and unused devices carry controlled `not_applicable` records (22 cabinet_or_service, 32 dip_switch, 1 internal_nonvisual, 8 unused, 3 virtual).

## Coordinate frame

The frame is the retained `Meteor (Stern 1979).vpx` (bord, 1.0, December 2020) at SHA-256 `0f8c826c3e9565835189b79d599a1dd72aa5dd20e1347d6fab8477fa1ff65614`; its embedded script (SHA-256 `b5a7109e18348aabe6aaa1b16f539110ba3df33deaef99eae1a84f7bfb23098a`) is the pinned corpus script with whitespace differences. Exact playfield bounds are left 0, top 0, right 952.9412, bottom 1976.4706, and a table object is x/952.9412 and y/1976.4706 rounded to six decimal places. Coordinate convention: x=0 left, x=1 right; y=0 rear/backglass, y=1 apron, in normalized VPX/player view.

Photographs of real boards are registered to that frame. Every point was read from enlarged tiles of the photographs in a separate reading pass, without the coordinates of the table. Each photograph is fitted by the table objects its controls name (lane triggers, star rollovers, bumpers, flippers and lighting bulbs on the bare boards, insert lights as well on the board with its sockets). A control at or near a position takes no part in measuring or checking it. A placement is a table object that lies within 0.02 of its opening, or the opening itself; each opening is read on at least two photographs.

## Fits of the photographs

| Photograph | What it shows | Controls | Largest offset | Largest offset when left out |
| --- | --- | ---: | ---: | ---: |
| a-top | Pinside post 7921338: a bare board from above | 19 | 0.0054 | 0.0077 |
| a-underside | Pinside post 7921338: the same board, bare, from below | 19 | 0.0044 | 0.0062 |
| b-top | Pinside post 7793330: a second bare board from above | 19 | 0.004 | 0.0056 |
| b-underside | Pinside post 7793330: the second board, bare, from below | 19 | 0.0048 | 0.0055 |
| c-top | Pinside post 8173698: a third bare board from above | 19 | 0.0042 | 0.0058 |
| c-underside | Pinside post 8173698: the third board, bare, from below | 19 | 0.0039 | 0.0045 |
| e-sockets | Pinside post 6406863: another board from below with its lamp sockets and lighting wires, without mechanisms | 42 | 0.0053 | 0.0062 |

## Evidence decisions

- Lamps: the scripts bind 61 insert lights to the 56 playfield lamps. Each lies on one insert opening of the board, and the feature printed or mounted there is the one the lamp list names. The bulb stands in its socket under the insert. Lamps 5, 9 and 25 light two inserts each, and 27 and 29 an outlane insert and a scoring bumper.
- Three-banks: the playfield sheet prints each bank's matrix cells top, lower and middle; the known-working scripts bind them top, middle and lower. In six retained runs the ROM awards the special, which the manual puts on the center target, on 11, 21 and 24 only, the cells the sheet calls the middle ones. The placements follow the sheet; the crossed binding is a defect of the scripts.
- Drop targets: each stands in the slot of its bank, so its table wall is checked against its even share of the slot between the slot's two ends.
- Spinner: its table object is checked by the end of its wire at the round opening of the switch and by the four posts beside the lane that carry its bracket.
- Slingshots: each has two leaf switches in its two inner round openings and its kicker's arm in the opening between them; the outer two openings hold general-illumination bulbs.
- Outhole: the blade of the switch reaches into the cut-out from its bracket under the board, so the switch and the kicker's action are placed at the middle of the cut-out.
- The upper right flipper's series `E.O.S.` contact is the second pair of contact leaves on the lower right flipper's assembly. On one complete board seen from below that flipper's contact stack clearly holds two pairs, each in front of its own lug of the crank, and the other two flippers' stacks one pair; on a second board its stack is as wide but its leaves are less clear.
- General illumination: 19 bulbs. One board photographed from below with only its sockets and lighting wires shows every board-mounted one. The openings at both ends of the arch hold no socket there, although the table draws a bulb at the left one. The thumper bumper's cap has its own bulb: it is lit on two photographs of the machine at play, and no controlled lamp names it.
- The world-space mesh source is the vpxtool git:v0.33.3 `export obj --units vpu` export of the retained table, `stern/meteor-1979/world-obj/Meteor (Stern 1979).obj` under the VPX sources root (SHA-256 `d971105c3b755f73d08ec18dea5ad007cae2b8bd45804538cd749dcc8af24bc5`, 31095858 bytes, outside Git), whose x and y are playfield VPX units.
- The two passive scoring bumpers are baked-mesh primitives at the origin, invisible collidables that the export leaves out. Each is placed on the world-space bounding-box centre of its mesh in the same export of a visibility-only derivative, `stern/meteor-1979/bumpers-visible/Meteor (Stern 1979) bumpers visible.vpx` (SHA-256 `08409a84fcac343ff26117e32f785644d7c2975f535f26be8eed37e3e10ac718`, outside Git): the retained extraction with `is_visible` set to true in `Primitive.bumper2.json` and `Primitive.bumper3.json` and nothing else changed, assembled with vpxtool. Its re-extraction differs from the retained extraction only in those two files, and its export, `stern/meteor-1979/bumpers-visible/world-obj/Meteor (Stern 1979) bumpers visible.obj` (SHA-256 `8080122eda9a0258560a94383fd7d96f3de068b2550a44a2dd647410e7ad3d53`, 31136534 bytes), adds only those two objects to the table's, every other object's vertices unchanged. The exported centres equal the primitive's position plus each local vertex times its size (185.274, no rotation) within 0.0001 VPX units, and fall within 1.3 VPX units of each bumper's own light.

## Explicit projections

- pinmame.output.solenoid 3: Placed at the middle of the targets it raises; the coil hangs under the bank.
- pinmame.output.solenoid 7: Placed at the middle of the targets it raises; the coil hangs under the bank.
- pinmame.output.solenoid 9: Placed at the middle of the targets it raises; the coil hangs under the bank.
- pinmame.output.solenoid 13: Placed at the middle of the targets it raises; the coil hangs under the bank.
- pinmame.output.solenoid 4: Placed on the target it knocks down; the coil sits behind the target under the board.
- pinmame.output.solenoid 5: Placed on the target it knocks down; the coil sits behind the target under the board.
- pinmame.output.solenoid 8: Placed on the target it knocks down; the coil sits behind the target under the board.
- pinmame.output.solenoid 11: Placed on the target it knocks down; the coil sits behind the target under the board.
- pinmame.output.solenoid 12: Placed on the target it knocks down; the coil sits behind the target under the board.
- pinmame.output.solenoid 14: Placed on the target it knocks down; the coil sits behind the target under the board.
- pinmame.output.solenoid 15: Placed at the outhole, where its plunger lifts the ball.
- physical.input.direct 1: Placed at the left flipper's shaft: the end-of-stroke contact is mounted on its assembly.
- physical.input.direct 2: Placed at the right flippers' shafts: each end-of-stroke contact is mounted on its flipper's assembly.
- physical.input.direct 6: Placed at the lower right flipper's shaft: the contact is the second pair of leaves on that flipper's assembly.

## Openings outside the controls of a photograph

Each is claimed on photographs of two different boards, whose fits predict the outermost controls when those are left out:

- `collect-left`: the boards agree within 0.0012; c-top: 0.0435 beyond its controls, 3 controls held out over 0.2512, worst error 0.005; a-top: 0.0439 beyond its controls, 3 controls held out over 0.2512, worst error 0.0068.
- `collect-right`: the boards agree within 0.0018; c-top: 0.0447 beyond its controls, 3 controls held out over 0.1319, worst error 0.0043; a-top: 0.0459 beyond its controls, 3 controls held out over 0.1319, worst error 0.0045.
- `dead-left`: the boards agree within 0.0019; c-top: 0.0743 beyond its controls, 4 controls held out over 0.2562, worst error 0.0068; a-top: 0.0743 beyond its controls, 4 controls held out over 0.2562, worst error 0.01.
- `dead-right`: the boards agree within 0.0019; c-top: 0.0425 beyond its controls, 3 controls held out over 0.1844, worst error 0.0058; a-top: 0.0425 beyond its controls, 3 controls held out over 0.1844, worst error 0.005.
- `flipper-left`: the boards agree within 0.0018; c-top: 0.0729 beyond its controls, 3 controls held out over 0.2885, worst error 0.0052; a-top: 0.0729 beyond its controls, 3 controls held out over 0.2885, worst error 0.0055.
- `flipper-right`: the boards agree within 0.0042; c-top: 0.0718 beyond its controls, 4 controls held out over 0.2291, worst error 0.0094; a-top: 0.0734 beyond its controls, 4 controls held out over 0.2291, worst error 0.0107.
- `gi-left-1`: the boards agree within 0.0011; c-top: 0.0091 beyond its controls, 2 controls held out over 0.1196, worst error 0.0022; a-top: 0.0101 beyond its controls, 2 controls held out over 0.1196, worst error 0.0036.
- `gi-left-2`: the boards agree within 0.0008; c-top: 0.0032 beyond its controls, 2 controls held out over 0.0737, worst error 0.0037; a-top: 0.0037 beyond its controls, 2 controls held out over 0.0737, worst error 0.005.
- `gi-left-3`: the boards agree within 0.0005; c-top: 0.0052 beyond its controls, 2 controls held out over 0.0719, worst error 0.0041; a-top: 0.0052 beyond its controls, 2 controls held out over 0.0719, worst error 0.0049.
- `gi-left-4`: the boards agree within 0.0006; c-top: 0.0023 beyond its controls, 2 controls held out over 0.0719, worst error 0.0041; a-top: 0.0029 beyond its controls, 2 controls held out over 0.0719, worst error 0.0049.
- `gi-rear-left`: the boards agree within 0.0014; c-top: 0.1065 beyond its controls, 6 controls held out over 0.3089, worst error 0.009; a-top: 0.1065 beyond its controls, 6 controls held out over 0.3089, worst error 0.0164.
- `gi-rear-right`: the boards agree within 0.0013; c-top: 0.1428 beyond its controls, 8 controls held out over 0.3457, worst error 0.0045; a-top: 0.1428 beyond its controls, 8 controls held out over 0.3457, worst error 0.0116.
- `gi-star-1`: the boards agree within 0.0008; c-top: 0.0173 beyond its controls, 2 controls held out over 0.1606, worst error 0.0044; a-top: 0.0181 beyond its controls, 2 controls held out over 0.1606, worst error 0.0032.
- `gi-star-2`: the boards agree within 0.0003; c-top: 0.0172 beyond its controls, 2 controls held out over 0.1113, worst error 0.0033; a-top: 0.0172 beyond its controls, 2 controls held out over 0.1113, worst error 0.0033.
- `lane-left-outer`: the boards agree within 0.0007; c-top: 0.0742 beyond its controls, 4 controls held out over 0.1765, worst error 0.0065; a-top: 0.0749 beyond its controls, 4 controls held out over 0.1765, worst error 0.009.
- `lane-right-outer`: the boards agree within 0.0074; c-top: 0.0622 beyond its controls, 3 controls held out over 0.1899, worst error 0.0064; a-top: 0.0622 beyond its controls, 3 controls held out over 0.1899, worst error 0.0055.
- `outhole`: the boards agree within 0.0055; c-top: 0.119 beyond its controls, 6 controls held out over 0.3712, worst error 0.0083; a-top: 0.119 beyond its controls, 6 controls held out over 0.3712, worst error 0.0138.
- `spinner-post-right-front`: the boards agree within 0.0025; c-top: 0.0189 beyond its controls, 5 controls held out over 0.0751, worst error 0.0041; a-top: 0.0213 beyond its controls, 5 controls held out over 0.0751, worst error 0.0064.
- `spinner-post-right-rear`: the boards agree within 0.0017; c-top: 0.0191 beyond its controls, 5 controls held out over 0.0751, worst error 0.0041; a-top: 0.0203 beyond its controls, 5 controls held out over 0.0751, worst error 0.0064.
- `star-upper`: the boards agree within 0.001; c-top: 0.0473 beyond its controls, 3 controls held out over 0.1153, worst error 0.0037; a-top: 0.0473 beyond its controls, 3 controls held out over 0.1153, worst error 0.0043.

## Openings that place nothing

- (0.06, 0.117): the left end of the arch, an empty opening: no socket on three boards photographed from below.
- (0.947, 0.106): the right end of the arch, an empty opening: no socket on three boards photographed from below.
- (0.942, 0.025): a large hole in the rear right corner, whose use no source names.
- (0.122, 0.925): a large hole under the apron at the front left; on one complete board from below a leaf switch with a weighted long blade hangs at it, a tilt or slam contact that no sheet locates.
- (0.71, 0.969): a slot under the apron, right of the outhole, whose use no source names.
- (0.778, 0.953): a round hole under the apron at the front right, whose use no source names.
- (0.523, 0.982): a round hole at the front edge, whose use no source names.

## Openings of the board

| Opening | x | y | Offsets of the checks |
| --- | ---: | ---: | --- |
| bumper-hole | 0.351 | 0.347 | a-top 0.0019, b-top 0.0027, a-underside 0.0004, b-underside 0.0041, c-underside 0.0015, e-sockets 0.0036, bumper1 0.0019 |
| clover | 0.602 | 0.338 | a-top 0.0017, b-top 0.0017, a-underside 0.0035, b-underside 0.001, c-underside 0.0019, e-sockets 0.005, tsw4 0.0062 |
| clover-rear | 0.602 | 0.331 | a-top 0.0012, b-top 0.0012, a-underside 0.0011, b-underside 0.001, c-underside 0.0009 |
| collect-left | 0.061 | 0.74 | a-top 0.0012, b-top 0.0035, a-underside 0.0013, b-underside 0.0018, c-underside 0.0027, e-sockets 0.0007, L29 0.0004 |
| collect-right | 0.854 | 0.748 | a-top 0.0018, b-top 0.0037, a-underside 0.0027, b-underside 0.0004, c-underside 0.0022, e-sockets 0.0036, L27 0.0025 |
| dead-left | 0.102 | 0.165 | a-top 0.0019, b-top 0.0005, a-underside 0.0013, b-underside 0.001, c-underside 0.0027, e-sockets 0.002, bumper3 0.001 |
| dead-right | 0.684 | 0.113 | a-top 0.0019, b-top 0.0007, a-underside 0.0003, b-underside 0.0017, c-underside 0.0011, e-sockets 0.0039, bumper2 0.003 |
| drop-e1 | 0.437 | 0.225 | a-top 0.0018, b-top 0.0003, a-underside 0.0026, b-underside 0.003, c-underside 0.0013, L42 0.0016 |
| drop-e2 | 0.532 | 0.192 | a-top 0.0043, b-top 0.0005, a-underside 0.0023, b-underside 0.0031, c-underside 0.0014, L10 0.0019 |
| drop-m | 0.39 | 0.241 | a-top 0.0019, b-top 0.0019, a-underside 0.0025, b-underside 0.0034, c-underside 0.0022, L58 0.002 |
| drop-o | 0.579 | 0.175 | a-top 0.0003, b-top 0.0006, a-underside 0.0004, b-underside 0.0016, c-underside 0.0004, L57 0.001 |
| drop-r | 0.628 | 0.159 | a-top 0.0023, b-top 0.0008, a-underside 0.0025, b-underside 0.0017, c-underside 0.001, L41 0.0013 |
| drop-t | 0.484 | 0.209 | a-top 0.0011, b-top 0.0009, a-underside 0.0025, b-underside 0.0016, c-underside 0.001, L26 0.0019 |
| flipper-left | 0.276 | 0.811 | a-top 0.0018, b-top 0.0013, a-underside 0.0021, b-underside 0.0012, c-underside 0.0015, e-sockets 0.0043, LeftFlipper 0.0058 |
| flipper-right | 0.633 | 0.815 | a-top 0.0042, b-top 0.0009, a-underside 0.0013, b-underside 0.0003, c-underside 0.002, e-sockets 0.0004, RightFlipper 0.0006 |
| flipper-upper | 0.631 | 0.287 | a-top 0.0011, b-top 0.0007, a-underside 0.0008, b-underside 0.0007, c-underside 0.0007, e-sockets 0.0029, RightFlipper001 0.0013 |
| gi-island-1 | 0.451 | 0.118 | a-top 0.0006, b-top 0.0006, a-underside 0.0002, b-underside 0.0006, c-underside 0.0005, e-sockets 0.0065, Light017 0.0029 |
| gi-island-2 | 0.361 | 0.157 | a-top 0.0004, b-top 0.0018, a-underside 0.0008, b-underside 0.0023, c-underside 0.0013, e-sockets 0.0069, Light019 0.0022 |
| gi-left-1 | 0.07 | 0.287 | a-top 0.0011, b-top 0.003, a-underside 0.0023, b-underside 0.0034, c-underside 0.0014, e-sockets 0.0029, Light005 0.0024 |
| gi-left-2 | 0.064 | 0.374 | a-top 0.0008, b-top 0.0006, a-underside 0.0014, b-underside 0.0014, c-underside 0.0015, e-sockets 0.002, Light016 0.0014 |
| gi-left-3 | 0.059 | 0.449 | a-top 0.0005, b-top 0.001, a-underside 0.0012, b-underside 0.0032, c-underside 0.0021, e-sockets 0.0026, Light015 0.0038 |
| gi-left-4 | 0.061 | 0.582 | a-top 0.0006, b-top 0.0014, a-underside 0.001, b-underside 0.0028, c-underside 0.0025, e-sockets 0.0033, Light014 0.0015 |
| gi-rear-left | 0.128 | 0.047 | a-top 0.0014, b-top 0.0012, a-underside 0.0003, b-underside 0.0013, c-underside 0.0003, e-sockets 0.0035 |
| gi-rear-right | 0.885 | 0.047 | a-top 0.0013, b-top 0.0014, a-underside 0.0005, b-underside 0.001, c-underside 0.0003, e-sockets 0.0022 |
| gi-right-1 | 0.862 | 0.401 | c-top 0.0011, a-top 0.0024, b-top 0.0011, b-underside 0.001, c-underside 0.0007, e-sockets 0.0016, Light009 0.0033 |
| gi-right-2 | 0.86 | 0.453 | a-top 0.0023, b-top 0.0006, a-underside 0.001, b-underside 0.001, c-underside 0.0009, e-sockets 0.002, Light008 0.0038 |
| gi-right-3 | 0.857 | 0.587 | c-top 0.0036, a-top 0.0031, a-underside 0.0027, b-underside 0.0022, c-underside 0.0023, e-sockets 0.0015, Light001 0.0006 |
| gi-star-1 | 0.847 | 0.184 | a-top 0.0008, b-top 0.0011, a-underside 0.0001, b-underside 0.0004, c-underside 0.0002, e-sockets 0.0018, Light003 0.0018 |
| gi-star-2 | 0.866 | 0.213 | a-top 0.0003, b-top 0.0012, a-underside 0.0008, b-underside 0.0005, c-underside 0.0004, e-sockets 0.003, Light004 0.0014 |
| gi-upper-flipper | 0.764 | 0.264 | a-top 0.0013, b-top 0.0005, a-underside 0.0009, b-underside 0.0008, c-underside 0.0007, e-sockets 0.0018 |
| lane-left-inner | 0.133 | 0.698 | a-top 0.0015, b-top 0.0028, a-underside 0.0027, b-underside 0.0024, c-underside 0.002, e-sockets 0.0009, sw37 0.0044 |
| lane-left-outer | 0.059 | 0.691 | a-top 0.0007, b-top 0.0012, a-underside 0.0008, b-underside 0.0025, c-underside 0.0015, e-sockets 0.0017, sw35 0.0037 |
| lane-right-inner | 0.779 | 0.701 | a-top 0.0019, b-top 0.0028, a-underside 0.0017, b-underside 0.0013, c-underside 0.0002, e-sockets 0.0034, sw36 0.0012 |
| lane-right-outer | 0.857 | 0.696 | a-top 0.0074, b-top 0.0014, a-underside 0.002, b-underside 0.001, c-underside 0.0005, e-sockets 0.0026, sw34 0.003 |
| ll-end-front | 0.084 | 0.523 | a-top 0.0051, b-top 0.0036, a-underside 0.0016, b-underside 0.0043, c-underside 0.0018, e-sockets 0.0043 |
| ll-end-rear | 0.137 | 0.453 | a-top 0.0043, b-top 0.0032, a-underside 0.0021, b-underside 0.0042, c-underside 0.0028, e-sockets 0.0023 |
| mult-1 | 0.624 | 0.614 | a-top 0.0025, b-top 0.0029, a-underside 0.0004, b-underside 0.0003, c-underside 0.0015, e-sockets 0.0042, L15 0.0031 |
| mult-2 | 0.624 | 0.584 | a-top 0.0019, b-top 0.0012, a-underside 0.0008, b-underside 0.0012, c-underside 0.001, e-sockets 0.003, L31 0.0028 |
| mult-4 | 0.624 | 0.554 | a-top 0.0015, b-top 0.0016, a-underside 0.0009, b-underside 0.0004, c-underside 0.0019, e-sockets 0.0014, L47 0.0047 |
| outhole | 0.561 | 0.934 | a-top 0.0055, b-top 0.0028, a-underside 0.0081, b-underside 0.0106, c-underside 0.0082 |
| r1-1 | 0.341 | 0.588 | a-top 0.0017, b-top 0.0023, a-underside 0.0007, b-underside 0.0035, c-underside 0.0009, L50 0.0033 |
| r1-2 | 0.342 | 0.565 | a-top 0.0006, b-top 0.0026, a-underside 0.0028, b-underside 0.0047, c-underside 0.0033, L34 0.0027 |
| r1-3 | 0.343 | 0.541 | a-top 0.0011, b-top 0.003, a-underside 0.0028, b-underside 0.0043, c-underside 0.0029, L18 0.0014 |
| r1-4 | 0.342 | 0.517 | a-top 0.001, b-top 0.0021, a-underside 0.0007, b-underside 0.0026, c-underside 0.0019, L2 0.0036 |
| r1-5 | 0.341 | 0.494 | a-top 0.0011, b-top 0.0018, a-underside 0.0004, b-underside 0.0009, c-underside 0.0015, L49 0.0041 |
| r1-6 | 0.341 | 0.471 | a-top 0.0005, b-top 0.0016, a-underside 0.0009, b-underside 0.0007, c-underside 0.0014, L33 0.0049 |
| r1-7 | 0.342 | 0.447 | a-top 0.0013, b-top 0.0025, a-underside 0.0013, b-underside 0.0015, c-underside 0.0026, L17 0.0026 |
| r2-1 | 0.392 | 0.588 | a-top 0.0006, b-top 0.0039, a-underside 0.0031, b-underside 0.0039, c-underside 0.0033, L52 0.0027 |
| r2-2 | 0.392 | 0.564 | a-top 0.0014, b-top 0.0034, a-underside 0.0022, b-underside 0.0011, c-underside 0.0037, L36 0.0022 |
| r2-3 | 0.393 | 0.541 | a-top 0.0018, b-top 0.0036, a-underside 0.0035, b-underside 0.0041, c-underside 0.004, L20 0.0024 |
| r2-4 | 0.392 | 0.518 | a-top 0.0008, b-top 0.0023, a-underside 0.001, b-underside 0.0012, c-underside 0.0028, L4 0.003 |
| r2-5 | 0.391 | 0.494 | a-top 0.0013, b-top 0.0019, a-underside 0.001, b-underside 0.0018, c-underside 0.0017, L51 0.0036 |
| r2-6 | 0.392 | 0.471 | a-top 0.0007, b-top 0.0022, a-underside 0.0008, b-underside 0.0008, c-underside 0.0014, L35 0.0033 |
| r2-7 | 0.391 | 0.447 | a-top 0.0006, b-top 0.0015, a-underside 0.0016, b-underside 0.0016, c-underside 0.002, L19 0.0023 |
| r3-1 | 0.442 | 0.588 | a-top 0.0007, b-top 0.0037, a-underside 0.0024, b-underside 0.0031, c-underside 0.0025, L54 0.0026 |
| r3-2 | 0.441 | 0.565 | a-top 0.0011, b-top 0.003, a-underside 0.0028, b-underside 0.0026, c-underside 0.0035, L38 0.0027 |
| r3-3 | 0.441 | 0.541 | a-top 0.0016, b-top 0.0031, a-underside 0.0009, b-underside 0.0024, c-underside 0.001, L22 0.0013 |
| r3-4 | 0.441 | 0.518 | a-top 0.0019, b-top 0.0024, a-underside 0.0006, b-underside 0.0009, c-underside 0.0019, L6 0.003 |
| r3-5 | 0.441 | 0.495 | a-top 0.0014, b-top 0.0025, a-underside 0.0016, b-underside 0.0015, c-underside 0.0022, L53 0.0039 |
| r3-6 | 0.44 | 0.471 | a-top 0.0023, b-top 0.0012, a-underside 0.0009, b-underside 0.0012, c-underside 0.0019, L37 0.0042 |
| r3-7 | 0.441 | 0.447 | a-top 0.001, b-top 0.0021, a-underside 0.0004, b-underside 0.0026, c-underside 0.0016, L21 0.002 |
| rb-end-front | 0.838 | 0.529 | a-top 0.0006, b-top 0.0028, a-underside 0.0042, b-underside 0.0049, c-underside 0.006, e-sockets 0.0044 |
| rb-end-rear | 0.782 | 0.456 | a-top 0.0017, b-top 0.0025, a-underside 0.0037, b-underside 0.0015, c-underside 0.0022, e-sockets 0.0059 |
| shoot-again | 0.454 | 0.743 | a-top 0.0027, b-top 0.0032, a-underside 0.0026, b-underside 0.0014, c-underside 0.0043, e-sockets 0.0052, L11 0.001 |
| six-end-left | 0.302 | 0.205 | a-top 0.0042, b-top 0.0006, a-underside 0.0023, b-underside 0.0042, c-underside 0.0011, e-sockets 0.0035 |
| six-end-right | 0.577 | 0.108 | a-top 0.0016, b-top 0.0012, a-underside 0.001, b-underside 0.0008, c-underside 0.0016, e-sockets 0.0071 |
| sling-left-1 | 0.197 | 0.647 | a-top 0.0008, b-top 0.002, a-underside 0.0013, b-underside 0.0021, c-underside 0.002, Light012 0.0014 |
| sling-left-2 | 0.222 | 0.663 | a-top 0.0012, b-top 0.0019, a-underside 0.0013, b-underside 0.0017, c-underside 0.0005, e-sockets 0.0014 |
| sling-left-3 | 0.25 | 0.709 | a-top 0.0014, b-top 0.0018, a-underside 0.001, b-underside 0.0009, c-underside 0.0012, e-sockets 0.0027 |
| sling-left-4 | 0.241 | 0.725 | a-top 0.0015, b-top 0.0018, a-underside 0.0019, b-underside 0.0011, c-underside 0.0009, e-sockets 0.0058, Light011 0.0017 |
| sling-left-kicker | 0.23 | 0.686 | a-top 0.001, b-top 0.0045, a-underside 0.0026, b-underside 0.0024, c-underside 0.0023, e-sockets 0.0011 |
| sling-right-1 | 0.721 | 0.651 | a-top 0.0006, b-top 0.0013, a-underside 0.0022, b-underside 0.0013, c-underside 0.0017, e-sockets 0.0043, Light013 0.0038 |
| sling-right-2 | 0.696 | 0.666 | a-top 0.0004, b-top 0.002, a-underside 0.0022, b-underside 0.001, c-underside 0.0015, e-sockets 0.0016 |
| sling-right-3 | 0.665 | 0.712 | a-top 0.0013, b-top 0.0023, a-underside 0.0016, b-underside 0.0012, c-underside 0.0014, e-sockets 0.0026 |
| sling-right-4 | 0.676 | 0.728 | a-top 0.0012, b-top 0.0015, a-underside 0.0023, b-underside 0.0013, c-underside 0.0017, e-sockets 0.001, Light010 0.0043 |
| sling-right-kicker | 0.688 | 0.685 | a-top 0.0006, b-top 0.0032, a-underside 0.0009, b-underside 0.0008, c-underside 0.0002, e-sockets 0.0019 |
| special-ll | 0.181 | 0.483 | a-top 0.0009, b-top 0.0036, a-underside 0.0005, b-underside 0.0024, c-underside 0.0022, e-sockets 0.0019, L1 0.0031 |
| special-r | 0.731 | 0.488 | a-top 0.0015, b-top 0.001, a-underside 0.001, b-underside 0.002, c-underside 0.0029, e-sockets 0.0023, L23 0.0044 |
| special-su | 0.601 | 0.386 | a-top 0.0002, b-top 0.0011, a-underside 0.0011, b-underside 0.0011, c-underside 0.001, e-sockets 0.0008, L7 0.0034 |
| special-tl | 0.211 | 0.312 | a-top 0.0001, b-top 0.0018, a-underside 0.0017, b-underside 0.0037, c-underside 0.0007, e-sockets 0.0004, L3 0.0018 |
| spinner-a | 0.8 | 0.295 | a-top 0.0008, b-top 0.0005, a-underside 0.0013, b-underside 0.0028, c-underside 0.0018, e-sockets 0.0043, L43 0.003 |
| spinner-b | 0.78 | 0.316 | a-top 0.0006, b-top 0.0013, a-underside 0.0019, b-underside 0.0014, c-underside 0.0006, e-sockets 0.0022, L59 0.001 |
| spinner-c | 0.76 | 0.337 | a-top 0.0021, b-top 0.0015, a-underside 0.0027, b-underside 0.002, c-underside 0.0016, e-sockets 0.0007, L12 0.0013 |
| spinner-d | 0.737 | 0.359 | a-top 0.0012, b-top 0.0023, a-underside 0.0022, b-underside 0.0019, c-underside 0.0015, e-sockets 0.001, L28 0.0022 |
| spinner-e | 0.715 | 0.381 | a-top 0.0008, b-top 0.0008, a-underside 0.0022, b-underside 0.0027, c-underside 0.0012, e-sockets 0.0034, L44 0.0038 |
| spinner-f | 0.695 | 0.401 | a-top 0.0014, b-top 0.0018, a-underside 0.0027, b-underside 0.0014, c-underside 0.0014, e-sockets 0.0009, L60 0.0029 |
| spinner-post-left-front | 0.738 | 0.281 | a-top 0.0009, b-top 0.0008 |
| spinner-post-left-rear | 0.732 | 0.257 | a-top 0.0008, b-top 0.0012 |
| spinner-post-right-front | 0.885 | 0.289 | a-top 0.0025, b-top 0.0014 |
| spinner-post-right-rear | 0.885 | 0.266 | a-top 0.0017, b-top 0.0002 |
| spot-left | 0.136 | 0.639 | a-top 0.0017, b-top 0.0041, a-underside 0.0011, b-underside 0.0032, c-underside 0.0021, e-sockets 0.0015, L25 0.0017 |
| spot-right | 0.774 | 0.644 | a-top 0.0029, b-top 0.0011, a-underside 0.0014, b-underside 0.0026, c-underside 0.0018, e-sockets 0.005, L9 0.0004 |
| spot-su | 0.601 | 0.462 | a-top 0.0006, b-top 0.0021, a-underside 0.0014, b-underside 0.0005, c-underside 0.0005, e-sockets 0.0018, L5 0.0034 |
| star-lower | 0.227 | 0.161 | a-top 0.0006, b-top 0.0011, a-underside 0.0005, b-underside 0.0026, c-underside 0.0013, e-sockets 0.0021, sw40 0.0005 |
| star-middle | 0.288 | 0.127 | a-top 0.0011, b-top 0.0021, a-underside 0.0011, b-underside 0.0019, c-underside 0.0008, e-sockets 0.0016, sw39 0.0011 |
| star-upper | 0.351 | 0.095 | a-top 0.001, b-top 0.0032, a-underside 0.0017, b-underside 0.0035, c-underside 0.0005, e-sockets 0.0056, sw38 0.0011 |
| tl-end-front | 0.128 | 0.361 | a-top 0.0005, b-top 0.0038, a-underside 0.0018, b-underside 0.0025, c-underside 0.0018, e-sockets 0.0014 |
| tl-end-rear | 0.15 | 0.285 | a-top 0.0034, b-top 0.0008, a-underside 0.0006, b-underside 0.0012, c-underside 0.0018, e-sockets 0.0031 |
| wow-e1 | 0.48 | 0.253 | a-top 0.0007, b-top 0.0015, a-underside 0.0017, b-underside 0.0027, c-underside 0.0009, L40 0.0015 |
| wow-e2 | 0.576 | 0.22 | a-top 0.0018, b-top 0.0014, a-underside 0.0029, b-underside 0.0015, c-underside 0.0009, L8 0.0006 |
| wow-ll | 0.159 | 0.513 | a-top 0.0026, b-top 0.0032, a-underside 0.002, b-underside 0.003, c-underside 0.0034, e-sockets 0.002, L62 0.0026 |
| wow-m | 0.431 | 0.269 | a-top 0.0011, b-top 0.0011, a-underside 0.0009, b-underside 0.0015, c-underside 0.0006, L56 0.0017 |
| wow-o | 0.623 | 0.204 | a-top 0.0016, b-top 0.001, a-underside 0.0023, b-underside 0.0015, c-underside 0.0015, L55 0.0009 |
| wow-r | 0.67 | 0.187 | a-top 0.0008, b-top 0.0009, a-underside 0.0009, b-underside 0.001, c-underside 0.0014, L39 0.0006 |
| wow-r3 | 0.756 | 0.517 | a-top 0.0017, b-top 0.0025, a-underside 0.0016, b-underside 0.0009, c-underside 0.0012, e-sockets 0.0008, L30 0.0029 |
| wow-su | 0.6 | 0.424 | a-top 0.0009, b-top 0.0007, a-underside 0.0008, b-underside 0.0014, c-underside 0.0011, e-sockets 0.0006, L14 0.0034 |
| wow-t | 0.527 | 0.237 | a-top 0.0003, b-top 0.0004, a-underside 0.0018, b-underside 0.0017, c-underside 0.0009, L24 0.0009 |
| wow-tl | 0.2 | 0.343 | a-top 0.0015, b-top 0.002, a-underside 0.0021, b-underside 0.0022, c-underside 0.001, e-sockets 0.0066, L46 0.0017 |

## Placements

| Placement | x | y | Checked by |
| --- | ---: | ---: | --- |
| `switch.stand-up-target.sensor` | 0.602446 | 0.344034 | opening clover: 0.0061 |
| `switch.spinner.sensor` | 0.816525 | 0.277044 | left end at the switch's opening: 0.0070; middle of the four bracket posts: 0.0075 |
| `switch.right-bank-top-target.sensor` | 0.787775 | 0.468886 | share 1 of 3 of the slot rb-end-rear to rb-end-front: 0.0036 |
| `switch.right-bank-bottom-target.sensor` | 0.824413 | 0.519594 | share 3 of 3 of the slot rb-end-rear to rb-end-front: 0.0051 |
| `switch.right-bank-middle-target.sensor` | 0.806784 | 0.494786 | share 2 of 3 of the slot rb-end-rear to rb-end-front: 0.0039 |
| `switch.upper-right-scoring-bumper.sensor` | 0.681092 | 0.112977 | opening dead-right: 0.0029 |
| `switch.upper-left-scoring-bumper.sensor` | 0.100851 | 0.165344 | opening dead-left: 0.0012 |
| `switch.thumper-bumper.sensor` | 0.35287 | 0.345608 | opening bumper-hole: 0.0023 |
| `switch.right-slingshot.sensor` | 0.696 | 0.666 | opening sling-right-2 |
| `switch.right-slingshot.sensor-front` | 0.665 | 0.712 | opening sling-right-3 |
| `switch.left-slingshot.sensor` | 0.222 | 0.663 | opening sling-left-2 |
| `switch.left-slingshot.sensor-front` | 0.25 | 0.709 | opening sling-left-3 |
| `switch.top-left-bank-top-target.sensor` | 0.153977 | 0.295787 | share 1 of 3 of the slot tl-end-rear to tl-end-front: 0.0079 |
| `switch.top-left-bank-bottom-target.sensor` | 0.138334 | 0.348773 | share 3 of 3 of the slot tl-end-rear to tl-end-front: 0.0067 |
| `switch.top-left-bank-middle-target.sensor` | 0.146498 | 0.322846 | share 2 of 3 of the slot tl-end-rear to tl-end-front: 0.0075 |
| `switch.lower-left-bank-top-target.sensor` | 0.13591 | 0.462591 | share 1 of 3 of the slot ll-end-rear to ll-end-front: 0.0080 |
| `switch.lower-left-bank-bottom-target.sensor` | 0.097662 | 0.514451 | share 3 of 3 of the slot ll-end-rear to ll-end-front: 0.0057 |
| `switch.lower-left-bank-middle-target.sensor` | 0.117304 | 0.48839 | share 2 of 3 of the slot ll-end-rear to ll-end-front: 0.0068 |
| `switch.meteor-bank-r-target.sensor` | 0.558834 | 0.117339 | share 6 of 6 of the slot six-end-left to six-end-right: 0.0049 |
| `switch.meteor-bank-o-target.sensor` | 0.512357 | 0.134032 | share 5 of 6 of the slot six-end-left to six-end-right: 0.0045 |
| `switch.meteor-bank-second-e-target.sensor` | 0.467966 | 0.150108 | share 4 of 6 of the slot six-end-left to six-end-right: 0.0058 |
| `switch.meteor-bank-t-target.sensor` | 0.420828 | 0.166237 | share 3 of 6 of the slot six-end-left to six-end-right: 0.0046 |
| `switch.meteor-bank-first-e-target.sensor` | 0.372395 | 0.183106 | share 2 of 6 of the slot six-end-left to six-end-right: 0.0029 |
| `switch.meteor-bank-m-target.sensor` | 0.325571 | 0.199655 | share 1 of 6 of the slot six-end-left to six-end-right: 0.0028 |
| `switch.outhole.sensor` | 0.561 | 0.934 | opening outhole |
| `switch.right-outlane.sensor` | 0.85452 | 0.697438 | opening lane-right-outer: 0.0029 |
| `switch.left-outlane.sensor` | 0.062351 | 0.689843 | opening lane-left-outer: 0.0035 |
| `switch.right-return-lane.sensor` | 0.778239 | 0.701525 | opening lane-right-inner: 0.0009 |
| `switch.left-return-lane.sensor` | 0.136974 | 0.70037 | opening lane-left-inner: 0.0046 |
| `switch.upper-rollover-button.sensor` | 0.351155 | 0.096427 | opening star-upper: 0.0014 |
| `switch.middle-rollover-button.sensor` | 0.287935 | 0.128408 | opening star-middle: 0.0014 |
| `switch.lower-rollover-button.sensor` | 0.227336 | 0.161495 | opening star-lower: 0.0006 |
| `switch.left-flipper-end-of-stroke-contact.sensor` | 0.270252 | 0.813319 | opening flipper-left: 0.0062 |
| `switch.right-flipper-end-of-stroke-contacts.sensor.1` | 0.6329 | 0.815022 | opening flipper-right: 0.0001 |
| `switch.right-flipper-end-of-stroke-contacts.sensor.2` | 0.632038 | 0.285885 | opening flipper-upper: 0.0015 |
| `switch.upper-right-flipper-series-eos-contact.sensor` | 0.6329 | 0.815022 | opening flipper-right: 0.0001 |
| `gi.general-illumination.emitter.2` | 0.448407 | 0.119192 | opening gi-island-1: 0.0029 |
| `gi.general-illumination.emitter.3` | 0.359815 | 0.158299 | opening gi-island-2: 0.0018 |
| `gi.general-illumination.emitter.4` | 0.84681 | 0.185759 | opening gi-star-1: 0.0018 |
| `gi.general-illumination.emitter.5` | 0.866748 | 0.214423 | opening gi-star-2: 0.0016 |
| `gi.general-illumination.emitter.6` | 0.068094 | 0.285808 | opening gi-left-1: 0.0022 |
| `gi.general-illumination.emitter.7` | 0.602788 | 0.330823 | opening clover-rear: 0.0008 |
| `gi.general-illumination.emitter.8` | 0.064362 | 0.373226 | opening gi-left-2: 0.0009 |
| `gi.general-illumination.emitter.9` | 0.865537 | 0.4002 | opening gi-right-1: 0.0036 |
| `gi.general-illumination.emitter.10` | 0.062131 | 0.447651 | opening gi-left-3: 0.0034 |
| `gi.general-illumination.emitter.11` | 0.864035 | 0.452084 | opening gi-right-2: 0.0041 |
| `gi.general-illumination.emitter.12` | 0.061585 | 0.581049 | opening gi-left-4: 0.0011 |
| `gi.general-illumination.emitter.13` | 0.85707 | 0.587348 | opening gi-right-3: 0.0004 |
| `gi.general-illumination.emitter.14` | 0.196601 | 0.645905 | opening sling-left-1: 0.0012 |
| `gi.general-illumination.emitter.15` | 0.717729 | 0.648824 | opening sling-right-1: 0.0039 |
| `gi.general-illumination.emitter.16` | 0.23889 | 0.725115 | opening sling-left-4: 0.0021 |
| `gi.general-illumination.emitter.17` | 0.671844 | 0.728604 | opening sling-right-4: 0.0042 |
| `gi.general-illumination.emitter.18` | 0.128 | 0.047 | opening gi-rear-left |
| `gi.general-illumination.emitter.19` | 0.885 | 0.047 | opening gi-rear-right |
| `gi.general-illumination.emitter.20` | 0.35287 | 0.345608 | opening bumper-hole: 0.0023 |
| `lamp.lower-left-bank-special.emitter` | 0.183687 | 0.481465 | opening special-ll: 0.0031 |
| `lamp.rocket-1-4k.emitter` | 0.343884 | 0.514552 | opening r1-4: 0.0031 |
| `lamp.top-left-bank-special.emitter` | 0.209582 | 0.311017 | opening special-tl: 0.0017 |
| `lamp.rocket-2-4k.emitter` | 0.391372 | 0.514626 | opening r2-4: 0.0034 |
| `lamp.middle-rollover-and-stand-up-spot-meteor.emitter.1` | 0.604252 | 0.462759 | opening spot-su: 0.0033 |
| `lamp.middle-rollover-and-stand-up-spot-meteor.emitter.2` | 0.289556 | 0.12747 | opening star-middle: 0.0016 |
| `lamp.rocket-3-4k.emitter` | 0.441401 | 0.514818 | opening r3-4: 0.0032 |
| `lamp.stand-up-target-special.emitter` | 0.603137 | 0.383502 | opening special-su: 0.0033 |
| `lamp.meteor-wow-second-e.emitter` | 0.575049 | 0.219803 | opening wow-e2: 0.0010 |
| `lamp.lower-rollover-and-right-return-lane.emitter.1` | 0.774048 | 0.644473 | opening spot-right: 0.0005 |
| `lamp.lower-rollover-and-right-return-lane.emitter.2` | 0.228812 | 0.160713 | opening star-lower: 0.0018 |
| `lamp.meteor-drop-second-e.emitter` | 0.530428 | 0.191618 | opening drop-e2: 0.0016 |
| `lamp.shoot-again.emitter` | 0.455244 | 0.742488 | opening shoot-again: 0.0013 |
| `lamp.spinner-4.emitter` | 0.760633 | 0.336577 | opening spinner-c: 0.0008 |
| `lamp.stand-up-target-wow.emitter` | 0.603455 | 0.421979 | opening wow-su: 0.0040 |
| `lamp.multiplier-1x.emitter` | 0.625171 | 0.610977 | opening mult-1: 0.0032 |
| `lamp.rocket-1-7k.emitter` | 0.343836 | 0.445247 | opening r1-7: 0.0025 |
| `lamp.rocket-1-3k.emitter` | 0.342929 | 0.53978 | opening r1-3: 0.0012 |
| `lamp.rocket-2-7k.emitter` | 0.392613 | 0.44532 | opening r2-7: 0.0023 |
| `lamp.rocket-2-3k.emitter` | 0.390421 | 0.539804 | opening r2-3: 0.0028 |
| `lamp.rocket-3-7k.emitter` | 0.441496 | 0.445383 | opening r3-7: 0.0017 |
| `lamp.rocket-3-3k.emitter` | 0.441528 | 0.540291 | opening r3-3: 0.0009 |
| `lamp.right-bank-special.emitter` | 0.734795 | 0.485044 | opening special-r: 0.0048 |
| `lamp.meteor-wow-t.emitter` | 0.526992 | 0.235804 | opening wow-t: 0.0012 |
| `lamp.upper-rollover-and-left-return-lane.emitter.1` | 0.13576 | 0.640758 | opening spot-left: 0.0018 |
| `lamp.upper-rollover-and-left-return-lane.emitter.2` | 0.351945 | 0.095595 | opening star-upper: 0.0011 |
| `lamp.meteor-drop-t.emitter` | 0.482843 | 0.20753 | opening drop-t: 0.0019 |
| `lamp.right-outlane-and-left-bumper.emitter.1` | 0.851326 | 0.748021 | opening collect-right: 0.0027 |
| `lamp.right-outlane-and-left-bumper.emitter.2` | 0.099481 | 0.165104 | opening dead-left: 0.0025 |
| `lamp.spinner-3.emitter` | 0.739076 | 0.35781 | opening spinner-d: 0.0024 |
| `lamp.left-outlane-and-right-bumper.emitter.1` | 0.060594 | 0.739737 | opening collect-left: 0.0005 |
| `lamp.left-outlane-and-right-bumper.emitter.2` | 0.681455 | 0.113009 | opening dead-right: 0.0025 |
| `lamp.right-bank-wow.emitter` | 0.758298 | 0.515291 | opening wow-r3: 0.0029 |
| `lamp.multiplier-2x.emitter` | 0.624366 | 0.581121 | opening mult-2: 0.0029 |
| `lamp.rocket-1-6k.emitter` | 0.344154 | 0.467414 | opening r1-6: 0.0048 |
| `lamp.rocket-1-2k.emitter` | 0.343681 | 0.562131 | opening r1-2: 0.0033 |
| `lamp.rocket-2-6k.emitter` | 0.391715 | 0.467496 | opening r2-6: 0.0035 |
| `lamp.rocket-2-2k.emitter` | 0.391442 | 0.562126 | opening r2-2: 0.0020 |
| `lamp.rocket-3-6k.emitter` | 0.442221 | 0.46743 | opening r3-6: 0.0042 |
| `lamp.rocket-3-2k.emitter` | 0.44188 | 0.562071 | opening r3-2: 0.0031 |
| `lamp.meteor-wow-r.emitter` | 0.670803 | 0.187329 | opening wow-r: 0.0009 |
| `lamp.meteor-wow-first-e.emitter` | 0.480283 | 0.25192 | opening wow-e1: 0.0011 |
| `lamp.meteor-drop-r.emitter` | 0.626622 | 0.159251 | opening drop-r: 0.0014 |
| `lamp.meteor-drop-first-e.emitter` | 0.436165 | 0.223836 | opening drop-e1: 0.0014 |
| `lamp.spinner-6.emitter` | 0.802386 | 0.29435 | opening spinner-a: 0.0025 |
| `lamp.spinner-2.emitter` | 0.718509 | 0.378791 | opening spinner-e: 0.0041 |
| `lamp.top-left-bank-wow.emitter` | 0.201736 | 0.342393 | opening wow-tl: 0.0018 |
| `lamp.multiplier-4x.emitter` | 0.627143 | 0.550031 | opening mult-4: 0.0051 |
| `lamp.rocket-1-5k.emitter` | 0.343684 | 0.490721 | opening r1-5: 0.0042 |
| `lamp.rocket-1-1k.emitter` | 0.343591 | 0.585866 | opening r1-1: 0.0034 |
| `lamp.rocket-2-5k.emitter` | 0.391675 | 0.490796 | opening r2-5: 0.0033 |
| `lamp.rocket-2-1k.emitter` | 0.391322 | 0.585841 | opening r2-1: 0.0023 |
| `lamp.rocket-3-5k.emitter` | 0.441587 | 0.490651 | opening r3-5: 0.0044 |
| `lamp.rocket-3-1k.emitter` | 0.441665 | 0.5859 | opening r3-1: 0.0021 |
| `lamp.meteor-wow-o.emitter` | 0.622154 | 0.203872 | opening wow-o: 0.0009 |
| `lamp.meteor-wow-m.emitter` | 0.432818 | 0.268276 | opening wow-m: 0.0020 |
| `lamp.meteor-drop-o.emitter` | 0.577875 | 0.175717 | opening drop-o: 0.0013 |
| `lamp.meteor-drop-m.emitter` | 0.38863 | 0.240057 | opening drop-m: 0.0017 |
| `lamp.spinner-5.emitter` | 0.780962 | 0.315837 | opening spinner-b: 0.0010 |
| `lamp.spinner-1.emitter` | 0.69727 | 0.399678 | opening spinner-f: 0.0026 |
| `lamp.lower-left-bank-wow.emitter` | 0.16173 | 0.511593 | opening wow-ll: 0.0031 |
| `device.left-slingshot.effect` | 0.23 | 0.686 | opening sling-left-kicker |
| `device.thumper-bumper.effect` | 0.35287 | 0.345608 | opening bumper-hole: 0.0023 |
| `device.top-left-bank-reset.effect` | 0.14627 | 0.322469 | middle of the slot tl-end-rear to tl-end-front: 0.0073 |
| `device.meteor-m-knock-down.effect` | 0.325571 | 0.199655 | share 1 of 6 of the slot six-end-left to six-end-right: 0.0028 |
| `device.meteor-first-e-knock-down.effect` | 0.372395 | 0.183106 | share 2 of 6 of the slot six-end-left to six-end-right: 0.0029 |
| `device.lower-left-bank-reset.effect` | 0.116959 | 0.488477 | middle of the slot ll-end-rear to ll-end-front: 0.0065 |
| `device.meteor-t-knock-down.effect` | 0.420828 | 0.166237 | share 3 of 6 of the slot six-end-left to six-end-right: 0.0046 |
| `device.right-bank-reset.effect` | 0.806324 | 0.494422 | middle of the slot rb-end-rear to rb-end-front: 0.0041 |
| `device.right-slingshot.effect` | 0.688 | 0.685 | opening sling-right-kicker |
| `device.meteor-second-e-knock-down.effect` | 0.467966 | 0.150108 | share 4 of 6 of the slot six-end-left to six-end-right: 0.0058 |
| `device.meteor-o-knock-down.effect` | 0.512357 | 0.134032 | share 5 of 6 of the slot six-end-left to six-end-right: 0.0045 |
| `device.meteor-bank-reset.effect` | 0.442992 | 0.158413 | middle of the slot six-end-left to six-end-right: 0.0040 |
| `device.meteor-r-knock-down.effect` | 0.558834 | 0.117339 | share 6 of 6 of the slot six-end-left to six-end-right: 0.0049 |
| `device.outhole-kicker.effect` | 0.561 | 0.934 | opening outhole |
| `device.right-flippers.effect.1` | 0.6329 | 0.815022 | opening flipper-right: 0.0001 |
| `device.right-flippers.effect.2` | 0.632038 | 0.285885 | opening flipper-upper: 0.0015 |
| `device.left-flipper.effect` | 0.270252 | 0.813319 | opening flipper-left: 0.0062 |

## Excluded table objects

- LED<n> lights, the LED/led display-segment flashers, the FlBGL backglass flashers, the L13, L45, L61 and L63 and EMReel reels, and the VR room walls and ramps: backbox, desktop and render helpers, not playfield devices
- The Light<n> glows: each general-illumination bulb is placed at its piece of the `layer1bulbs` mesh, not on its glow
- The `layer1bulbs` piece at the left end of the arch (Light002): the opening there holds no socket on the boards photographed from below
- <target>y walls (sw9y and the like) and the psw<n> primitives: the drop targets' animation helpers; each target is placed on its own sw<n> wall
- The leftslingshot and rightslingshot walls: the rubbers; the leaf switches and the kickers are placed at their openings
- DRAIN and BallRelease kickers: the one-ball virtual stack's entry and its shooter-lane exit, not the physical outhole
- Gate003 and Gate7 and the TriggerLF, TriggerRF and ballatplunger triggers: passive or helper objects with no controller binding

## Retained evidence

- Extraction manifest `external:pinmame-vpx-sources/stern/meteor-1979/archive/extracted-vpxtool.manifest.json`, SHA-256 `9b16fc8e7a8138c42388241618c9799ba4b40ba41b68dff363bc8ed9b443aab8`, 1169 files, 115729773 bytes.
- Photographs `external:pinmame-manuals/by-machine/stern.meteor.1979/pinside/manifest.json`, SHA-256 `0d9689cccaf63039b84e1b85972923bd2fc9f5b7abc6f1bfa226a3140f91d536`.
- Photographs `external:pinmame-manuals/by-machine/stern.meteor.1979/ipdb-1580/manifest.json`, SHA-256 `793a5f0690a39eb8d0b5947cdeaa6d8463a36f3eb64435e3d9208ef19015d884`.
