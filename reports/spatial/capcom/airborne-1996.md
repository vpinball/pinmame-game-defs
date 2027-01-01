# Airborne (Capcom, 1996) spatial review

Status: validated. The machine record is `author_ready` at `machines/author-ready/capcom/airborne-1996.json`.

The coordinates start from the retained known-working table `01 RC 4 Airborne (Capcom 1996).vpx`, SHA-256 `1ee0e0bfaf39c3a7c1d4f26425a64d061e22ff3a497c5c7b4b63946bdc2a466b`, whose embedded script (SHA-256 `60c0649e48503928995c84de00a9cb7023d61cec11466d32d2ec4facd9fc8eab`) binds the objects to addresses. Bounds are `left=0 top=0 right=952 bottom=2162`; a table coordinate is x/952 and y/2162. Every placement is then checked against the machine: the manual's three location drawings, photographs of a bare board, a wired underside and an assembled playfield, and the exploded drawing of the back panel.

## Evidence decisions

- 180 of 181 numbered discs lie within 0.07 of their placement under both fits. The one that does not is switch.matrix-55.sensor: the drawing prints its disc beside the ramp, and the photographs place the switch's flap.
- Lamp drawing numbers from 88 on are one below the public lamp: the ROM's position 38B (public 88) is a backbox lamp.
- Measured instead of taken from the table: the four slingshot contacts, the left ramp's slot (S19), the lock door's slot (S7), the jet lock's post hole (S30), the opto under the left ramp (72), the left saucer's lamp (10) and the shafts of both diverters (S17, S31).
- The stunt flashers S21-S25 and S28 stand under the insert of their stunt lamp, as the drawing shows; the table does not model them, so the insert's light gives the place.
- The backbox lamps of the flasher outputs have no playfield position; the device notes count them.
- Cabinet and backbox devices take controlled `not_applicable` records: cabinet switches, the lamps of the coin door and the buttons, the backbox lamps, the knocker, the diagnostic LEDs and the DMD.

## Location drawings

| Drawing | Controls | Largest leave-one-out control error | Discs | Agree |
| --- | --- | --- | --- | --- |
| Capcom_1996_Airborne_Manual.pdf (preliminary manual) PDF page 63: location of lamps, drawing P4E02 | 8 | 0.023 | 108 | 108 |
| Capcom_1996_Airborne_Operators_Manual_no_schematics.pdf PDF page 84, printed page 80: location of solenoids and flashers, drawing P4E03 | 8 | 0.0217 | 27 | 27 |
| Capcom_1996_Airborne_Manual.pdf (preliminary manual) PDF page 71: location of switches and optos, drawing P4E01 | 8 | 0.0223 | 46 | 45 |

Not checked by a disc:

- `device.ball-trough-kicker.effect`: Under the apron, where the location drawings print the number in open space without a leader and draw no part, so they check nothing. The placement is the retained table's kicker BallRelease, from which this coil serves the ball; a documented projection.
- `device.left-ramp-lift.effect`: the drawing prints this disc without a leader in open space, away from any drawn part of the device, so it checks nothing (docs/SPATIAL.md, 'A leader-less number checks nothing'); the placement is an opening measured on three pictures.
- `device.outhole-kicker.effect`: Under the apron, where the location drawings print the number in open space without a leader and draw no part, so they check nothing. The placement is the retained table's kicker Drain, the outhole this coil empties; a documented projection.
- `device.right-diverter.effect`: the drawing prints this disc without a leader in open space, away from any drawn part of the device, so it checks nothing (docs/SPATIAL.md, 'A leader-less number checks nothing'); the placement is measured on the wired underside and lies at the table's diverter.
- `switch.matrix-28.sensor`: Under the apron, where the location drawings print the number in open space without a leader and draw no part, so they check nothing. The placement is the retained table's kicker Drain, where its trough object takes the drained ball and sets 28; a documented projection.
- `switch.matrix-29.sensor`: Under the apron, where the location drawings print the number in open space without a leader and draw no part, so they check nothing. The placement is the retained table's kicker BallRelease, the foot of the trough, which its trough object ejects from; it has no separate objects for the three trough optos, which stand one ball apart along the trough; a documented projection.
- `switch.matrix-30.sensor`: Under the apron, where the location drawings print the number in open space without a leader and draw no part, so they check nothing. The placement is the retained table's kicker BallRelease, the foot of the trough, which its trough object ejects from; it has no separate objects for the three trough optos, which stand one ball apart along the trough; a documented projection.
- `switch.matrix-31.sensor`: Under the apron, where the location drawings print the number in open space without a leader and draw no part, so they check nothing. The placement is the retained table's kicker BallRelease, the foot of the trough, which its trough object ejects from; it has no separate objects for the three trough optos, which stand one ball apart along the trough; a documented projection.
- `switch.matrix-39.sensor`: The opto pair of the left outlane lock. Both switch drawings print its disc below the apron's edge, in open space away from the lock, so it checks nothing. The placement is the lock itself, the retained table's Kicker5 that reports 39, which the solenoid drawing's disc 6 confirms as the place of the lock's kicker; a documented projection onto that mechanism.
- `switch.matrix-67.sensor`: The switch of the up/down ramp mechanism. The switch drawings predate it and print no 67. The placement is the slot through which that mechanism's coil S19 moves the ramp; a documented projection onto the mechanism. On the photographed underside the switch sits about 0.04 to the left of the coil.

## Photographs from above and below

| Page | Picture | Controls | Largest leave-one-out error |
| --- | --- | --- | --- |
| board | IPDB machine 3783, image 20: a bare whitewood board from above | 70 | 0.0189 |
| playfield | The retained table's playfield picture PF_Dark_4k.png, the printed playfield square on; the frame of this register | 0 | frame |
| underside | Pinside topic for-sale-capcoms-airborne-pinball-machine, post 8301139, d30e2f44ae46: the wired underside of a production machine | 20 | 0.0074 |

Two pictures must agree within 0.02.

| Opening | x | y | Seen again |
| --- | --- | --- | --- |
| centre_hole: the single hole in front of the centre bumper through which the lock's post works | 0.486 | 0.329 | board 0.0034, underside 0.0099 |
| left_ramp_slot: the long slot through which the mechanism moves the ramp | 0.064 | 0.251 | board 0.0042, underside 0.0137 (outside its controls) |
| lock_door_slot: the slanting slot in which the lock's door drops | 0.052 | 0.824 | board 0.0068 |
| sling_left_lower: the slingshot's lower switch hole | 0.234 | 0.753 | board 0.0028, underside 0.003 (outside its controls) |
| sling_left_upper: the slingshot's upper switch hole | 0.2 | 0.709 | board 0.0026, underside 0.0106 (outside its controls) |
| sling_right_lower: the slingshot's lower switch hole | 0.667 | 0.751 | board 0.0001, underside 0.0015 (outside its controls) |
| sling_right_upper: the slingshot's upper switch hole | 0.702 | 0.707 | board 0.0028, underside 0.0166 (outside its controls) |
| under_ramp_opto: the opening for the opto pair beside the lane under the left ramp | 0.042 | 0.196 | board 0.0044 (outside its controls) |

The opto pair under the left ramp lies just outside the controls; its disc on the switch drawing confirms it. Measured on the underside alone, with the board's two rear corners added as controls (22 controls, largest leave-one-out error 0.0179):

- diverter_left_arm: (0.346, 0.038), the clamp bolt of the diverter's shaft, on the photographed underside; 0.0279 from the table's Flipper.LeftDiverter.
- diverter_right_arm: (0.883, 0.036), the clamp bolt of the diverter's shaft, on the photographed underside; 0.0075 from the table's Wall.RightDiverter.
- saucer_bulb: (0.074, 0.563), its bulb, on the photographed underside; outside the controls, confirmed by its disc on the lamp drawing.

## Photographs taken at an angle

| View | Picture | Controls | RMS error in pixels |
| --- | --- | --- | --- |
| photo-a | Pinside topic for-sale-capcoms-airborne-pinball-machine, post 8301139, c4328abab3ae: the whole playfield from the front | 32 | 6.7 |
| photo-b | Pinside topic for-sale-capcoms-airborne-pinball-machine, post 8301139, 7ecd63acb536: the rear half from the front right | 13 | 12.6 |
| photo-c | Pinside topic for-sale-capcoms-airborne-pinball-machine, post 8301139, 5c512a4a9bc6: the rear half from the front left | 12 | 8.7 |

| Placement | Recorded | Photographs | Back-panel drawing | Spread, mixed and worst |
| --- | --- | --- | --- | --- |
| `switch.matrix-55.sensor` | x 0.861345, y 0.36494 | (0.867, 0.374), 0.011 away | - | 0.019 and 0.02 |
| `device.back-panel-flashers.emitter.1` | x 0.449949, y 0.0 (the table's y is -0.003331) | x 0.453, 0.0031 away | 0.4357 and 0.438 | 0.018 and 0.021 |
| `device.back-panel-flashers.emitter.2` | x 0.538246, y 0.0 (the table's y is -0.002768) | x 0.536, 0.0022 away | 0.5488 and 0.5521 | 0.011 and 0.016 |
| `device.injector.effect` | x 0.49145, y 0.0 (the table's y is 0.000744) | x 0.495, 0.0035 away | 0.4936 and 0.4969 | 0.016 and 0.018 |

Parts on the back panel are recorded at y = 0. Photographs and drawing must agree along the panel within 0.02, and the mixed spread must stay within 0.035.

## Explicit projections

- Solenoid 1: Under the apron, where the location drawings print the number in open space without a leader and draw no part, so they check nothing. The placement is the retained table's kicker Drain, the outhole this coil empties; a documented projection.
- Solenoid 2: Under the apron, where the location drawings print the number in open space without a leader and draw no part, so they check nothing. The placement is the retained table's kicker BallRelease, from which this coil serves the ball; a documented projection.
- Switch 28: Under the apron, where the location drawings print the number in open space without a leader and draw no part, so they check nothing. The placement is the retained table's kicker Drain, where its trough object takes the drained ball and sets 28; a documented projection.
- Switch 29: Under the apron, where the location drawings print the number in open space without a leader and draw no part, so they check nothing. The placement is the retained table's kicker BallRelease, the foot of the trough, which its trough object ejects from; it has no separate objects for the three trough optos, which stand one ball apart along the trough; a documented projection.
- Switch 30: Under the apron, where the location drawings print the number in open space without a leader and draw no part, so they check nothing. The placement is the retained table's kicker BallRelease, the foot of the trough, which its trough object ejects from; it has no separate objects for the three trough optos, which stand one ball apart along the trough; a documented projection.
- Switch 31: Under the apron, where the location drawings print the number in open space without a leader and draw no part, so they check nothing. The placement is the retained table's kicker BallRelease, the foot of the trough, which its trough object ejects from; it has no separate objects for the three trough optos, which stand one ball apart along the trough; a documented projection.
- Switch 39: The opto pair of the left outlane lock. Both switch drawings print its disc below the apron's edge, in open space away from the lock, so it checks nothing. The placement is the lock itself, the retained table's Kicker5 that reports 39, which the solenoid drawing's disc 6 confirms as the place of the lock's kicker; a documented projection onto that mechanism.
- Switch 67: The switch of the up/down ramp mechanism. The switch drawings predate it and print no 67. The placement is the slot through which that mechanism's coil S19 moves the ramp; a documented projection onto the mechanism. On the photographed underside the switch sits about 0.04 to the left of the coil.

## Counts

- Placements: 191 (validated 191)
- Located input addresses: 50
- Located output bindings: 129
- Inputs with a controlled `cabinet_or_service` record: 11
- Inputs with a controlled `unused` record: 19
- Inputs with a controlled `virtual` record: 16
- Outputs with a controlled `cabinet_or_service` record: 32
- Outputs with a controlled `unused` record: 1
- Outputs with a controlled `virtual` record: 25

## Retained evidence

- Table extraction: 1822 files, manifest SHA-256 `08a46402afcf7b7c2abb784f8704c4db699b50794fe19ef540c31f776d325059`.
- Operators manual SHA-256 `f150a9137d732dff5b52068683a399cd83c9c8d55256a0e1c0ed32daa79c659e`, preliminary manual SHA-256 `bfdb3347fc5b0d716c0086f8ffc86726f78d80bcda5ba6e7c961758da1e669fe`; committed excerpts under `evidence/excerpts/capcom.airborne.1996/`.
- `external:pinmame-review-artifacts/airborne-1996/callout-check/`, manifest SHA-256 `549ab15c4f6e59afd0d060a3a8d27a454af1d91c4131c8ec1bb0128f7eaed10f`.
- `external:pinmame-review-artifacts/airborne-1996/photo-reads/`, manifest SHA-256 `5754fe93317cb56ec70c84f64822c8578a944d9b76d9f157898296603a49847f`.
