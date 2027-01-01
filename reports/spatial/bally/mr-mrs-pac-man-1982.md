# Mr. & Mrs. Pac-Man (Bally 1982) spatial audit

Coverage is **author ready**. Promoted: a photograph measures or confirms every placement inside its controls, except 35 that photographs of two boards extrapolate, and no used playfield device is unplaced.

The definition holds 176 validated placements and 109 controlled not-applicable records.

## Frame and method

The frame is the retained table: 952 × 1974 units, SHA-256 `59073b465dbd7ee053138c63000471ad0fe6f623158738b697adab59d19cfecd`, extraction manifest `70c64f14983534fb3c6a1e44a19144dcf267d00a9d4bba3aae20dfb707bcee0e` over 904 files. Table objects: x=raw_x/952, y=raw_y/1974, rounded to six decimal places. Register positions: photographs fitted by homography to the table's playfield picture, rounded to three decimal places. 0 is left/rear, 1 is right/apron.
[Pictures, reads and fits](../../../evidence/excerpts/bally.mr-mrs-pac-man.1982/photo-register.md)

| Picture | Source | Controls | Largest residual | Largest leave-one-out miss |
| --- | --- | ---: | ---: | ---: |
| bare-top-b | `photo.mr-mrs-pac-man.bare-top-b` | 66 | 0.012 | 0.0135 |
| bare-top-c | `photo.mr-mrs-pac-man.bare-top-c` | 63 | 0.0116 | 0.0126 |
| bare-underside-a | `photo.mr-mrs-pac-man.bare-underside` | 64 | 0.0126 | 0.0138 |
| complete-top | `photo.mr-mrs-pac-man.complete-top` | 28 | 0.0055 | 0.0088 |
| complete-top-2 | `photo.mr-mrs-pac-man.complete-top-2` | 20 | 0.0047 | 0.0059 |
| harness-underside | `photo.mr-mrs-pac-man.harness-underside` | 24 | 0.0099 | 0.0122 |
| left-targets | `photo.mr-mrs-pac-man.left-targets` | 9 | 0.004 | 0.0098 |
| rear-targets | `photo.mr-mrs-pac-man.rear-targets` | 10 | 0.0089 | 0.0153 |
| right-targets | `photo.mr-mrs-pac-man.right-targets` | 10 | 0.0043 | 0.0096 |
| wired-underside | `photo.mr-mrs-pac-man.wired-underside` | 26 | 0.0131 | 0.0164 |

The table objects used lie at most 0.0167 from the measured parts. Every check stays within 0.02.

These placements lie outside the controls of their photographs. The photographs of two boards agree on each:

- `switch.outhole.sensor-1`: 0.0014 apart; bare-underside-a: 0.1096 beyond its controls, 17 controls held out over 0.2291, worst error 0.0165; bare-top-c: 0.1103 beyond its controls, 17 controls held out over 0.2291, worst error 0.0179.
- `switch.left-saucer.sensor-1`: 0.0003 apart; bare-underside-a: 0.0706 beyond its controls, 8 controls held out over 0.2019, worst error 0.0052; bare-top-c: 0.0057 beyond its controls, 2 controls held out over 0.0781, worst error 0.0032.
- `switch.left-return-lane-right-outlane.sensor-1`: 0.003 apart; bare-underside-a: 0.0725 beyond its controls, 9 controls held out over 0.1649, worst error 0.0047; bare-top-c: 0.0747 beyond its controls, 8 controls held out over 0.1649, worst error 0.0074.
- `switch.left-return-lane-right-outlane.sensor-2`: 0.0042 apart; bare-underside-a: 0.0608 beyond its controls, 2 controls held out over 0.1272, worst error 0.0116; bare-top-c: 0.0608 beyond its controls, 2 controls held out over 0.168, worst error 0.0128.
- `switch.right-return-lane.sensor-1`: 0.003 apart; bare-underside-a: 0.0139 beyond its controls, 2 controls held out over 0.1272, worst error 0.0116; bare-top-c: 0.0139 beyond its controls, 2 controls held out over 0.168, worst error 0.0128.
- `switch.left-outlane.sensor-1`: 0.0034 apart; bare-underside-a: 0.1218 beyond its controls, 11 controls held out over 0.2743, worst error 0.0044; bare-top-c: 0.1236 beyond its controls, 23 controls held out over 0.2516, worst error 0.0069.
- `switch.tilt.sensor-1`: 0.0034 apart; bare-underside-a: 0.1189 beyond its controls, 19 controls held out over 0.2537, worst error 0.0145; wired-underside: 0.1563 beyond its controls, 13 controls held out over 0.333, worst error 0.0191.
- `switch.left-slingshot.sensor-1`: 0.0037 apart; bare-underside-a: 0.0141 beyond its controls, 2 controls held out over 0.1093, worst error 0.0028; bare-top-c: 0.0175 beyond its controls, 2 controls held out over 0.1131, worst error 0.0061.
- `switch.left-slingshot.sensor-2`: 0.0033 apart; bare-underside-a: 0.0241 beyond its controls, 2 controls held out over 0.1093, worst error 0.0028; bare-top-c: 0.0246 beyond its controls, 2 controls held out over 0.1131, worst error 0.0061.
- `switch.wire-spinners.sensor-1`: 0.0012 apart; bare-underside-a: 0.0754 beyond its controls, 7 controls held out over 0.2678, worst error 0.004; bare-top-c: 0.0764 beyond its controls, 7 controls held out over 0.1808, worst error 0.0066.
- `switch.wire-spinners.sensor-2`: 0.0058 apart; bare-underside-a: 0.0504 beyond its controls, 7 controls held out over 0.164, worst error 0.0142; bare-top-c: 0.0521 beyond its controls, 2 controls held out over 0.1389, worst error 0.0041.
- `lamp.lane-arrow-10000.emitter-1`: 0.0025 apart; bare-underside-a: 0.0133 beyond its controls, 2 controls held out over 0.0467, worst error 0.0029; bare-top-c: 0.0132 beyond its controls, 2 controls held out over 0.0467, worst error 0.0046.
- `lamp.lane-extra-ball.emitter-1`: 0.0009 apart; bare-underside-a: 0.0422 beyond its controls, 3 controls held out over 0.0913, worst error 0.0031; bare-top-c: 0.0278 beyond its controls, 2 controls held out over 0.1123, worst error 0.0029.
- `lamp.lane-extra-ball.emitter-2`: 0.0037 apart; bare-underside-a: 0.0028 beyond its controls, 2 controls held out over 0.0221, worst error 0.0078; bare-top-c: 0.007 beyond its controls, 2 controls held out over 0.164, worst error 0.0031.
- `lamp.saucer-maze-arrows.emitter-2`: 0.0052 apart; bare-underside-a: 0.0187 beyond its controls, 2 controls held out over 0.1594, worst error 0.0079; bare-top-c: 0.0103 beyond its controls, 2 controls held out over 0.0403, worst error 0.0054.
- `lamp.same-player-shoots-again.emitter-1`: 0.003 apart; bare-underside-a: 0.0283 beyond its controls, 2 controls held out over 0.1584, worst error 0.013; bare-top-c: 0.0303 beyond its controls, 2 controls held out over 0.1584, worst error 0.0145.
- `lamp.left-gate-arrow.emitter-1`: 0.0014 apart; bare-underside-a: 0.0241 beyond its controls, 2 controls held out over 0.1093, worst error 0.0028; bare-top-c: 0.0241 beyond its controls, 2 controls held out over 0.1194, worst error 0.0058.
- `lamp.credit-indicator.emitter-1`: 0.0045 apart; bare-underside-a: 0.126 beyond its controls, 11 controls held out over 0.2743, worst error 0.0044; bare-top-c: 0.1276 beyond its controls, 25 controls held out over 0.2558, worst error 0.0064.
- `gi.playfield.emitter-1`: 0.0038 apart; bare-underside-a: 0.0578 beyond its controls, 2 controls held out over 0.1389, worst error 0.0074; bare-top-c: 0.0492 beyond its controls, 3 controls held out over 0.1549, worst error 0.0068.
- `gi.playfield.emitter-2`: 0.004 apart; bare-underside-a: 0.0685 beyond its controls, 2 controls held out over 0.1389, worst error 0.0074; bare-top-c: 0.0638 beyond its controls, 3 controls held out over 0.1549, worst error 0.0068.
- `gi.playfield.emitter-7`: 0.0024 apart; bare-underside-a: 0.019 beyond its controls, 2 controls held out over 0.0731, worst error 0.0027; bare-top-c: 0 beyond its controls, largest leave-one-out error 0.0126.
- `gi.playfield.emitter-8`: 0.0021 apart; bare-underside-a: 0.0134 beyond its controls, 2 controls held out over 0.0731, worst error 0.0027; bare-top-c: 0 beyond its controls, largest leave-one-out error 0.0126.
- `gi.playfield.emitter-18`: 0.0031 apart; bare-underside-a: 0.1607 beyond its controls, 10 controls held out over 0.333, worst error 0.0116; bare-top-c: 0.1488 beyond its controls, 9 controls held out over 0.3251, worst error 0.0117.
- `gi.playfield.emitter-19`: 0.0017 apart; bare-underside-a: 0.0658 beyond its controls, 7 controls held out over 0.2678, worst error 0.004; bare-top-c: 0.0667 beyond its controls, 7 controls held out over 0.1808, worst error 0.0066.
- `gi.playfield.emitter-21`: 0.0028 apart; bare-underside-a: 0.1002 beyond its controls, 16 controls held out over 0.2142, worst error 0.0152; bare-top-c: 0.1276 beyond its controls, 11 controls held out over 0.2643, worst error 0.0125.
- `gi.playfield.emitter-22`: 0.0033 apart; bare-underside-a: 0.0715 beyond its controls, 9 controls held out over 0.1649, worst error 0.0047; bare-top-c: 0.0729 beyond its controls, 8 controls held out over 0.1649, worst error 0.0074.
- `gi.playfield.emitter-23`: 0.003 apart; bare-underside-a: 0.0357 beyond its controls, 2 controls held out over 0.1272, worst error 0.0116; bare-top-c: 0.0357 beyond its controls, 2 controls held out over 0.168, worst error 0.0128.
- `gi.playfield.emitter-24`: 0.0058 apart; bare-underside-a: 0.127 beyond its controls, 20 controls held out over 0.2551, worst error 0.0146; bare-top-c: 0.127 beyond its controls, 16 controls held out over 0.2551, worst error 0.0166.
- `device.left-saucer-kick-left.effect-1`: 0.0003 apart; bare-underside-a: 0.0706 beyond its controls, 8 controls held out over 0.2019, worst error 0.0052; bare-top-c: 0.0057 beyond its controls, 2 controls held out over 0.0781, worst error 0.0032.
- `device.left-saucer-kick-right.effect-1`: 0.0003 apart; bare-underside-a: 0.0706 beyond its controls, 8 controls held out over 0.2019, worst error 0.0052; bare-top-c: 0.0057 beyond its controls, 2 controls held out over 0.0781, worst error 0.0032.
- `device.outhole-kicker.effect-1`: 0.0039 apart; bare-underside-a: 0.1298 beyond its controls, 20 controls held out over 0.2743, worst error 0.0136; bare-top-c: 0.1336 beyond its controls, 19 controls held out over 0.2743, worst error 0.0163.
- `device.left-slingshot-left-drop-target-4.effect-1`: 0.004 apart; bare-underside-a: 0.0181 beyond its controls, 2 controls held out over 0.1093, worst error 0.0028; bare-top-c: 0.0212 beyond its controls, 2 controls held out over 0.1131, worst error 0.0061.
- `device.left-outlane-gate.effect-1`: 0.0055 apart; bare-underside-a: 0.1292 beyond its controls, 11 controls held out over 0.2743, worst error 0.0044; bare-top-c: 0.1302 beyond its controls, 26 controls held out over 0.2666, worst error 0.0063.
- `device.right-flippers.effect-1`: 0.0017 apart; bare-underside-a: 0.0622 beyond its controls, 2 controls held out over 0.1376, worst error 0.0065; bare-top-c: 0.0637 beyond its controls, 2 controls held out over 0.168, worst error 0.0082.
- `device.left-flipper.effect-1`: 0.0039 apart; bare-underside-a: 0.0944 beyond its controls, 20 controls held out over 0.1976, worst error 0.0142; bare-top-c: 0.0975 beyond its controls, 19 controls held out over 0.1976, worst error 0.0162.

## General illumination

27 bulbs: One switched string: 24 sockets in holes of the panel, one under the roll-over button and one in each thumper bumper. [Count and wiring](../../../evidence/excerpts/bally.mr-mrs-pac-man.1982/general-illumination.md)

## Projection disclosures

- Every place is the measurement on the photographs. The table objects named in this seed only check it.
- The yellow and the red bulb of a maze space are both placed on the centre of their insert; on the board they stand about 0.0055 in x and 0.003 in y to either side of it.
- The reset coils 13, 14 and 15 are placed on the middle of their bank's opening. The coils that knock down one target are placed on that target.
- The saucer coils are placed on their saucer, the slingshot coils on the openings of their kicking arms. The switch, the coil and the bulb of each thumper bumper stand on its centre. The flipper coils are placed on the flipper pivots.
- The gate 17 is placed on its axle, the outhole kicker 7 on the slot of its arm, the tilt 15 on the middle between the screws of its bracket.
- The three pairs of the playfield display share one window and are all placed on its middle.
