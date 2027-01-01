# Pinball Magic (Capcom, 1995) spatial review

Status: validated. The machine record is `author_ready` at `machines/author-ready/capcom/pinball-magic-1995.json`.

The frame is the retained known-working table `Pinball Magic (Capcom 1995).vpx`, SHA-256 `a664ed00b79508118c23dbd500e31c9b028edae34b07aeac8bce51c4799cb5d5`, whose embedded script (SHA-256 `a972c985dc3d8c0a231d2d1ac5db2c4e34a2c004c672613134bffbd2c920314e`) binds its objects to addresses. Bounds are `left=0 top=0 right=952 bottom=2096`; a table coordinate is x/952 and y/2096. The manual has location drawings for switches and for solenoids, but none for lamps. So lamp windows and bulb holes were measured on photographs of two bare boards, and a video of the ROM's own lamp test shows which hole belongs to which address.

## Evidence decisions

- All 61 numbered discs of the two location drawings that stand by a drawn part lie within 0.07 of their placement under both fits.
- General illumination: every address lights one or two sockets in the lamp test video. GI 5 and GI 6 light one each; wiring sheet 9 draws two. The rest agree with the sheet. One restored machine has three sockets wired in other colours than the sheet; the machine in the video and a second restored machine agree with it, and the record follows them.
- **S24, the red dome.** The placement is measured on the solenoid drawing, which draws the dome itself. It rests on that one drawing. The photographs put the dome at (0.255, 0.095), 0.014 away, but that place moves by 0.036 between two readers and the possible lenses (at worst 0.041), more than the limit of 0.035, so they only support it. The solenoid test video shows that S24, not S28, lights it.
- **28, 29, 30 and S2, the trough under the bottle.** The opto pairs were measured on photographs of two undersides. The worst case of the camera spread is large there; the numbered discs of the drawings confirm 28, 29, 30 and S2 independently.
- **13 and 14, the diverters.** The placement is the blade in its position with the coil on, which is where the drawing's discs are.
- **S17, the wand's motor**, is recorded at the hand's pivot, as a projection: the drawing prints its number in open space.
- **46** is one leaf switch of the star bumper's kind, recorded with S16 at the upper slingshot's wall. 19 and 22 have two leaf switches each, both placed.
- Cabinet and backbox devices take controlled `not_applicable` records: cabinet switches, the lamps of the coin door and the buttons, the backbox lamps, the knocker, the backbox-only flashers, the diagnostic LEDs and the DMD. S24, S27, S28 and S32 also feed one lamp in the backbox, which their device notes name.

## Location drawings

| Drawing | Controls | Largest leave-one-out control error | Discs | Agree |
| --- | --- | --- | --- | --- |
| Capcom_1995_Pinball_Magic_Manual.pdf PDF page 78, printed page 76: location of solenoids, motors and flashers, drawing P1E3700 | 11 | 0.0328 | 18 | 18 |
| Capcom_1995_Pinball_Magic_Manual.pdf PDF page 77, printed page 75: location of switches and optos, drawing P1E3600 | 11 | 0.033 | 43 | 43 |

Not checked by a disc:

- `device.ball-trough-kicker.effect`: Under the apron, where the location drawings print the number in open space and draw no part, so they check nothing. The placement is the retained table's kicker Slot1, from which this coil serves the ball; a documented projection.
- `device.outhole-kicker.effect`: Under the apron, where the location drawings print the number in open space and draw no part, so they check nothing. The placement is the retained table's kicker Drain, the outhole this coil empties; a documented projection.
- `device.spinner-flashers.emitter.1`: The drawing prints this disc without a leader away from the part, so it checks nothing (docs/SPATIAL.md, 'A leader-less number checks nothing'); the placement is the hole of the bulb that the solenoid test video shows, measured on three pictures.
- `device.spinner-flashers.emitter.2`: The drawing prints this disc without a leader away from the part, so it checks nothing (docs/SPATIAL.md, 'A leader-less number checks nothing'); the placement is the hole of the bulb that the solenoid test video shows, measured on three pictures.
- `device.stage-doors.effect`: One coil opens both doors of the stage. The placement is the middle between the two doors, the retained table's primitives DoorL and DoorR, which the switch drawing's discs 61 and 62 confirm; a documented projection onto that mechanism. The solenoid drawing prints 11 to the left of the stage, where no part is drawn.
- `device.stage-elevator-motor.effect`: The placement is the ball's place on the stage elevator, the retained table's kicker Elevator, which the switch drawing's disc 57 confirms; a documented projection onto that mechanism. The solenoid drawing prints 18 further left, where the motor is, and draws no part there.
- `device.stage-flasher.emitter`: The drawing prints this disc without a leader away from the part, so it checks nothing (docs/SPATIAL.md, 'A leader-less number checks nothing'); the placement is the dome of the stage sign that the solenoid test video shows, checked on four photographs.
- `device.stage-kicker.effect`: The kicker that throws the ball out through the doors. The placement is the ball's place on the stage, the retained table's kicker stagein, which the switch drawing's disc 60 confirms; a documented projection onto that mechanism. The solenoid drawing prints 12 behind it at the rear edge, where no part is drawn.
- `device.wand-flashers.emitter`: The placement is measured on this drawing, which draws the red dome itself and prints no disc 24 on the playfield.
- `device.wand-motor.effect`: The motor sits below the playfield and turns the hand. The placement is the hand's pivot, which the switch drawing's discs 67 and 68 and the solenoid drawing's disc 20 confirm; a documented projection onto that mechanism. The solenoid drawing prints 17 to the right of the hand, where no part is drawn.
- `switch.matrix-19.sensor.2`: The drawing prints the number once, at the rear one of the slingshot's two switches.
- `switch.matrix-22.sensor.2`: The drawing prints the number once, at the rear one of the slingshot's two switches.
- `switch.matrix-58.sensor`: The placement is the ball's place on the stage elevator, the retained table's kicker Elevator, which the switch drawing's disc 57 confirms; a documented projection onto that mechanism. The drawing prints 58 to the left of the elevator, where the motor and its two limit switches are, and draws no part there.
- `switch.matrix-59.sensor`: The placement is the ball's place on the stage elevator, the retained table's kicker Elevator, which the switch drawing's disc 57 confirms; a documented projection onto that mechanism. The drawing prints 59 to the left of the elevator, where the motor and its two limit switches are, and draws no part there.
- `switch.matrix-73.sensor`: Under the apron, where the location drawings print the number in open space and draw no part, so they check nothing. The placement is the retained table's kicker Drain, where its trough object takes the drained ball and sets 73; a documented projection.
- `switch.matrix-74.sensor`: Under the apron, where the location drawings print the number in open space and draw no part, so they check nothing. The placement is the retained table's kicker Slot3, the place in the trough where it sets 74; a documented projection.
- `switch.matrix-75.sensor`: Under the apron, where the location drawings print the number in open space and draw no part, so they check nothing. The placement is the retained table's kicker Slot2, the place in the trough where it sets 75; a documented projection.
- `switch.matrix-76.sensor`: Under the apron, where the location drawings print the number in open space and draw no part, so they check nothing. The placement is the retained table's kicker Slot1, the place in the trough where it sets 76; a documented projection.

## Windows and holes measured square on

| Page | Picture | Controls | Largest leave-one-out error |
| --- | --- | --- | --- |
| board-1 | Pinside post 8273030, picture b102ae23af17: the bare board from above (restoration-1) | 126 | 0.0085 |
| board-2 | Pinside post 6291705, picture 3b3de8808a7f: another owner's bare board from above (owner-2) | 126 | 0.0159 |
| playfield | The retained table's playfield picture Playfield.png, the printed playfield square on; the frame of this register | 0 | frame |
| underside-1 | Pinside post 8301564, picture 227f9a66b7bb: the wired underside, middle and front (restoration-1) | 33 | 0.0158 |
| underside-2 | Pinside post 8466096, picture 01554402102d: the wired underside, middle and front (restoration-2) | 22 | 0.0131 |

Two pictures must agree within 0.02. "Beyond its controls" marks three holes at the board's edge, which the register accepts only because both boards also predict held-out controls farther out than that.

| Opening | x | y | Seen again | Recorded for |
| --- | --- | --- | --- | --- |
| ball_window | 0.886 | 0.527 | board-1 0.0042, board-2 0.0043 | lamp 25, lamp 26, lamp 27, lamp 30, lamp 31, lamp 32 |
| black_hole_2 | 0.456 | 0.104 | board-1 0.0015, board-2 0.003 | lamp 37 |
| build_jackpot | 0.746 | 0.451 | board-1 0.0035, board-2 0.0027 | lamp 85 |
| carpet_ride | 0.297 | 0.531 | board-1 0.0083, board-2 0.0041 | lamp 89 |
| encore | 0.456 | 0.906 | board-1 0.0067, board-2 0.0029 | lamp 45 |
| extra_ball | 0.204 | 0.562 | board-1 0.0016, board-2 0.0025 | lamp 8 |
| front_left_1 | 0.153 | 0.827 | board-1 0.0056, board-2 0.0049 | lamp 10 |
| front_left_2 | 0.219 | 0.85 | board-1 0.0047, board-2 0.0035 | lamp 10 |
| front_right_1 | 0.759 | 0.828 | board-1 0.0073, board-2 0.0054 | lamp 56 |
| front_right_2 | 0.692 | 0.85 | board-1 0.008, board-2 0.0037 | lamp 56 |
| genie_neck | 0.197 | 0.611 | board-1 0.0044, board-2 0.0037 | lamp 7 |
| hansen_balloon | 0.481 | 0.724 | board-1 0.0024, board-2 0.0009 | lamp 35 |
| hansen_box | 0.557 | 0.754 | board-1 0.0014, board-2 0.0046 | lamp 34 |
| hansen_face | 0.558 | 0.723 | board-1 0.0015, board-2 0.0026 | lamp 36 |
| hansen_lock | 0.626 | 0.725 | board-1 0.0034, board-2 0.0019 | lamp 33 |
| hat_hole | 0.862 | 0.446 | board-1 0.0034, board-2 0.0037 | switch 35 |
| hat_side_hole | 0.904 | 0.471 | board-1 0.0029, board-2 0.0053 | lamp 55 |
| jackpot | 0.261 | 0.462 | board-1 0.0019, board-2 0.0026 | lamp 90 |
| jadugar_bottle | 0.557 | 0.625 | board-1 0.0011, board-2 0.0024 | lamp 50 |
| jadugar_carpet | 0.487 | 0.596 | board-1 0.0009, board-2 0.002 | lamp 51 |
| jadugar_face | 0.558 | 0.594 | board-1 0.0006, board-2 0.003 | lamp 52 |
| jadugar_genie_lamp | 0.628 | 0.595 | board-1 0.0031, board-2 0.0035 | lamp 49 |
| jinx | 0.857 | 0.689 | board-1 0.0046, board-2 0.0035 | lamp 9 |
| kenzo_elephant | 0.358 | 0.625 | board-1 0.0021, board-2 0.0023 | lamp 58 |
| kenzo_face | 0.356 | 0.594 | board-1 0.0029, board-2 0.0034 | lamp 60 |
| kenzo_magic8 | 0.437 | 0.598 | board-1 0.0017, board-2 0.0048 | lamp 59 |
| kenzo_rings | 0.288 | 0.596 | board-1 0.0016, board-2 0.002 | lamp 57 |
| left_edge_big_2 | 0.056 | 0.519 | board-1 0.002, board-2 0.0042 | solenoid 26 |
| left_edge_mid | 0.044 | 0.488 | board-1 0.002, board-2 0.0014 | lamp 19 |
| left_field | 0.144 | 0.285 | board-1 0.0035, board-2 0.0041 | lamp 20 |
| left_sling_1 | 0.212 | 0.727 | board-1 0.003, board-2 0.0022 | switch 19 |
| left_sling_2 | 0.182 | 0.739 | board-1 0.0024, board-2 0.0014 | lamp 11 |
| left_sling_3 | 0.245 | 0.773 | board-1 0.0041, board-2 0.002 | switch 19 |
| left_sling_4 | 0.217 | 0.788 | board-1 0.0028, board-2 0.0009 | lamp 11 |
| left_when_lit | 0.132 | 0.692 | board-1 0.0043, board-2 0.0027 | lamp 5 |
| letter_a | 0.532 | 0.357 | board-1 0.0043, board-2 0.0011 | lamp 77 |
| letter_c | 0.62 | 0.43 | board-1 0.004, board-2 0.0027 | lamp 80 |
| letter_g | 0.562 | 0.381 | board-1 0.0042, board-2 0.0032 | lamp 78 |
| letter_i | 0.59 | 0.406 | board-1 0.004, board-2 0.003 | lamp 79 |
| letter_m | 0.502 | 0.333 | board-1 0.0039, board-2 0.002 | lamp 76 |
| loop_1 | 0.368 | 0.174 | board-1 0.0012, board-2 0.0003 | lamp 104 |
| loop_2 | 0.784 | 0.394 | board-1 0.0052, board-2 0.0042 | lamp 86 |
| matra_face | 0.459 | 0.493 | board-1 0.0022, board-2 0.006 | solenoid 27 |
| matra_socket_left | 0.415 | 0.497 | underside-2 0.0058 | lamp 13 |
| matra_socket_right | 0.504 | 0.502 | underside-2 0.002 | lamp 13 |
| mayhem_burst | 0.733 | 0.557 | board-1 0.0026, board-2 0.0017 | lamp 81 |
| mystique_balloon | 0.532 | 0.659 | board-1 0.0028, board-2 0.0029 | lamp 53 |
| mystique_barrel | 0.387 | 0.66 | board-1 0.0006, board-2 0.0021 | lamp 61 |
| mystique_face | 0.461 | 0.658 | board-1 0.0036, board-2 0.0028 | lamp 54 |
| mystique_sleeve | 0.456 | 0.688 | board-1 0.0014, board-2 0.002 | lamp 62 |
| nost_face | 0.456 | 0.788 | board-1 0.002, board-2 0.0018 | lamp 40 |
| nost_morph | 0.437 | 0.818 | board-1 0.0026, board-2 0.0022 | lamp 48 |
| nost_spoon | 0.382 | 0.789 | board-1 0.0016, board-2 0.001 | lamp 47 |
| nost_world | 0.522 | 0.791 | board-1 0.0028, board-2 0.0008 | lamp 39 |
| notch_bay_1 | 0.054 | 0.385 | board-1 0.0024, board-2 0.003 | lamp 20 |
| notch_bay_2 | 0.042 | 0.412 | board-1 0.0018 (beyond its controls), board-2 0.0074 (beyond its controls) | lamp 19 |
| power_change | 0.545 | 0.472 | board-1 0.0031, board-2 0.0031 | lamp 14 |
| presto_changeo | 0.715 | 0.63 | board-1 0.0014, board-2 0.002 | lamp 121 |
| reappearing_ball | 0.457 | 0.865 | board-1 0.0037, board-2 0.0019 | lamp 63 |
| rear_lane_hole | 0.427 | 0.021 | board-1 0.0053, board-2 0.01 | lamp 29 |
| rear_mid_big_1 | 0.394 | 0.038 | board-1 0.0038, board-2 0.0056 | solenoid 29 |
| rear_mid_big_2 | 0.329 | 0.093 | board-1 0.0019, board-2 0.0043 | solenoid 29 |
| rear_mid_small | 0.312 | 0.117 | board-1 0.0006, board-2 0.0042 | lamp 28 |
| rear_right_corner_hole | 0.959 | 0.049 | board-2 0.0046 (beyond its controls) | lamp 37 |
| right_edge_1 | 0.962 | 0.237 | board-1 0.0018 (beyond its controls), board-2 0.0027 (beyond its controls) | lamp 38 |
| right_edge_2 | 0.924 | 0.303 | board-1 0.0022, board-2 0.0028 | lamp 46 |
| right_edge_3 | 0.89 | 0.361 | board-1 0.0039, board-2 0.0035 | lamp 55 |
| right_edge_big | 0.911 | 0.375 | board-1 0.0032, board-2 0.0061 | solenoid 32 |
| right_sling_1 | 0.701 | 0.727 | board-1 0.0043, board-2 0.0023 | switch 22 |
| right_sling_2 | 0.731 | 0.739 | board-1 0.0048, board-2 0.0027 | lamp 64 |
| right_sling_3 | 0.667 | 0.772 | board-1 0.008, board-2 0.0033 | switch 22 |
| right_sling_4 | 0.695 | 0.788 | board-1 0.004, board-2 0.0012 | lamp 64 |
| right_when_lit | 0.782 | 0.69 | board-1 0.0036, board-2 0.0024 | lamp 12 |
| right_wood_hole | 0.872 | 0.571 | board-2 0.0022 | lamp 107 |
| save_hand | 0.059 | 0.722 | board-1 0.0055, board-2 0.0082 | lamp 6 |
| shaman_face | 0.357 | 0.723 | board-1 0.0013, board-2 0.0026 | lamp 44 |
| shaman_snake | 0.358 | 0.754 | board-1 0.0015, board-2 0.0014 | lamp 42 |
| shaman_spell | 0.431 | 0.726 | board-1 0.001, board-2 0.0008 | lamp 43 |
| shaman_sword | 0.288 | 0.725 | board-1 0.0015, board-2 0.0004 | lamp 41 |
| showtime | 0.482 | 0.255 | board-1 0.0018, board-2 0.0026 | lamp 109 |
| side_hole_front | 0.11 | 0.213 | board-2 0.0032 | lamp 106 |
| side_hole_rear | 0.074 | 0.138 | board-2 0.0033 | lamp 105 |
| silence_mouth | 0.224 | 0.416 | board-1 0.003, board-2 0.0022 | lamp 91 |
| silence_triangle | 0.37 | 0.472 | board-1 0.0025, board-2 0.0017 | lamp 16 |
| spoon_man | 0.379 | 0.284 | board-1 0.0034, board-2 0.0031 | lamp 112 |
| stage_hole_right | 0.884 | 0.108 | board-1 0.0036, board-2 0.008 | lamp 38 |
| super_spinner | 0.37 | 0.137 | board-1 0.0006, board-2 0.0024 | lamp 103 |
| sword_trick | 0.284 | 0.306 | board-1 0.0023, board-2 0.0025 | lamp 100 |
| triangle_hole_right | 0.763 | 0.303 | board-1 0.0038, board-2 0.0034 | lamp 46 |
| triple_power_play | 0.456 | 0.541 | board-1 0.0013, board-2 0.0028 | lamp 15 |
| trunk_lid_front | 0.114 | 0.454 | board-1 0.0016, board-2 0.0099 | lamp 96 |
| trunk_lid_middle | 0.129 | 0.426 | board-1 0.0021, board-2 0.004 | lamp 95 |
| trunk_lid_rear | 0.147 | 0.396 | board-1 0.0039, board-2 0.0106 | lamp 94 |
| vanishing_spot | 0.776 | 0.512 | board-1 0.0009, board-2 0.0031 | lamp 82 |

## Parts above the board

Photographs of four assembled machines. The place of each part is compared with the table object it is recorded at; for the red dome, with the drawing.

| View | Picture | Controls | RMS error in pixels |
| --- | --- | --- | --- |
| game-a | Pinside post 9225372, picture db8d742e0218: the assembled playfield (seller-1) | 41 | 5.4 |
| game-b | Pinside post 8595117, picture 58230a29dbd6: the assembled playfield, rear half (restoration-3) | 13 | 3.3 |
| game-c | Pinside post 2386808, picture afd24b0527fc: the assembled playfield (owner-4) | 39 | 4.1 |
| game-d | Pinside post 8595117, picture bbfce8f11a9b: the assembled playfield (restoration-3) | 41 | 3.3 |
| game-e | Pinside post 2386110, picture 37cfec41bdea: the middle of the assembled playfield (owner-5) | 12 | 3.4 |
| game-f | Pinside post 2386808, picture de864ff5af92: the middle of the assembled playfield (owner-4) | 18 | 5.1 |

| Part | x | y | Photographs | Compared with | Away | Spread, mixed and worst |
| --- | --- | --- | --- | --- | --- | --- |
| bumper_dome | 0.702 | 0.216 | 6 | Primitive.F181 | 0.007 | 0.01 and 0.012 |
| critic_front | 0.749 | 0.336 | 5 | Primitive.l88p | 0.005 | 0.008 and 0.011 |
| critic_rear | 0.708 | 0.319 | 4 | Primitive.l87p | 0.015 | 0.019 and 0.024 |
| green_dome | 0.056 | 0.376 | 4 | Primitive.l178p | 0.008 | 0.015 and 0.021 |
| lock_1 | 0.098 | 0.292 | 5 | Primitive.l99p | 0.018 | 0.025 and 0.027 |
| lock_2 | 0.14 | 0.289 | 5 | Primitive.l98p | 0.02 | 0.026 and 0.027 |
| lock_3 | 0.182 | 0.284 | 5 | Primitive.l97p | 0.021 | 0.026 and 0.027 |
| red_dome | 0.255 | 0.095 | 4 | Drawing.red_dome | 0.014 | 0.036 and 0.041 |
| stage_1 | 0.629 | 0.145 | 4 | Primitive.l113p | 0.007 | 0.015 and 0.016 |
| stage_2 | 0.673 | 0.146 | 4 | Primitive.l117p | 0.007 | 0.015 and 0.017 |
| stage_3 | 0.735 | 0.143 | 4 | Primitive.L114P | 0.009 | 0.014 and 0.017 |
| stage_4 | 0.796 | 0.147 | 4 | Primitive.l116p | 0.015 | 0.023 and 0.026 |
| stage_5 | 0.841 | 0.146 | 4 | Primitive.l115p | 0.017 | 0.027 and 0.029 |

The mixed spread counts against the limit of 0.035. Beyond it: red_dome. See the decisions above.

## Parts below the board

Photographs of two machines' undersides, solved in the mirrored frame and written back. These places are recorded as measured; the captive ball's are compared with the table's lights.

| View | Picture | Controls | RMS error in pixels |
| --- | --- | --- | --- |
| underside-1 | Pinside post 8301564, picture 227f9a66b7bb: the wired underside, middle and front (restoration-1) | 36 | 6.9 |
| underside-2 | Pinside post 8466096, picture 01554402102d: the wired underside, middle and front (restoration-2) | 23 | 6.4 |
| underside-3 | Pinside post 8308111, picture 5680ac93212a: the wired underside with the trough under the bottle (restoration-1) | 15 | 5.4 |
| underside-4 | Pinside post 8468749, picture 78eca832294e: the wired underside with the trough under the bottle (restoration-2) | 17 | 4.9 |
| underside-5 | Pinside post 8305720, picture 7daac54c10c2: the wired underside, rear, with the captive ball lamps (restoration-1) | 29 | 5.7 |
| underside-6 | Pinside post 8308111, picture 3ee59eaf368b: the wired underside, rear, with the captive ball lamps (restoration-1) | 17 | 4.7 |

| Part | x | y | Photographs | Compared with | Away | Spread, mixed and worst |
| --- | --- | --- | --- | --- | --- | --- |
| captive_1 | 0.189 | 0.116 | 2 | Primitive.l17 | 0.0341 | 0.012 and 0.013 |
| captive_2 | 0.199 | 0.136 | 2 | Primitive.L18 | 0.0258 | 0.007 and 0.009 |
| captive_3 | 0.206 | 0.158 | 2 | Primitive.L21 | 0.0183 | 0.01 and 0.011 |
| captive_4 | 0.225 | 0.177 | 2 | Primitive.L22 | 0.022 | 0.007 and 0.009 |
| captive_5 | 0.228 | 0.201 | 2 | Primitive.L23 | 0.0087 | 0.009 and 0.011 |
| captive_6 | 0.25 | 0.217 | 2 | Primitive.L24 | 0.0209 | 0.005 and 0.006 |
| opto_1 | 0.284 | 0.682 | 4 | - | - | 0.046 and 0.172 |
| opto_2 | 0.257 | 0.663 | 4 | - | - | 0.037 and 0.163 |
| opto_3 | 0.228 | 0.643 | 4 | - | - | 0.028 and 0.171 |

The mixed spread counts against the limit of 0.035. Beyond it: opto_1, opto_2. See the decisions above.

## Explicit projections

- Lamp 25: The six coloured lamps stand together under the colour ball, on a board of their own. The placement is the opening in the playfield below the ball, the same for all six; a documented projection.
- Lamp 26: The six coloured lamps stand together under the colour ball, on a board of their own. The placement is the opening in the playfield below the ball, the same for all six; a documented projection.
- Lamp 27: The six coloured lamps stand together under the colour ball, on a board of their own. The placement is the opening in the playfield below the ball, the same for all six; a documented projection.
- Lamp 30: The six coloured lamps stand together under the colour ball, on a board of their own. The placement is the opening in the playfield below the ball, the same for all six; a documented projection.
- Lamp 31: The six coloured lamps stand together under the colour ball, on a board of their own. The placement is the opening in the playfield below the ball, the same for all six; a documented projection.
- Lamp 32: The six coloured lamps stand together under the colour ball, on a board of their own. The placement is the opening in the playfield below the ball, the same for all six; a documented projection.
- Lamp 118: The lamp sits in the ring on the hand and turns with it. The placement is the hand's pivot, the one point of it that does not move; a documented projection.
- Solenoid 6: Under the apron, where the location drawings print the number in open space and draw no part, so they check nothing. The placement is the retained table's kicker Slot1, from which this coil serves the ball; a documented projection.
- Solenoid 7: Under the apron, where the location drawings print the number in open space and draw no part, so they check nothing. The placement is the retained table's kicker Drain, the outhole this coil empties; a documented projection.
- Solenoid 11: One coil opens both doors of the stage. The placement is the middle between the two doors, the retained table's primitives DoorL and DoorR, which the switch drawing's discs 61 and 62 confirm; a documented projection onto that mechanism. The solenoid drawing prints 11 to the left of the stage, where no part is drawn.
- Solenoid 12: The kicker that throws the ball out through the doors. The placement is the ball's place on the stage, the retained table's kicker stagein, which the switch drawing's disc 60 confirms; a documented projection onto that mechanism. The solenoid drawing prints 12 behind it at the rear edge, where no part is drawn.
- Solenoid 17: The motor sits below the playfield and turns the hand. The placement is the hand's pivot, which the switch drawing's discs 67 and 68 and the solenoid drawing's disc 20 confirm; a documented projection onto that mechanism. The solenoid drawing prints 17 to the right of the hand, where no part is drawn.
- Solenoid 18: The placement is the ball's place on the stage elevator, the retained table's kicker Elevator, which the switch drawing's disc 57 confirms; a documented projection onto that mechanism. The solenoid drawing prints 18 further left, where the motor is, and draws no part there.
- Solenoid 20: The two coils stand side by side in the hand, where the solenoid drawing prints 20 twice, and turn with it. One placement at the hand's pivot, the one point of it that does not move, stands for both; a documented projection.
- Switch 58: The placement is the ball's place on the stage elevator, the retained table's kicker Elevator, which the switch drawing's disc 57 confirms; a documented projection onto that mechanism. The drawing prints 58 to the left of the elevator, where the motor and its two limit switches are, and draws no part there.
- Switch 59: The placement is the ball's place on the stage elevator, the retained table's kicker Elevator, which the switch drawing's disc 57 confirms; a documented projection onto that mechanism. The drawing prints 59 to the left of the elevator, where the motor and its two limit switches are, and draws no part there.
- Switch 73: Under the apron, where the location drawings print the number in open space and draw no part, so they check nothing. The placement is the retained table's kicker Drain, where its trough object takes the drained ball and sets 73; a documented projection.
- Switch 74: Under the apron, where the location drawings print the number in open space and draw no part, so they check nothing. The placement is the retained table's kicker Slot3, the place in the trough where it sets 74; a documented projection.
- Switch 75: Under the apron, where the location drawings print the number in open space and draw no part, so they check nothing. The placement is the retained table's kicker Slot2, the place in the trough where it sets 75; a documented projection.
- Switch 76: Under the apron, where the location drawings print the number in open space and draw no part, so they check nothing. The placement is the retained table's kicker Slot1, the place in the trough where it sets 76; a documented projection.

## Counts

- Placements: 185 (validated 185)
- Located input addresses: 49
- Located output bindings: 122
- Inputs with a controlled `cabinet_or_service` record: 11
- Inputs with a controlled `unused` record: 20
- Inputs with a controlled `virtual` record: 16
- Outputs with a controlled `cabinet_or_service` record: 39
- Outputs with a controlled `unused` record: 1
- Outputs with a controlled `virtual` record: 25

## Retained evidence

- Table extraction: 1120 files, manifest SHA-256 `c7f245d797430fc18e15aeba65be1632fe596f4be4f5aa69b0ce473940cef906`.
- Manual SHA-256 `f683913f04a835c911849c814af67f4f5c30575c2c260ae6443342b0ea46e328`; committed excerpts under `evidence/excerpts/capcom.pinball-magic.1995/`.
- `external:pinmame-review-artifacts/pinball-magic-1995/callout-check/`, manifest SHA-256 `dd71e73f25308c5a45da5ff98ed8935761479cb3b3c92ecd23f39d1fd4590aec`.
- `external:pinmame-review-artifacts/pinball-magic-1995/photo-reads/`, manifest SHA-256 `80f57a6f6ff6f59025cb089b533107db161b98036fe681481a1d680424aa83a6`.
- `external:pinmame-manuals/by-machine/capcom.pinball-magic.1995/ipdb/`, manifest SHA-256 `81ebfaadadd7c7b3090a791d2c7fcc64ddc2cee97e3b60049432e21f0b23b733`.
- `external:pinmame-manuals/by-machine/capcom.pinball-magic.1995/bulletins/`, manifest SHA-256 `6ce2cc650b8e1d91a1d02605107791e02278b1edd8ac364651b6f8169ca0c025`.
- `external:pinmame-manuals/by-machine/capcom.pinball-magic.1995/pinside/`, manifest SHA-256 `fc3196ddd6591848ab23bc56fafe0067c2fbb9b51beeb05bf267ce9c3dc41537`.
- `external:pinmame-manuals/by-machine/capcom.pinball-magic.1995/aaarpinball/`, manifest SHA-256 `ce1cf4a30989740d6252c00b6fd27a63de4d1466f32a0c302a644ff5c5bdc5cf`.
- `external:pinmame-manuals/by-machine/capcom.pinball-magic.1995/video-lamp-test/`, manifest SHA-256 `a73d758a1d1dc89798960aaa7ad9e8911c97c61d966864c5d9ff4898bbc06360`.
- `external:pinmame-manuals/by-machine/capcom.pinball-magic.1995/video-solenoid-test/`, manifest SHA-256 `a03182c89a7fc95286ae97018de930eed9f6fd60321c49c08fa6184c4ac420cb`.
- `external:pinmame-manuals/by-machine/capcom.pinball-magic.1995/video-restoration-1/`, manifest SHA-256 `bb587bcecae6a5f86f844331667be0cbd10957a02a56d8bd9ea17310d56a30e9`.
