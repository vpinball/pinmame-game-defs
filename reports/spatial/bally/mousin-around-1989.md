# Mousin' Around! (Bally, 1989) spatial review

Status: the machine record stays `partial` at `machines/partial/bally/mousin-around-1989.json`; `spatial_placement` is open because of the 5 blockers below.

Placements: 14 observed, 158 validated. Every used output has one.

## Boards

`tools/seeds/bally/mousin-around-1989-photo-register.json` holds pixel readings of the bare boards of four owners, made by independent readers from crops that name no part. The outlines of the inserts fit each board to the lights that the retained table draws on them (`Mousin_ Around! (Bally 1989).vpx` by Herweh, SHA-256 `6c914b95a3062036b285f751b606b1468f86d93a12f86943fc29405ed2be4c9d`, bounds `left=0 top=0 right=964 bottom=2162`): board-a (41 controls, leave-one-out error at most 0.0086), board-b (42 controls, leave-one-out error at most 0.0076), board-c (41 controls, leave-one-out error at most 0.0072), board-e (42 controls, leave-one-out error at most 0.0067). `tools/mousin_around_register.py` checks every position on at least two boards with a limit of 0.02; no two boards differ by more than 0.0138. 149 positions are measured this way, and each published coordinate is the measurement, not the table's.

The manual's location drawings, the wired undersides and the script say which device a hole belongs to.

60 of these positions lie outside the controls of a board and are accepted by the extrapolation rule of `docs/SPATIAL.md`:

- `device.ball-diverter.effect`: board-b: 0.0596 beyond its controls, 3 controls held out over 0.191, worst error 0.0037; board-a: 0.0596 beyond its controls, 3 controls held out over 0.191, worst error 0.0047; the two boards agree within 0.0015.
- `device.ball-shooter-lane-feeder.effect`: board-b: 0.1965 beyond its controls, 27 controls held out over 0.4876, worst error 0.0121; board-e: 0.2037 beyond its controls, 27 controls held out over 0.4876, worst error 0.0106; the two boards agree within 0.0138.
- `device.kickback.effect`: board-b: 0.084 beyond its controls, 6 controls held out over 0.1736, worst error 0.0061; board-a: 0.1262 beyond its controls, 15 controls held out over 0.2832, worst error 0.0089; the two boards agree within 0.0007.
- `device.left-flipper-flasher.emitter`: board-b: 0.0323 beyond its controls, 2 controls held out over 0.0659, worst error 0.0031; board-a: 0.0655 beyond its controls, 4 controls held out over 0.1379, worst error 0.007; the two boards agree within 0.0006.
- `device.left-ramp-flashers.emitter.2`: board-b: 0.1097 beyond its controls, 6 controls held out over 0.2442, worst error 0.0084; board-a: 0.1097 beyond its controls, 5 controls held out over 0.2442, worst error 0.0103; the two boards agree within 0.0017.
- `device.left-side-flasher.emitter`: board-b: 0.0048 beyond its controls, 3 controls held out over 0.1049, worst error 0.0068; board-a: 0.0055 beyond its controls, 2 controls held out over 0.0802, worst error 0.0085; the two boards agree within 0.0018.
- `device.outhole-kicker.effect`: board-b: 0.1364 beyond its controls, 17 controls held out over 0.2914, worst error 0.0082; board-a: 0.1382 beyond its controls, 16 controls held out over 0.2914, worst error 0.0082; the two boards agree within 0.0057.
- `device.playfield-g-i-relay.emitter.1`: board-b: 0.0377 beyond its controls, 3 controls held out over 0.1049, worst error 0.0071; board-a: 0.0632 beyond its controls, 4 controls held out over 0.1379, worst error 0.007; the two boards agree within 0.0012.
- `device.playfield-g-i-relay.emitter.10`: board-b: 0.0237 beyond its controls, 2 controls held out over 0.1319, worst error 0.0067; board-a: 0.027 beyond its controls, 2 controls held out over 0.1319, worst error 0.0072; the two boards agree within 0.0033.
- `device.playfield-g-i-relay.emitter.11`: board-b: 0.0224 beyond its controls, 2 controls held out over 0.1319, worst error 0.0067; board-a: 0.0244 beyond its controls, 2 controls held out over 0.1319, worst error 0.0072; the two boards agree within 0.002.
- `device.playfield-g-i-relay.emitter.13`: board-b: 0.0498 beyond its controls, 2 controls held out over 0.1319, worst error 0.0067; board-a: 0.0514 beyond its controls, 2 controls held out over 0.1319, worst error 0.0072; the two boards agree within 0.0016.
- `device.playfield-g-i-relay.emitter.15`: board-b: 0.0538 beyond its controls, 2 controls held out over 0.1319, worst error 0.0067; board-a: 0.0544 beyond its controls, 2 controls held out over 0.1319, worst error 0.0072; the two boards agree within 0.0008.
- `device.playfield-g-i-relay.emitter.16`: board-b: 0.0023 beyond its controls, 3 controls held out over 0.1049, worst error 0.0068; board-a: 0.0038 beyond its controls, 2 controls held out over 0.0802, worst error 0.0085; the two boards agree within 0.0013.
- `device.playfield-g-i-relay.emitter.24`: board-b: 0.0183 beyond its controls, 2 controls held out over 0.1474, worst error 0.0084; board-a: 0.0183 beyond its controls, 2 controls held out over 0.1474, worst error 0.0079; the two boards agree within 0.0012.
- `device.playfield-g-i-relay.emitter.26`: board-b: 0.0852 beyond its controls, 4 controls held out over 0.2392, worst error 0.0088; board-a: 0.0852 beyond its controls, 4 controls held out over 0.2392, worst error 0.0074; the two boards agree within 0.0014.
- `device.playfield-g-i-relay.emitter.27`: board-b: 0.1418 beyond its controls, 9 controls held out over 0.2947, worst error 0.0124; board-a: 0.1418 beyond its controls, 8 controls held out over 0.2911, worst error 0.0129; the two boards agree within 0.0011.
- `device.playfield-g-i-relay.emitter.28`: board-b: 0.0601 beyond its controls, 6 controls held out over 0.2442, worst error 0.0084; board-a: 0.0604 beyond its controls, 5 controls held out over 0.2442, worst error 0.0103; the two boards agree within 0.0007.
- `device.playfield-g-i-relay.emitter.29`: board-b: 0.0473 beyond its controls, 3 controls held out over 0.191, worst error 0.0037; board-a: 0.0473 beyond its controls, 3 controls held out over 0.191, worst error 0.0047; the two boards agree within 0.0016.
- `device.playfield-g-i-relay.emitter.30`: board-b: 0.0791 beyond its controls, 4 controls held out over 0.2392, worst error 0.0088; board-a: 0.0791 beyond its controls, 4 controls held out over 0.2392, worst error 0.0074; the two boards agree within 0.0022.
- `device.playfield-g-i-relay.emitter.31`: board-a: 0.1637 beyond its controls, 12 controls held out over 0.3383, worst error 0.0145; board-c: 0.1637 beyond its controls, 12 controls held out over 0.3383, worst error 0.0115; the two boards agree within 0.0018.
- `device.playfield-g-i-relay.emitter.32`: board-b: 0.2089 beyond its controls, 18 controls held out over 0.4214, worst error 0.0105; board-a: 0.2089 beyond its controls, 18 controls held out over 0.4214, worst error 0.0114; the two boards agree within 0.0018.
- `device.playfield-g-i-relay.emitter.33`: board-b: 0.1954 beyond its controls, 18 controls held out over 0.4214, worst error 0.0105; board-a: 0.1954 beyond its controls, 18 controls held out over 0.4214, worst error 0.0114; the two boards agree within 0.0021.
- `device.playfield-g-i-relay.emitter.37`: board-b: 0.0881 beyond its controls, 6 controls held out over 0.2442, worst error 0.0084; board-a: 0.0881 beyond its controls, 5 controls held out over 0.2442, worst error 0.0103; the two boards agree within 0.0002.
- `device.playfield-g-i-relay.emitter.39`: board-b: 0.0866 beyond its controls, 4 controls held out over 0.2392, worst error 0.0088; board-a: 0.0866 beyond its controls, 4 controls held out over 0.2392, worst error 0.0074; the two boards agree within 0.0014.
- `device.playfield-g-i-relay.emitter.7`: board-b: 0.0752 beyond its controls, 3 controls held out over 0.1557, worst error 0.0068; board-a: 0.0759 beyond its controls, 3 controls held out over 0.1557, worst error 0.0041; the two boards agree within 0.0032.
- `device.playfield-g-i-relay.emitter.8`: board-b: 0.0193 beyond its controls, 2 controls held out over 0.0808, worst error 0.0053; board-a: 0.0193 beyond its controls, 2 controls held out over 0.0808, worst error 0.0027; the two boards agree within 0.0009.
- `device.right-flipper-flasher.emitter`: board-b: 0.0808 beyond its controls, 6 controls held out over 0.1618, worst error 0.0063; board-a: 0.0818 beyond its controls, 8 controls held out over 0.1861, worst error 0.0054; the two boards agree within 0.0041.
- `device.right-flipper-flasher.emitter.2`: board-b: 0.0101 beyond its controls, 3 controls held out over 0.1049, worst error 0.0068; board-a: 0.0118 beyond its controls, 2 controls held out over 0.0802, worst error 0.0085; the two boards agree within 0.0013.
- `device.right-ramp-flasher.emitter`: board-b: 0.0634 beyond its controls, 2 controls held out over 0.1474, worst error 0.0084; board-a: 0.0634 beyond its controls, 2 controls held out over 0.1474, worst error 0.0079; the two boards agree within 0.0019.
- `device.right-ramp-flasher.emitter.2`: board-b: 0.0557 beyond its controls, 2 controls held out over 0.1474, worst error 0.0084; board-a: 0.0557 beyond its controls, 2 controls held out over 0.1474, worst error 0.0079; the two boards agree within 0.0005.
- `device.top-lanes-gate.effect`: board-b: 0.0951 beyond its controls, 4 controls held out over 0.2392, worst error 0.0088; board-a: 0.0951 beyond its controls, 4 controls held out over 0.2392, worst error 0.0074; the two boards agree within 0.0012.
- `device.top-right-flasher.emitter`: board-b: 0.2514 beyond its controls, 28 controls held out over 0.5132, worst error 0.0161; board-c: 0.2514 beyond its controls, 28 controls held out over 0.5132, worst error 0.0099; the two boards agree within 0.0035.
- `device.trap-2-down-left-ball-eater.effect`: board-b: 0.0356 beyond its controls, 4 controls held out over 0.0852, worst error 0.0072; board-a: 0.0356 beyond its controls, 3 controls held out over 0.0852, worst error 0.0085; the two boards agree within 0.001.
- `device.trap-2-up-left-ball-eater.effect`: board-b: 0.0356 beyond its controls, 4 controls held out over 0.0852, worst error 0.0072; board-a: 0.0356 beyond its controls, 3 controls held out over 0.0852, worst error 0.0085; the two boards agree within 0.001.
- `lamp.matrix-1.emitter`: board-b: 0.0678 beyond its controls, 7 controls held out over 0.1567, worst error 0.007; board-a: 0.0678 beyond its controls, 6 controls held out over 0.1567, worst error 0.0082; the two boards agree within 0.0014.
- `lamp.matrix-22.emitter`: board-b: 0.0311 beyond its controls, 3 controls held out over 0.0651, worst error 0.0072; board-a: 0.0311 beyond its controls, 2 controls held out over 0.0651, worst error 0.0085; the two boards agree within 0.0014.
- `lamp.matrix-23.emitter`: board-b: 0.0078 beyond its controls, 2 controls held out over 0.191, worst error 0.0037; board-a: 0.0078 beyond its controls, 2 controls held out over 0.191, worst error 0.0047; the two boards agree within 0.0013.
- `lamp.matrix-24.emitter`: board-b: 0.0456 beyond its controls, 2 controls held out over 0.1517, worst error 0.0087; board-a: 0.0456 beyond its controls, 2 controls held out over 0.1517, worst error 0.0078; the two boards agree within 0.0026.
- `lamp.matrix-36.emitter`: board-b: 0.0082 beyond its controls, 2 controls held out over 0.1049, worst error 0.0028; board-a: 0.0884 beyond its controls, 12 controls held out over 0.2009, worst error 0.0105; the two boards agree within 0.0016.
- `lamp.matrix-37.emitter`: board-b: 0.0414 beyond its controls, 4 controls held out over 0.1379, worst error 0.0063; board-c: 0.0439 beyond its controls, 3 controls held out over 0.1379, worst error 0.0028; the two boards agree within 0.0026.
- `lamp.matrix-40.emitter`: board-b: 0.0752 beyond its controls, 3 controls held out over 0.1666, worst error 0.0051; board-a: 0.0779 beyond its controls, 3 controls held out over 0.1666, worst error 0.0063; the two boards agree within 0.0027.
- `lamp.matrix-47.emitter`: board-b: 0.1391 beyond its controls, 14 controls held out over 0.3383, worst error 0.0119; board-a: 0.1391 beyond its controls, 14 controls held out over 0.3383, worst error 0.0108; the two boards agree within 0.0009.
- `lamp.matrix-48.emitter`: board-b: 0.0176 beyond its controls, 2 controls held out over 0.1474, worst error 0.0084; board-a: 0.0176 beyond its controls, 2 controls held out over 0.1474, worst error 0.0079; the two boards agree within 0.0008.
- `lamp.matrix-6.emitter`: board-b: 0.0 beyond its controls, 2 controls held out over 0.0567, worst error 0.0069; board-c: 0.0 beyond its controls, 2 controls held out over 0.0567, worst error 0.0022; the two boards agree within 0.0013.
- `lamp.matrix-7.emitter`: board-b: 0.0219 beyond its controls, 2 controls held out over 0.0464, worst error 0.0046; board-a: 0.0526 beyond its controls, 4 controls held out over 0.1129, worst error 0.0056; the two boards agree within 0.0021.
- `switch.matrix-11.sensor`: board-b: 0.1965 beyond its controls, 27 controls held out over 0.4876, worst error 0.0121; board-e: 0.2037 beyond its controls, 27 controls held out over 0.4876, worst error 0.0106; the two boards agree within 0.0138.
- `switch.matrix-12.sensor`: board-b: 0.1637 beyond its controls, 24 controls held out over 0.3523, worst error 0.0077; board-e: 0.1702 beyond its controls, 24 controls held out over 0.3523, worst error 0.0084; the two boards agree within 0.0071.
- `switch.matrix-13.sensor`: board-b: 0.1637 beyond its controls, 24 controls held out over 0.3523, worst error 0.0077; board-e: 0.1702 beyond its controls, 24 controls held out over 0.3523, worst error 0.0084; the two boards agree within 0.0071.
- `switch.matrix-14.sensor`: board-b: 0.2307 beyond its controls, 27 controls held out over 0.4876, worst error 0.0121; board-e: 0.2348 beyond its controls, 26 controls held out over 0.4876, worst error 0.01; the two boards agree within 0.0107.
- `switch.matrix-15.sensor`: board-b: 0.1145 beyond its controls, 4 controls held out over 0.2392, worst error 0.0088; board-a: 0.1145 beyond its controls, 4 controls held out over 0.2392, worst error 0.0074; the two boards agree within 0.0008.
- `switch.matrix-16.sensor`: board-b: 0.104 beyond its controls, 6 controls held out over 0.2442, worst error 0.0084; board-e: 0.1179 beyond its controls, 5 controls held out over 0.2442, worst error 0.0072; the two boards agree within 0.0037.
- `switch.matrix-34.sensor`: board-b: 0.0356 beyond its controls, 4 controls held out over 0.0852, worst error 0.0072; board-a: 0.0356 beyond its controls, 3 controls held out over 0.0852, worst error 0.0085; the two boards agree within 0.001.
- `switch.matrix-36.sensor`: board-b: 0.0291 beyond its controls, 2 controls held out over 0.1474, worst error 0.0084; board-a: 0.0291 beyond its controls, 2 controls held out over 0.1474, worst error 0.0079; the two boards agree within 0.0012.
- `switch.matrix-38.sensor`: board-b: 0 beyond its controls, largest leave-one-out error 0.0076; board-a: 0.0085 beyond its controls, 2 controls held out over 0.0802, worst error 0.0087; the two boards agree within 0.0004.
- `switch.matrix-39.sensor`: board-b: 0.0253 beyond its controls, 2 controls held out over 0.0808, worst error 0.0053; board-a: 0.026 beyond its controls, 2 controls held out over 0.0808, worst error 0.0027; the two boards agree within 0.0029.
- `switch.matrix-40.sensor`: board-b: 0.056 beyond its controls, 3 controls held out over 0.1557, worst error 0.0068; board-a: 0.0578 beyond its controls, 3 controls held out over 0.1557, worst error 0.0041; the two boards agree within 0.0042.
- `switch.matrix-42.sensor`: board-b: 0.0356 beyond its controls, 4 controls held out over 0.0852, worst error 0.0072; board-a: 0.0356 beyond its controls, 3 controls held out over 0.0852, worst error 0.0085; the two boards agree within 0.001.
- `switch.matrix-49.sensor`: board-b: 0.0596 beyond its controls, 3 controls held out over 0.191, worst error 0.0037; board-a: 0.0596 beyond its controls, 3 controls held out over 0.191, worst error 0.0047; the two boards agree within 0.0015.
- `switch.matrix-51.sensor`: board-b: 0.0553 beyond its controls, 5 controls held out over 0.1115, worst error 0.0069; board-a: 0.0984 beyond its controls, 11 controls held out over 0.2058, worst error 0.0058; the two boards agree within 0.0012.
- `switch.matrix-9.sensor`: board-b: 0.1364 beyond its controls, 17 controls held out over 0.2914, worst error 0.0082; board-a: 0.1382 beyond its controls, 16 controls held out over 0.2914, worst error 0.0082; the two boards agree within 0.0057.

Points of the board measured by the same rule, for the back panel and the cameras:

- `landmark.h10` (0.737, 0.093): board-c: 0.1412 beyond its controls, 10 controls held out over 0.2958, worst error 0.0104; board-e: 0.144 beyond its controls, 9 controls held out over 0.2958, worst error 0.0089; the two boards agree within 0.0031.
- `landmark.h23` (0.797, 0.197): board-b: 0.093 beyond its controls, 4 controls held out over 0.2392, worst error 0.0088; board-a: 0.093 beyond its controls, 4 controls held out over 0.2392, worst error 0.0074; the two boards agree within 0.0011.
- `landmark.rear-edge-left` (0.258, 0.041): board-b: 0.105 beyond its controls, 6 controls held out over 0.2442, worst error 0.0084; board-c: 0.105 beyond its controls, 6 controls held out over 0.2442, worst error 0.0052; the two boards agree within 0.0172.
- `landmark.rear-edge-right` (0.731, 0.038): board-b: 0.1816 beyond its controls, 17 controls held out over 0.3731, worst error 0.0093; board-a: 0.1816 beyond its controls, 17 controls held out over 0.3731, worst error 0.0147; the two boards agree within 0.0022.

## One drawing alone

The switch location drawing (manual PDF page 83) is fitted by 35 measured parts, the largest residual 0.0061. These parts are validated on that drawing alone: it draws the part itself inside its controls, no photograph found measures it, and the table's object agrees.

| Placement | x | y | Table object | Offset |
| --- | ---: | ---: | --- | ---: |
| `device.center-flashers.emitter` | 0.453 | 0.393 | Primitive.pBulb12 | 0.0028 |
| `switch.matrix-37.sensor` | 0.05 | 0.54 | Trigger.sw37 | 0.0062 |
| `switch.matrix-44.sensor` | 0.722 | 0.192 | Trigger.sw44 | 0.0099 |
| `switch.matrix-47.sensor` | 0.162 | 0.278 | Trigger.sw47 | 0.0053 |

Read on the same drawing and compared only:

- `device.kickback.effect`: drawn at (0.043, 0.818), 0.0044 from device.kickback.effect, outside the controls.
- `device.playfield-g-i-relay.emitter.18`: drawn at (0.41, 0.408), 0.0193 from Primitive.pBulb31.
- `device.playfield-g-i-relay.emitter.19`: drawn at (0.496, 0.408), 0.021 from Primitive.pBulb32.
- `switch.matrix-35.sensor`: drawn at (0.453, 0.439), 0.0053 from Trigger.sw35.

## Back panel

Two photographs of one machine, panel-1 (39 controls, rms 3.2 px, largest 10.3 px), panel-2 (40 controls, rms 1.7 px, largest 4.4 px), place the letters and the dome along the panel. The Back Panel Assembly drawing (manual PDF page 91), an elevation from behind, is fitted to them, each part being left out of the fit that checks it. y is the rear edge of the board, 0.04.

| Placement | Photographs x | Drawing x | Apart | y found by the cameras |
| --- | ---: | ---: | ---: | ---: |
| `device.back-panel-flasher.emitter` | 0.885 | 0.891 | 0.006 | 0.067 |
| `lamp.matrix-49.emitter` | 0.732 | 0.731 | 0.0014 | 0.059 |
| `lamp.matrix-50.emitter` | 0.686 | 0.685 | 0.0015 | 0.056 |
| `lamp.matrix-51.emitter` | 0.636 | 0.633 | 0.0025 | 0.058 |
| `lamp.matrix-52.emitter` | 0.589 | 0.588 | 0.0013 | 0.055 |
| `lamp.matrix-53.emitter` | 0.539 | 0.539 | 0.0004 | 0.057 |
| `lamp.matrix-54.emitter` | 0.489 | 0.492 | 0.0033 | 0.059 |
| `lamp.matrix-55.emitter` | 0.442 | 0.443 | 0.0008 | 0.057 |

On the drawing alone, and so observed: `device.mouse-hole-exit-drop-kick.effect` at x 0.846, `lamp.matrix-56.emitter` at x 0.396, `lamp.matrix-8.emitter` at x 0.289, `switch.matrix-32.sensor` at x 0.224, `switch.matrix-59.sensor` at x 0.676, `switch.matrix-60.sensor` at x 0.622, `switch.matrix-61.sensor` at x 0.572.

With other lenses and reads the letters and the dome move along the panel by at most 0.011 and 0.019 (`tools/photo_camera_stability.py`).

## Projections

- middle of the insert or opening above the bulb: lamps 1-7 and 9-48, solenoid 32
- one placement for two bulbs: lamps 41, 44 and 48, solenoid 32
- middle of the ball eater's window: its coils and switches sit on the mechanism below it: solenoids 3, 4, 5 and 8, switches 33, 34, 41 and 42
- middle of the target bank's window: its motor and limit switches sit below it: solenoid 11, switches 43 and 50
- middle of the trough opening: two switches on one plate below it: switches 12 and 13
- the opening at which the coil below the board moves the ball: solenoids 1 and 2
- the slot or hole through which the part works: solenoids 14, 18, 20 and 22, switch 49
- rear edge of the kickback's recess, where the plunger enters the outlane: solenoid 13
- middle of the jet: coil, skirt switch and cap lamp: solenoids 17, 19 and 21, switches 52-54, general illumination 34-36
- the rear edge of the board, for parts on or behind the back panel: lamps 8 and 49-56, solenoids 16 and 28, switches 32 and 59-61

## Counts

- Located input addresses: 48
- Located output bindings: 82
- Inputs with a controlled `cabinet_or_service` record: 15
- Inputs with a controlled `dip_switch` record: 1
- Inputs with a controlled `internal_nonvisual` record: 1
- Inputs with a controlled `unused` record: 12
- Outputs with a controlled `cabinet_or_service` record: 9
- Outputs with a controlled `internal_nonvisual` record: 1
- Outputs with a controlled `unused` record: 2
- Outputs with a controlled `virtual` record: 20

## Blockers

- Lamps 8 and 56 (Jackpot, Build Jackpot): the Back Panel Assembly drawing alone shows their sockets, left of the letters that fit it, and the inserts in front of them are much wider than a bulb. A photograph of a back panel from behind, with points of its own to fit it, would settle them.
- Switches 32, 59, 60 and 61 and solenoid 16 (mouse hole): they hang behind the back panel, where the same drawing alone shows them. Such a photograph from behind would settle them too.
- Switches 35 and 46 (Center Ramp, Right Ramp Exit) keep the table's coordinates: the location drawing does not name the part drawn at 35 with certainty and draws none for 46. A plan view of a machine with its ramps, in which both switches show, would settle them.
- General illumination 18 and 19: the target bank's motor hides these sockets on both undersides, and the drawn circles lie 0.019 and 0.021 from the table's bulbs. An underside with the motor removed would settle them.
- The second placements of solenoids 26, 30 and 31: the flasher holes are measured, but their circuits rest on a count of holes and on the table. A sharper picture of the undersides, in which the stripes of the dark wires can be read (Blk-Red, Blk-Blu, Blk-Vio), would settle them and the number of bulbs of 30 and 31.

## Open placements

`device.left-flipper-flasher.emitter.2`, `device.left-ramp-flashers.emitter.2`, `device.mouse-hole-exit-drop-kick.effect`, `device.playfield-g-i-relay.emitter.18`, `device.playfield-g-i-relay.emitter.19`, `device.right-ramp-flasher.emitter.2`, `lamp.matrix-56.emitter`, `lamp.matrix-8.emitter`, `switch.matrix-32.sensor`, `switch.matrix-35.sensor`, `switch.matrix-46.sensor`, `switch.matrix-59.sensor`, `switch.matrix-60.sensor`, `switch.matrix-61.sensor`.

## Promotion decision

Not promotable: the placements above are observed. Every other dimension is complete, so `coverage.missing` is `["spatial_placement"]`.
