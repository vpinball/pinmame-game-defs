# Spy Hunter playfield positions from photographs

The retained table's playfield picture covers the whole table (952 × 1974 units). A pixel of its 2048 × 4096 divided by that size is a table coordinate. Nine photographs of five machines are fitted to it, each by one homography, on the centres of inserts, holes, lamp board sockets and flipper pivots. One underside is fitted twice: its lamp boards and its wood stand at different heights before the camera. The reads, controls and checks are in `tools/seeds/bally/spy-hunter-1984-photo-register.json`; `tools/playfield_register.py` evaluates them.

| Page | File | What it shows | Controls | Largest residual | Largest leave-one-out miss |
| --- | --- | --- | ---: | ---: | ---: |
| table-picture | `extracted/images/Playfield.png` | Artwork, inserts, slots and holes of the playfield | frame |  |  |
| bare-top | `photographs/liveauctioneers-164203078-1.jpg` | The bare playfield of machine A from above | 75 | 0.0083 | 0.0091 |
| underside-b | `photographs/pinside-market-174905-62b1a6086ca6.jpg` | The underside of machine B with its harness, read on the lamp boards, brackets and coils | 56 | 0.0099 | 0.013 |
| underside-b-wood | `photographs/pinside-market-174905-62b1a6086ca6.jpg` | The same picture, read on the sockets and holes in the plane of the wood | 17 | 0.0072 | 0.0115 |
| underside-c | `photographs/pinside-market-174053-ddee04c57286.jpg` | The underside of machine C with its harness | 43 | 0.007 | 0.0088 |
| underside-d | `photographs/pinside-market-145797-a7dae4d98d02.jpg` | The underside of machine D with its harness | 47 | 0.0105 | 0.017 |
| top-b-rear | `photographs/pinside-market-174905-4-8348645b8d59.jpg` | The rear of machine B from above | 57 | 0.0081 | 0.0084 |
| top-b-front | `photographs/pinside-market-174905-5-1cc0f2621d9f.jpg` | The front and the middle of machine B from above | 70 | 0.0079 | 0.0099 |
| top-c | `photographs/pinside-market-174053-6a8a5eb718a5.jpg` | Machine C from above | 49 | 0.0074 | 0.0123 |
| top-d | `photographs/pinside-market-145797-5beb6cd948fc.jpg` | Machine D from above | 65 | 0.0083 | 0.0085 |
| top-e | `photographs/pinside-market-175334-3-c4de523aa85a.jpg` | Machine E from above | 71 | 0.0074 | 0.0092 |

The register holds 127 positions. Each is read on one picture and confirmed on at least one other picture or table object within 0.02 normalized. The largest check offset is 0.0182, at `flipper.lower-right`. The fit that measures or checks a position leaves out the controls within 0.02 of it. Every definition place is the measurement itself, not the table's object.

## Outside the controls

28 positions lie outside the controls of every photograph that could enclose them. For each, photographs of two boards were fitted without the controls nearest to it, to a distance larger than its own, and the worst error of the left-out controls is given:

- `coil.outhole`, (0.222, 0.947): The outhole kicker's plate, under the apron. The two boards differ by 0.0021 (bare-top: 0.105 beyond its controls, 4 controls held out over 0.2436, worst error 0.0067; underside-d: 0.1527 beyond its controls, 10 controls held out over 0.3148, worst error 0.012).
- `flipper.lower-right`, (0.74, 0.783): The pivot of the lower right flipper. The two boards differ by 0.0158 (bare-top: 0 beyond its controls, largest leave-one-out error 0.0091; underside-c: 0.1115 beyond its controls, 20 controls held out over 0.2818, worst error 0.0089).
- `gi.1`, (0.611, 0.03): A bulb at the rear, between the top targets. The two boards differ by 0.0104 (bare-top: 0.06 beyond its controls, 2 controls held out over 0.1388, worst error 0.0046; underside-c: 0.06 beyond its controls, 5 controls held out over 0.1244, worst error 0.0047).
- `gi.2`, (0.933, 0.039): The bulb in the right rear corner. The two boards differ by 0.0095 (bare-top: 0.1169 beyond its controls, 8 controls held out over 0.2693, worst error 0.011; underside-c: 0.245 beyond its controls, 33 controls held out over 0.4951, worst error 0.0115).
- `gi.4`, (0.751, 0.075): A bulb behind the right top targets. The two boards differ by 0.0083 (bare-top: 0.0338 beyond its controls, 2 controls held out over 0.1388, worst error 0.0046; underside-c: 0.1032 beyond its controls, 11 controls held out over 0.24, worst error 0.0188).
- `gi.5`, (0.812, 0.203): A bulb behind the saucer. The two boards differ by 0.0055 (bare-top: 0 beyond its controls, largest leave-one-out error 0.0091; underside-c: 0.0409 beyond its controls, 4 controls held out over 0.0831, worst error 0.0102).
- `gi.10`, (0.048, 0.42): A bulb at the left side, in front of the roll-over buttons. The two boards differ by 0.0048 (bare-top: 0 beyond its controls, largest leave-one-out error 0.0091; underside-b: 0.0739 beyond its controls, 2 controls held out over 0.1816, worst error 0.0128).
- `gi.12`, (0.052, 0.625): A bulb at the left side, behind the outlane. The two boards differ by 0.0081 (bare-top: 0.0077 beyond its controls, 2 controls held out over 0.0586, worst error 0.0046; underside-b-wood: 0.1597 beyond its controls, 8 controls held out over 0.5073, worst error 0.0143).
- `gi.14`, (0.831, 0.693): A bulb in the right triangle. The two boards differ by 0.0037 (bare-top: 0 beyond its controls, largest leave-one-out error 0.0091; underside-c: 0.0981 beyond its controls, 6 controls held out over 0.1969, worst error 0.0152).
- `gi.15`, (0.798, 0.735): The bulb in front of the right triangle. The two boards differ by 0.0074 (bare-top: 0 beyond its controls, largest leave-one-out error 0.0091; underside-c: 0.1037 beyond its controls, 18 controls held out over 0.2818, worst error 0.0128).
- `gi.16`, (0.092, 0.807): The bulb at the left front. The two boards differ by 0.0114 (bare-top: 0.0323 beyond its controls, 2 controls held out over 0.0892, worst error 0.0061; underside-b-wood: 0.2033 beyond its controls, 8 controls held out over 0.5073, worst error 0.0143).
- `lamp.1`, (0.245, 0.049): The 90,000 insert behind the roll-over buttons. The two boards differ by 0.0028 (bare-top: 0.0261 beyond its controls, 6 controls held out over 0.1388, worst error 0.0048; top-e: 0.0287 beyond its controls, 7 controls held out over 0.0576, worst error 0.0081).
- `lamp.5`, (0.937, 0.356): The 10,000 insert of the shooter lane. The two boards differ by 0.0034 (bare-top: 0.0079 beyond its controls, 2 controls held out over 0.1554, worst error 0.0055; underside-c: 0.0409 beyond its controls, 2 controls held out over 0.1866, worst error 0.01).
- `lamp.37`, (0.937, 0.413): The 50,000 insert of the shooter lane. The two boards differ by 0.0055 (bare-top: 0.0075 beyond its controls, 2 controls held out over 0.0825, worst error 0.0059; underside-c: 0.0318 beyond its controls, 2 controls held out over 0.1969, worst error 0.013).
- `lamp.43`, (0.603, 0.089): The arrow of the Boop-Ball target. The two boards differ by 0.0034 (bare-top: 0.0053 beyond its controls, 2 controls held out over 0.1388, worst error 0.0044; underside-c: 0.0363 beyond its controls, 6 controls held out over 0.1049, worst error 0.0043).
- `lamp.59`, (0.155, 0.878): The credit indicator's hole, under the apron. The two boards differ by 0.0098 (bare-top: 0.0702 beyond its controls, 3 controls held out over 0.1726, worst error 0.0061; underside-b-wood: 0.1772 beyond its controls, 8 controls held out over 0.5073, worst error 0.0143).
- `outhole`, (0.449, 0.954): The opening of the outhole. The two boards differ by 0.0056 (bare-top: 0.0213 beyond its controls, 2 controls held out over 0.1031, worst error 0.0057; underside-b: 0.1446 beyond its controls, 28 controls held out over 0.3579, worst error 0.0172).
- `switch.1`, (0.798, 0.711): The slot of the rebound contact at the right triangle. The two boards differ by 0.0044 (bare-top: 0 beyond its controls, largest leave-one-out error 0.0091; underside-c: 0.085 beyond its controls, 6 controls held out over 0.1969, worst error 0.0152).
- `switch.23`, (0.821, 0.585): The target O. The two boards differ by 0.0031 (bare-top: 0 beyond its controls, largest leave-one-out error 0.0091; underside-c: 0.021 beyond its controls, 4 controls held out over 0.0507, worst error 0.0059).
- `switch.24`, (0.82, 0.627): The target T of S-H-O-T. The two boards differ by 0.0028 (bare-top: 0 beyond its controls, largest leave-one-out error 0.0091; underside-c: 0.0466 beyond its controls, 6 controls held out over 0.1969, worst error 0.0152).
- `switch.25-left`, (0.146, 0.655): The slot of the left outlane. The two boards differ by 0.0066 (bare-top: 0 beyond its controls, largest leave-one-out error 0.0091; underside-b: 0.0882 beyond its controls, 2 controls held out over 0.1816, worst error 0.0128).
- `switch.28`, (0.442, 0.033): The top target E. The two boards differ by 0.006 (top-b-rear: 0.0422 beyond its controls, 8 controls held out over 0.0864, worst error 0.0058; top-e: 0.038 beyond its controls, 8 controls held out over 0.0805, worst error 0.0074).
- `switch.29`, (0.501, 0.04): The top target N. The two boards differ by 0.0024 (top-b-rear: 0.0433 beyond its controls, 9 controls held out over 0.0938, worst error 0.0071; top-e: 0.0375 beyond its controls, 8 controls held out over 0.0805, worst error 0.0074).
- `switch.30`, (0.556, 0.046): The top target T. The two boards differ by 0.0056 (top-b-rear: 0.0474 beyond its controls, 8 controls held out over 0.1049, worst error 0.0053; top-e: 0.0371 beyond its controls, 8 controls held out over 0.0805, worst error 0.0074).
- `switch.31`, (0.699, 0.101): The second top target G. The two boards differ by 0.003 (top-b-rear: 0.0586 beyond its controls, 6 controls held out over 0.1969, worst error 0.0103; top-e: 0.0511 beyond its controls, 6 controls held out over 0.1969, worst error 0.008).
- `switch.32`, (0.719, 0.127): The top target K. The two boards differ by 0.0015 (top-b-rear: 0.0494 beyond its controls, 6 controls held out over 0.1969, worst error 0.0103; top-d: 0.0494 beyond its controls, 6 controls held out over 0.1969, worst error 0.0097).
- `switch.33`, (0.938, 0.477): The slot of the shooter lane contact. The two boards differ by 0.0029 (bare-top: 0.0165 beyond its controls, 2 controls held out over 0.0803, worst error 0.0089; underside-c: 0.0437 beyond its controls, 6 controls held out over 0.1969, worst error 0.0152).
- `switch.37`, (0.812, 0.027): The target of the captive ball. The two boards differ by 0.0074 (bare-top: 0.0903 beyond its controls, 13 controls held out over 0.1872, worst error 0.0061; top-e: 0.1838 beyond its controls, 37 controls held out over 0.368, worst error 0.0078).

## Lamps

A lamp is placed on the centre of its insert, the credit indicator 59 on its hole under the apron. Three outputs light two inserts each: 53 the spinner's insert and the 25,000 SHOT arrow, 83 and 99 a value of the Boop-Ball column and the insert PLAYFIELD SCORES DOUBLED or TRIPLED. The lamps 2 and 3 are two sockets side by side under the one insert SPECIAL, and both are placed on its centre. `lamp.gate-arrow` is the insert GATE OPEN, whose bulb hangs on no lamp output ([general illumination](general-illumination.md)).

## Contacts

- The roll-over buttons, the S-H-O-T targets, the spinner and the lanes are read at their holes and slots on the bare playfield. `switch.25-left` is the outer one of the two left lanes, `switch.25-right` the inner one, which has the gate.
- The drop targets are read on machine D and the top targets on machine B, since a bank and a row of targets hide their openings. The other machines agree within 0.0071.
- The left slingshot has a contact toward either end of its rubber; the kicking arm works in the slot between them.
- The rebound contact 1 is at the right triangle, which has no coil.

## Coils

The reset coil is placed on the middle of its bank, the saucer coil on the saucer, the slingshot coil on the slot of the kicking arm, the gate on the hole of its axle, the outhole kicker on its plate left of the outhole.

## The panel tilt is not placed

Under the playfield at the right front, beside the G.I. flasher board, hangs the panel tilt, one of the three contacts of switch 15. It lies outside the controls of all undersides, and no two of them gave a place that held the test for extrapolated positions. The definition therefore describes it in words only. The ball never touches it.

## Lighting sockets

`gi.1` to `gi.16` are the bulb holes that belong to no lamp output. The pictures of the undersides show sockets on the wires of the general illumination there. The 17th bulb of the string is in the thumper bumper.

## Open holes

The openings of the bare playfield that are neither inserts, slots nor screw holes were listed one by one: 21. 17 are places of this register. The other 4 are named with their part: an open hole at the front left, behind the apron; an open hole at the front left, under the apron; the passage for the wires of the outhole switch; an open hole at the front right, under the apron. So no lamp hole is left over.

## Defects of the table

Its playfield picture is redrawn. The lower flippers of the table stand 0.0158 and 0.0106 from the photographed pivots.
