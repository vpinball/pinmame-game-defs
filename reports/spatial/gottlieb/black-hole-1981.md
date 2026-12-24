# Black Hole (Gottlieb, 1981) spatial evidence

Coverage: **author-ready**. Every used playfield device is placed, and every placement was compared with a second picture, a callout of the location drawings or both.

Player view: x runs from 0 at the left to 1 at the right, y from 0 at the rear to 1 at the apron.

147 placements on 99 devices, all validated. The two location drawings agree with 89 of the 89 placements they are compared with. The source hashes, the fits and the unplaced devices are in the companion JSON.

## Where the positions sit

- **Upper switches and lamps:** Inserts, rollovers, targets, bumpers and the capture hole keep the centres of the retained table, which the photographs of stripped and bare boards confirm. A target or rollover contact is placed at the part the ball touches.
- **Drop targets:** The targets of the two lower banks are spaced evenly along the slot of their bank, which the scan of the board shows. The upper ones keep the table's centres, compared with the same shares of the slot.
- **Coils:** A bank reset is placed at the middle of the bank's slot, a hole or tube kicker at its hole or tube opening, the outhole kicker at the outhole cut-out, a ball gate at its opening, wire or pivot. They mark where the mechanism acts, not a coil centre.
- **Lower playfield:** The lower board is a plane of its own. The scan inside the table gives the places on it, and four photographs through the window give its position under the upper board: it slopes 8.9 degrees, nearer the glass at its front end. A placement is the point seen square to the upper playfield.
- **Illumination:** The table's illumination lights are not used. The bulbs are placed at the lamp holes of the boards, at the sockets around the window and at the pop bumper centres.
- **Playboard tilt:** Placed at the fixed end of its blade under the board, read in one photograph of a wired underside and compared with another machine's.
- **Displays:** The table's digit walls, compared with the display windows of the location drawing. The two one-digit entries of a pair share its centre.

## Not used as socket evidence

- Lights gi1-gi21, Flashers lgi1-lgi4 and Flasher20-Flasher27: the table's illumination, which it switches from lamps 16 and 17.
- Lights BLight1b-BLight4b, b5light, b6light and the PBumpCap primitives: pop bumper cap lights the table drives from lamps 2 and 17.
- Lights L39a, L39b and the TubeGlow primitive: gate and tube indicators the table drives from its own lamp numbers 123, 138 and 139.
- Flashers H19a-c, h20a-c, h4-h6, h44, H45-H47 and CaptiveLightHalo: halo sprites over the inserts.
- Light LCaptiveLight: a coloured glow the table adds at the capture hole from lamp 37.
- Wall Sling2: the right upper kicking rubber, whose handler also pulses 34 although the drawing prints no SW34 there.
- Every lower playfield object: the table draws the lower board flat and to another scale, up to 0.09 from the places measured here.

## Pictures

A homography through the named points fits each picture. A point is always judged by a fit that leaves it out. Distances are normalized; the build stops when a control or a compared placement lies more than 0.02 away in a picture from above, 0.03 in one from below or 0.02 from a display window of the drawing, or when a measured or compared point lies outside the area its controls enclose. The board's front edge and the paint lines give one coordinate each; they bound that area only between the controls that give both.

| Picture | Controls | Largest distance | Control |
| --- | ---: | ---: | --- |
| top rear | 55 | 0.0118 | art rear right |
| top middle | 49 | 0.0176 | bumper 4 |
| top front | 34 | 0.0060 | insert L3 |
| top whole | 49 | 0.0138 | right paint line 5 |
| under whole | 25 | 0.0181 | insert L38 |
| under front | 14 | 0.0233 | return arrow |
| under rear | 14 | 0.0235 | hole 8 |
| bare rear | 40 | 0.0072 | art rear left |
| bare right | 34 | 0.0040 | left bank slot |
| lower bare | 64 | 0.0069 | lower hole 7 |
| lower parts | 58 | 0.0127 | lower bumper rear |
| under wired | 38 | 0.0276 | front round hole |
| lower bare 2 | 50 | 0.0086 | right cream top rounded corner |

Both boards projected through the camera of each photograph taken through the window. The build stops at 12 pixels for one point or 6 on average.

| Photograph | Board | Points | Mean, pixels | Largest, pixels |
| --- | --- | ---: | ---: | ---: |
| through window a | upper | 21 | 2.4 | 10.0 |
| through window a | lower | 6 | 2.1 | 3.2 |
| through window b | upper | 20 | 2.3 | 5.7 |
| through window b | lower | 5 | 2.0 | 3.7 |
| through window c | upper | 11 | 1.1 | 3.3 |
| through window c | lower | 6 | 4.1 | 6.8 |
| through window d | upper | 28 | 3.0 | 6.2 |
| through window d | lower | 7 | 3.8 | 9.4 |

## Placements

`From` is where the position was read. Each comparison gives its distance from that position; the callout distance is the larger one of the two fits of its page.

| Placement | x | y | From | Pictures | Callout |
| --- | ---: | ---: | --- | --- | --- |
| `switch.top-1-rollover.sensor` | 0.5100 | 0.1275 | table object Tri_TopLeft | top rear 0.0076, bare rear 0.0059, bare right 0.0065 | SW00 0.0061 |
| `switch.top-2-rollover.sensor` | 0.5760 | 0.1275 | table object Tri_TopMid | top rear 0.0034, bare rear 0.0028, bare right 0.0015 | SW10 0.0050 |
| `switch.top-3-rollover.sensor` | 0.6500 | 0.1285 | table object Tri_TopRight | top rear 0.0099, bare rear 0.0087, bare right 0.0075 | SW20 0.0105 |
| `switch.1-spot-target.sensor` | 0.7308 | 0.5252 | table object Tsw01 | top middle 0.0063 | SW01 0.0213 |
| `switch.2-spot-target.sensor` | 0.7428 | 0.5497 | table object Tsw11 | top middle 0.0117 | SW11 0.0212 |
| `switch.3-spot-target.sensor` | 0.7557 | 0.5730 | table object Tsw21 | top middle 0.0080 | SW21 0.0225 |
| `switch.4-spot-target.sensor` | 0.7687 | 0.5974 | table object Tsw31 | top middle 0.0075 | SW31 0.0216 |
| `switch.right-1-drop-target-h.sensor` | 0.7539 | 0.2757 | table object TargetH | top rear 0.0032 | SW02 0.0053 |
| `switch.right-2-drop-target-o.sensor` | 0.7644 | 0.2990 | table object TargetO | top rear 0.0027 | SW12 0.0038 |
| `switch.right-3-drop-target-l.sensor` | 0.7774 | 0.3222 | table object TargetL2 | top rear 0.0051 | SW22 0.0039 |
| `switch.right-4-drop-target-e.sensor` | 0.7889 | 0.3455 | table object TargetE | top rear 0.0095 | SW32 0.0038 |
| `switch.left-1-drop-target-b.sensor` | 0.3075 | 0.2682 | table object TargetB | top rear 0.0054 | SW03 0.0032 |
| `switch.left-2-drop-target-l.sensor` | 0.3300 | 0.2469 | table object TargetL | top rear 0.0058 | SW13 0.0044 |
| `switch.left-3-drop-target-a.sensor` | 0.3540 | 0.2239 | table object TargetA | top rear 0.0053 | SW23 0.0058 |
| `switch.left-4-drop-target-c.sensor` | 0.3780 | 0.2026 | table object TargetC | top rear 0.0046 | SW04 0.0068 |
| `switch.left-5-drop-target-k.sensor` | 0.4015 | 0.1821 | table object TargetK | top rear 0.0056 | SW14 0.0065 |
| `switch.ball-kicker-hole-switch-upper-capture-hole.sensor` | 0.0578 | 0.4162 | table object sw05 | top middle 0.0044 | SW05 0.0065 |
| `switch.pop-bumpers-4.sensor.1` | 0.5295 | 0.3217 | table object Bumper1 | top rear 0.0063, bare rear 0.0042, bare right 0.0026 | SW06 0.0050 |
| `switch.pop-bumpers-4.sensor.2` | 0.5675 | 0.2190 | table object Bumper2 | top rear 0.0076, bare rear 0.0031, bare right 0.0033 | SW06 0.0036 |
| `switch.pop-bumpers-4.sensor.3` | 0.7555 | 0.1641 | table object Bumper3 | top rear 0.0060, bare rear 0.0040, bare right 0.0037 | SW06 0.0032 |
| `switch.pop-bumpers-4.sensor.4` | 0.0965 | 0.6685 | table object Bumper4 | top middle 0.0176 | SW06 0.0109 |
| `switch.outhole.sensor` | 0.5556 | 0.9345 | top front | top whole 0.0010, under front 0.0053 |  |
| `switch.left-spinning-target.sensor` | 0.0786 | 0.2919 | table object Spinner1 |  | SW16 0.0122 |
| `switch.top-lane-rollunder-switch.sensor` | 0.3851 | 0.1205 | upper board | top rear 0.0038, bare rear 0.0017 |  |
| `switch.3rd-position-ball-return-trough.sensor` | 0.7473 | 0.9178 | top front | top whole 0.0016 |  |
| `switch.tilt-switch-playboard.sensor` | 0.1665 | 0.8526 | under wired | under whole 0.0146 |  |
| `switch.right-side-rollover.sensor` | 0.8696 | 0.3152 | table object Tri_MidRightLane | top rear 0.0011 | SW30 0.0056 |
| `switch.black-hole-rollover.sensor` | 0.2016 | 0.1340 | table object Tri_BlackHole | top rear 0.0046, bare rear 0.0043 | SW33 0.0062 |
| `switch.10-point-switches-5.sensor.1` | 0.3379 | 0.2084 | upper board |  | SW34 0.0138 |
| `switch.10-point-switches-5.sensor.2` | 0.8031 | 0.3082 | upper board |  | SW34 0.0074 |
| `switch.10-point-switches-5.sensor.3` | 0.1213 | 0.4346 | upper board | top middle 0.0064 | SW34 0.0223 |
| `switch.10-point-switches-5.sensor.4` | 0.2559 | 0.7283 | upper board | top middle 0.0025, top front 0.0020, top whole 0.0029 | SW34 0.0415 |
| `switch.10-point-switches-5.sensor.5` | 0.7249 | 0.6768 | upper board | top middle 0.0011, top front 0.0020, top whole 0.0013 | SW34 0.0512 |
| `switch.right-return-rollover.sensor` | 0.7779 | 0.6845 | table object Tri_LeftInlane | top middle 0.0050, top front 0.0046, top whole 0.0050 | SW35 0.0084 |
| `switch.lower-left-4-drop-target.sensor` | 0.2824 | 0.6132 | lower board | lower bare 0.0007, lower parts 0.0028, lower bare 2 0.0019 | SW70 0.0043 |
| `switch.lower-left-3-drop-target.sensor` | 0.2911 | 0.6358 | lower board | lower bare 0.0016, lower parts 0.0026, lower bare 2 0.0016 | SW60 0.0045 |
| `switch.lower-left-2-drop-target.sensor` | 0.2998 | 0.6583 | lower board | lower bare 0.0029, lower parts 0.0024, lower bare 2 0.0013 | SW50 0.0052 |
| `switch.lower-left-1-drop-target.sensor` | 0.3086 | 0.6809 | lower board | lower bare 0.0044, lower parts 0.0023, lower bare 2 0.0012 | SW40 0.0046 |
| `switch.lower-right-3-drop-target.sensor` | 0.5477 | 0.6327 | lower board | lower bare 0.0012, lower parts 0.0028, lower bare 2 0.0031 | SW61 0.0058 |
| `switch.lower-right-2-drop-target.sensor` | 0.5851 | 0.6208 | lower board | lower bare 0.0033, lower parts 0.0005, lower bare 2 0.0020 | SW51 0.0034 |
| `switch.lower-right-1-drop-target.sensor` | 0.6225 | 0.6088 | lower board | lower bare 0.0065, lower parts 0.0036, lower bare 2 0.0037 | SW41 0.0035 |
| `switch.lower-hole-kicker-switch-lower-capture-hole.sensor` | 0.2598 | 0.7222 | lower board | lower parts 0.0006 | SW42 0.0118 |
| `switch.ball-tube-kicker-switch.sensor` | 0.8618 | 0.1924 | lower board | lower bare 0.0013 | SW43 0.0311 |
| `switch.rollunder-gate.sensor` | 0.6558 | 0.7204 | lower board | lower bare 0.0006, lower parts 0.0016, lower bare 2 0.0016 | SW52 0.0178 |
| `switch.track-switch.sensor` | 0.7347 | 0.2193 | lower board | lower bare 0.0014, lower parts 0.0002 | SW53 0.0161 |
| `switch.lower-return-rollover.sensor` | 0.1508 | 0.4813 | lower board | lower bare 0.0010, lower parts 0.0024, lower bare 2 0.0014 | SW62 0.0130 |
| `switch.lower-level-pop-bumpers-2.sensor.1` | 0.4559 | 0.7220 | lower bare | lower bare 2 0.0013, lower parts 0.0040 | SW71 0.0052 |
| `switch.lower-level-pop-bumpers-2.sensor.2` | 0.7239 | 0.5345 | lower bare | lower bare 2 0.0010, lower parts 0.0127 | SW71 0.0029 |
| `switch.10-point-switches-and-kicking-target.sensor.1` | 0.2555 | 0.4805 | lower board | lower bare 0.0036, lower parts 0.0022, lower bare 2 0.0011 | SW72 0.0168 |
| `switch.10-point-switches-and-kicking-target.sensor.2` | 0.6339 | 0.4412 | lower board | lower bare 0.0060, lower parts 0.0005, lower bare 2 0.0018 | SW72 0.0163 |
| `switch.10-point-switches-and-kicking-target.sensor.3` | 0.5810 | 0.6813 | lower board | lower bare 0.0009, lower parts 0.0019, lower bare 2 0.0006 | SW72 0.0118 |
| `coil.upper-hole-bank-reset.effect` | 0.7724 | 0.3112 | upper board | top rear 0.0019, bare rear 0.0018, bare right 0.0028 |  |
| `coil.upper-black-bank-reset.effect` | 0.3526 | 0.2242 | upper board | top rear 0.0031, bare rear 0.0040, bare right 0.0040 |  |
| `coil.lower-yellow-bank-reset.effect` | 0.2955 | 0.6471 | lower board | lower bare 0.0022, lower parts 0.0025, lower bare 2 0.0014 |  |
| `coil.lower-white-bank-reset.effect` | 0.5851 | 0.6208 | lower board | lower bare 0.0033, lower parts 0.0005, lower bare 2 0.0020 |  |
| `coil.outhole-kicker.effect` | 0.5556 | 0.9345 | top front | top whole 0.0010, under front 0.0053 |  |
| `coil.lower-ball-gate.effect` | 0.7523 | 0.3083 | lower board | lower bare 0.0014, lower parts 0.0048 |  |
| `coil.lower-hole-kicker.effect` | 0.2598 | 0.7222 | lower board | lower parts 0.0006 |  |
| `coil.upper-hole-kicker.effect` | 0.0578 | 0.4162 | table object sw05 | top middle 0.0044 |  |
| `coil.ball-lift-kicker.effect` | 0.8618 | 0.1924 | lower board | lower bare 0.0013 |  |
| `coil.trough-ball-gate.effect` | 0.8566 | 0.8830 | top front | top whole 0.0127 |  |
| `coil.reentry-wireform-gate.effect` | 0.8326 | 0.7180 | upper board | top middle 0.0024, top whole 0.0009 |  |
| `gi.gate-arrows.return` | 0.8467 | 0.6832 | top front | top middle 0.0052, top whole 0.0035 |  |
| `gi.gate-arrows.outlane` | 0.8699 | 0.7398 | top front | top middle 0.0066, top whole 0.0028 |  |
| `lamp.shoot-again.emitter` | 0.4607 | 0.8616 | table object L3 | top front 0.0060, top whole 0.0041, under whole 0.0063, under front 0.0058 | L3 0.0062 |
| `lamp.3-pos-bank-special-lower-playfield.emitter` | 0.5134 | 0.5534 | lower board | lower bare 0.0030, lower parts 0.0014, lower bare 2 0.0010 | L4 0.0030 |
| `lamp.1x-scoring-l-lower-playfield.emitter` | 0.4094 | 0.4266 | lower board | lower bare 0.0015, lower parts 0.0023, lower bare 2 0.0027 | L5 0.0038 |
| `lamp.1x-scoring-r-lower-playfield.emitter` | 0.4920 | 0.4266 | lower board | lower bare 0.0015, lower parts 0.0008, lower bare 2 0.0025 | L6 0.0035 |
| `lamp.left-spinning-target.emitter` | 0.1295 | 0.3448 | table object L7 | top rear 0.0011, bare rear 0.0017 | L7 0.0042 |
| `lamp.hole-lights-arrows-lower-playfield.emitter.1` | 0.2081 | 0.5847 | lower bare | lower bare 2 0.0021 | L19 0.0026 |
| `lamp.hole-lights-arrows-lower-playfield.emitter.2` | 0.2615 | 0.5471 | lower bare | lower bare 2 0.0072 | L19 0.0065 |
| `lamp.hole-lights-arrows-lower-playfield.emitter.3` | 0.3075 | 0.5122 | lower bare | lower bare 2 0.0044 | L19 0.0066 |
| `lamp.loop-lights-arrows-lower-playfield.emitter.1` | 0.6631 | 0.5804 | lower bare | lower bare 2 0.0033 | L20 0.0052 |
| `lamp.loop-lights-arrows-lower-playfield.emitter.2` | 0.6200 | 0.5452 | lower bare | lower bare 2 0.0029 | L20 0.0052 |
| `lamp.loop-lights-arrows-lower-playfield.emitter.3` | 0.5708 | 0.5043 | lower bare | lower bare 2 0.0016 | L20 0.0023 |
| `lamp.b-drop-target-light.emitter` | 0.3490 | 0.3733 | table object L21 | top rear 0.0013, top middle 0.0019 | L21 0.0034 |
| `lamp.l-drop-target-light.emitter` | 0.3771 | 0.3519 | table object L22 | top rear 0.0033 | L22 0.0028 |
| `lamp.a-drop-target-light.emitter` | 0.4026 | 0.3299 | table object L23 | top rear 0.0024 | L23 0.0042 |
| `lamp.c-drop-target-light.emitter` | 0.4283 | 0.3071 | table object L24 | top rear 0.0020 | L24 0.0031 |
| `lamp.k-drop-target-light.emitter` | 0.4556 | 0.2840 | table object L25 | top rear 0.0030 | L25 0.0055 |
| `lamp.h-drop-target-light.emitter` | 0.6128 | 0.3427 | table object L26 | top rear 0.0022 | L26 0.0050 |
| `lamp.o-drop-target-light.emitter` | 0.6261 | 0.3666 | table object L27 | top rear 0.0027 | L27 0.0060 |
| `lamp.l-drop-target-light-hole-bank.emitter` | 0.6392 | 0.3901 | table object L28 | top rear 0.0025, top middle 0.0026 | L28 0.0047 |
| `lamp.e-drop-target-light.emitter` | 0.6530 | 0.4138 | table object L29 | top rear 0.0026, top middle 0.0038, under whole 0.0161, under wired 0.0119 | L29 0.0050 |
| `lamp.2x-multiplier.emitter` | 0.3800 | 0.4135 | table object L30 | top rear 0.0032, top middle 0.0045, under whole 0.0045, under wired 0.0064 | L30 0.0059 |
| `lamp.3x-multiplier.emitter` | 0.4318 | 0.4138 | table object L31 | top rear 0.0030, top middle 0.0022, under whole 0.0037, bare rear 0.0017, bare right 0.0013, under wired 0.0115 | L31 0.0051 |
| `lamp.4x-multiplier.emitter` | 0.4840 | 0.4140 | table object L32 | top rear 0.0033, top middle 0.0025, under whole 0.0060, bare right 0.0019, under wired 0.0050 | L32 0.0056 |
| `lamp.5x-multiplier.emitter` | 0.5360 | 0.4125 | table object L33 | top rear 0.0025, top middle 0.0015, under whole 0.0059, bare right 0.0007, under wired 0.0077 | L33 0.0046 |
| `lamp.top-lane-1-10-000.emitter` | 0.2430 | 0.1985 | table object L34 | top rear 0.0019, bare rear 0.0015 | L34 0.0040 |
| `lamp.top-lane-2-extra-ball.emitter` | 0.2605 | 0.1740 | table object L35 | top rear 0.0013, under rear 0.0046, bare rear 0.0015, bare right 0.0007 | L35 0.0031 |
| `lamp.top-lane-3-special.emitter` | 0.2830 | 0.1500 | table object L36 | top rear 0.0017, under rear 0.0043, bare rear 0.0012, bare right 0.0011 | L36 0.0024 |
| `lamp.top-hole-1-captive.emitter` | 0.1480 | 0.5130 | table object L37 | top middle 0.0057 | L37 0.0052 |
| `lamp.top-hole-2-extra-ball.emitter` | 0.1770 | 0.5420 | table object L38 | top middle 0.0061, under whole 0.0181, under wired 0.0074 | L38 0.0074 |
| `lamp.right-return-rollover.emitter` | 0.7288 | 0.6332 | table object L39c | top middle 0.0010, top front 0.0023, top whole 0.0005, under wired 0.0172 | L39 0.0050 |
| `lamp.right-side-rollover.emitter` | 0.8720 | 0.2565 | table object L40 | top rear 0.0015 | L40 0.0067 |
| `lamp.1-top-rollover.emitter` | 0.5040 | 0.0795 | table object L41 | top rear 0.0026, bare rear 0.0009 | L41 0.0023 |
| `lamp.2-top-rollover.emitter` | 0.5730 | 0.0785 | table object L42 | top rear 0.0014, bare rear 0.0003, under wired 0.0048 | L42 0.0019 |
| `lamp.3-top-rollover.emitter` | 0.6420 | 0.0785 | table object L43 | top rear 0.0008 | L43 0.0025 |
| `lamp.1-drop-target-light-lower-playfield.emitter` | 0.4421 | 0.6342 | lower board | lower bare 0.0009, lower parts 0.0013, lower bare 2 0.0021 | L44 0.0036 |
| `lamp.2-drop-target-light-lower-playfield.emitter` | 0.4300 | 0.6077 | lower board | lower bare 0.0020, lower parts 0.0007, lower bare 2 0.0021 | L45 0.0012 |
| `lamp.3-drop-target-light-lower-playfield.emitter` | 0.4200 | 0.5836 | lower board | lower bare 0.0009, lower parts 0.0019, lower bare 2 0.0016 | L46 0.0027 |
| `lamp.4-drop-target-light-lower-playfield.emitter` | 0.4115 | 0.5570 | lower board | lower bare 0.0026, lower parts 0.0027, lower bare 2 0.0028 | L47 0.0056 |
| `lamp.1-spot-target-light.emitter` | 0.7095 | 0.5383 | table object L48 | top middle 0.0004, top whole 0.0011, under whole 0.0022, bare right 0.0012 | L48 0.0028 |
| `lamp.2-spot-target-light.emitter` | 0.7205 | 0.5627 | table object L49 | top middle 0.0005, top whole 0.0000, under whole 0.0031 | L49 0.0020 |
| `lamp.3-spot-target-light.emitter` | 0.7290 | 0.5885 | table object L50 | top middle 0.0022, top whole 0.0017 | L50 0.0025 |
| `lamp.4-spot-target-light.emitter` | 0.7420 | 0.6130 | table object L51 | top middle 0.0015, top whole 0.0008, under wired 0.0085 | L51 0.0021 |
| `gi.upper-playfield.socket-1` | 0.2771 | 0.0779 | upper board | top rear 0.0018, bare rear 0.0016 |  |
| `gi.upper-playfield.socket-2` | 0.3826 | 0.1409 | upper board | top rear 0.0014, under rear 0.0023, bare rear 0.0017, bare right 0.0012 |  |
| `gi.upper-playfield.socket-3` | 0.4595 | 0.1279 | upper board | under rear 0.0062, bare rear 0.0017, bare right 0.0003 |  |
| `gi.upper-playfield.socket-4` | 0.5390 | 0.1263 | upper board | under rear 0.0033, bare rear 0.0006, bare right 0.0007 |  |
| `gi.upper-playfield.socket-5` | 0.6082 | 0.1263 | upper board | bare rear 0.0013, bare right 0.0018 |  |
| `gi.upper-playfield.socket-6` | 0.6877 | 0.1271 | upper board | top rear 0.0023, bare rear 0.0023 |  |
| `gi.upper-playfield.socket-7` | 0.1185 | 0.1425 | upper board | top rear 0.0024, bare rear 0.0003 |  |
| `gi.upper-playfield.socket-8` | 0.8585 | 0.1678 | upper board | top rear 0.0034 |  |
| `gi.upper-playfield.socket-9` | 0.1123 | 0.1975 | upper board | bare rear 0.0007 |  |
| `gi.upper-playfield.socket-10` | 0.2903 | 0.2208 | upper board | top rear 0.0009, bare rear 0.0010, bare right 0.0009 |  |
| `gi.upper-playfield.socket-11` | 0.7979 | 0.2617 | upper board | top rear 0.0003, bare rear 0.0008, bare right 0.0011 |  |
| `gi.upper-playfield.socket-12` | 0.8223 | 0.3137 | upper board | top rear 0.0005, bare rear 0.0041, bare right 0.0005 |  |
| `gi.upper-playfield.socket-13` | 0.7869 | 0.5303 | upper board | top middle 0.0029 |  |
| `gi.upper-playfield.socket-14` | 0.8069 | 0.5792 | upper board | top middle 0.0038, top whole 0.0010 |  |
| `gi.upper-playfield.socket-15` | 0.0415 | 0.6031 | upper board | top middle 0.0037, top whole 0.0061 |  |
| `gi.upper-playfield.socket-16` | 0.7367 | 0.6893 | upper board | top middle 0.0085, top front 0.0035 |  |
| `gi.upper-playfield.socket-17` | 0.2231 | 0.7246 | upper board | top middle 0.0026, top front 0.0017, top whole 0.0032, under whole 0.0025, under wired 0.0073 |  |
| `gi.upper-playfield.bumper-1` | 0.5295 | 0.3217 | table object Bumper1 | top rear 0.0063, bare rear 0.0042, bare right 0.0026 |  |
| `gi.upper-playfield.bumper-2` | 0.5675 | 0.2190 | table object Bumper2 | top rear 0.0076, bare rear 0.0031, bare right 0.0033 |  |
| `gi.upper-playfield.bumper-3` | 0.7555 | 0.1641 | table object Bumper3 | top rear 0.0060, bare rear 0.0040, bare right 0.0037 |  |
| `gi.upper-playfield.bumper-4` | 0.0965 | 0.6685 | table object Bumper4 | top middle 0.0176 |  |
| `gi.lower-playfield.socket-1` | 0.6522 | 0.4033 | lower board | lower bare 0.0020, lower parts 0.0024, lower bare 2 0.0020 |  |
| `gi.lower-playfield.socket-2` | 0.2028 | 0.4794 | lower board | lower bare 0.0010, lower parts 0.0017, lower bare 2 0.0018 |  |
| `gi.lower-playfield.socket-3` | 0.1245 | 0.5390 | lower board | lower parts 0.0013 |  |
| `gi.lower-playfield.socket-4` | 0.6010 | 0.6633 | lower board | lower bare 0.0009, lower parts 0.0012, lower bare 2 0.0021 |  |
| `gi.lower-playfield.bumper-front` | 0.4559 | 0.7220 | lower bare | lower bare 2 0.0013, lower parts 0.0040 |  |
| `gi.lower-playfield.bumper-rear` | 0.7239 | 0.5345 | lower bare | lower bare 2 0.0010, lower parts 0.0127 |  |
| `gi.window-lamps.socket-1` | 0.5662 | 0.4214 | under whole | under wired 0.0091 |  |
| `gi.window-lamps.socket-2` | 0.4577 | 0.4147 | under whole | under wired 0.0041 |  |
| `gi.window-lamps.socket-3` | 0.3200 | 0.4136 | under whole | under wired 0.0009 |  |
| `gi.window-lamps.socket-4` | 0.7403 | 0.4632 | under whole | under wired 0.0026 |  |
| `gi.window-lamps.socket-5` | 0.6843 | 0.5430 | under whole | under wired 0.0102 |  |
| `gi.window-lamps.socket-6` | 0.6792 | 0.5776 | under whole | under wired 0.0116 |  |
| `gi.window-lamps.socket-7` | 0.6482 | 0.6965 | under whole | under wired 0.0068, under front 0.0063 |  |
| `gi.window-lamps.socket-8` | 0.2351 | 0.5732 | under whole | under wired 0.0181 |  |
| `gi.window-lamps.socket-9` | 0.2639 | 0.6950 | under whole | under wired 0.0121, under front 0.0040 |  |
| `display.credits-tens.display` | 0.1005 | 0.8779 | table object Credits | drawing 0.0036 |  |
| `display.credits-units.display` | 0.1005 | 0.8779 | table object Credits | drawing 0.0036 |  |
| `display.ball-in-play-tens.display` | 0.1625 | 0.8778 | table object BallsInPlay | drawing 0.0049 |  |
| `display.ball-in-play-units.display` | 0.1625 | 0.8778 | table object BallsInPlay | drawing 0.0049 |  |
| `display.lower-playfield-bonus.display` | 0.4592 | 0.7535 | table object BonusDisplay | drawing 0.0054 |  |

Not compared with the drawings:

- `switch.tilt-switch-playboard.sensor`: the SW26 callout is a bare label without a leader or a part, nearer the front than the switch; the photographs of two wired undersides give the position.
- `switch.top-lane-rollunder-switch.sensor`: the SW24 callout is a bare label without a leader or a part, some way from the switch; the photographs give the position.
- `switch.3rd-position-ball-return-trough.sensor`: the SW25 callout is a bare label without a leader or a part, some way from the switch; the photographs give the position.
- `switch.outhole.sensor`: the SW15 callout is a bare label without a leader or a part, some way from the switch; the photographs give the position.
