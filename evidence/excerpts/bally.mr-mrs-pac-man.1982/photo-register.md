# Mr. & Mrs. Pac-Man playfield positions from photographs

The retained table's playfield picture covers the whole table (952 × 1974 units). A pixel of its 1024 × 2048 divided by that size is a table coordinate. Ten photographs of five machines are fitted to it, each by one homography, on the centres of inserts, holes and flipper pivots. The reads, controls and checks are in `tools/seeds/bally/mr-mrs-pac-man-1982-photo-register.json`; `tools/playfield_register.py` evaluates them.

| Page | File | What it shows | Controls | Largest residual | Largest leave-one-out miss |
| --- | --- | --- | ---: | ---: | ---: |
| table-picture | `extracted/images/Playfield.png` | Artwork, inserts, slots and holes of the playfield | frame |  |  |
| bare-underside-a | `photographs/pinside-3718236-2680f13931a7.jpg` | The bare underside of machine A with all inserts, holes and slots | 64 | 0.0126 | 0.0138 |
| bare-top-b | `photographs/pinside-7328685-64787d235aca.jpg` | The bare playfield of machine B from above | 66 | 0.012 | 0.0135 |
| bare-top-c | `photographs/pinside-142235-440700319a5b.jpg` | The bare playfield of machine C from above | 63 | 0.0116 | 0.0126 |
| harness-underside | `photographs/pinside-3718180-3173a7cf2404.jpg` | The underside of machine A with its harness | 24 | 0.0099 | 0.0122 |
| complete-top | `photographs/pinside-1416946-0b394385f4ae.jpg` | The assembled playfield of machine D from above | 28 | 0.0055 | 0.0088 |
| complete-top-2 | `photographs/pinside-1411714-6222d86279b2.jpg` | The same playfield from above, another picture | 20 | 0.0047 | 0.0059 |
| right-targets | `photographs/pinside-3456356-1dfe8a3ed22f.jpg` | The right targets of machine E from above | 10 | 0.0043 | 0.0096 |
| left-targets | `photographs/pinside-3456356-d8af7480fde7.jpg` | The left targets of machine E from above | 9 | 0.004 | 0.0098 |
| rear-targets | `photographs/pinside-3456356-66c1fa2544d2.jpg` | The top drop targets of machine E from above | 10 | 0.0089 | 0.0153 |
| wired-underside | `photographs/pinside-1412260-37c5b510878f.jpg` | The wired underside of machine D | 26 | 0.0131 | 0.0164 |

The register holds 133 positions. Each is read on one picture and confirmed on at least one other picture or table object within 0.02 normalized. The largest check offset is 0.0167. The fit that measures or checks a position leaves out the controls within 0.02 of it. Every definition place is the measurement itself, not the table's object.

## Outside the controls

33 positions lie outside the controls of every photograph that could enclose them. For each, photographs of two boards were fitted without the controls nearest to it, to a distance larger than its own, and the worst error of the left-out controls is given:

- `coil.left-slingshot`, (0.207, 0.72): The opening of the left slingshot's kicking arm. The two boards differ by 0.004 (bare-underside-a: 0.0181 beyond its controls, 2 controls held out over 0.1093, worst error 0.0028; bare-top-c: 0.0212 beyond its controls, 2 controls held out over 0.1131, worst error 0.0061).
- `flipper.lower-left`, (0.296, 0.841): The pivot of the left flipper. The two boards differ by 0.0039 (bare-underside-a: 0.0944 beyond its controls, 20 controls held out over 0.1976, worst error 0.0142; bare-top-c: 0.0975 beyond its controls, 19 controls held out over 0.1976, worst error 0.0162).
- `flipper.lower-right`, (0.628, 0.843): The pivot of the right flipper at the front. The two boards differ by 0.0017 (bare-underside-a: 0.0622 beyond its controls, 2 controls held out over 0.1376, worst error 0.0065; bare-top-c: 0.0637 beyond its controls, 2 controls held out over 0.168, worst error 0.0082).
- `gate.axle`, (0.107, 0.77): The axle hole of the gate in the left outlane. The two boards differ by 0.0055 (bare-underside-a: 0.1292 beyond its controls, 11 controls held out over 0.2743, worst error 0.0044; bare-top-c: 0.1302 beyond its controls, 26 controls held out over 0.2666, worst error 0.0063).
- `gi.1`, (0.847, 0.114): A bulb behind the right saucer. The two boards differ by 0.0038 (bare-underside-a: 0.0578 beyond its controls, 2 controls held out over 0.1389, worst error 0.0074; bare-top-c: 0.0492 beyond its controls, 3 controls held out over 0.1549, worst error 0.0068).
- `gi.18`, (0.93, 0.045): The bulb in the right rear corner. The two boards differ by 0.0031 (bare-underside-a: 0.1607 beyond its controls, 10 controls held out over 0.333, worst error 0.0116; bare-top-c: 0.1488 beyond its controls, 9 controls held out over 0.3251, worst error 0.0117).
- `gi.19`, (0.079, 0.58): The bulb at the left spinner. The two boards differ by 0.0017 (bare-underside-a: 0.0658 beyond its controls, 7 controls held out over 0.2678, worst error 0.004; bare-top-c: 0.0667 beyond its controls, 7 controls held out over 0.1808, worst error 0.0066).
- `gi.2`, (0.874, 0.157): The bulb at the right of the right saucer. The two boards differ by 0.004 (bare-underside-a: 0.0685 beyond its controls, 2 controls held out over 0.1389, worst error 0.0074; bare-top-c: 0.0638 beyond its controls, 3 controls held out over 0.1549, worst error 0.0068).
- `gi.21`, (0.836, 0.662): The insert at the right side that the general illumination lights. The two boards differ by 0.0028 (bare-underside-a: 0.1002 beyond its controls, 16 controls held out over 0.2142, worst error 0.0152; bare-top-c: 0.1276 beyond its controls, 11 controls held out over 0.2643, worst error 0.0125).
- `gi.22`, (0.198, 0.81): The bulb behind the left flipper. The two boards differ by 0.0033 (bare-underside-a: 0.0715 beyond its controls, 9 controls held out over 0.1649, worst error 0.0047; bare-top-c: 0.0729 beyond its controls, 8 controls held out over 0.1649, worst error 0.0074).
- `gi.23`, (0.703, 0.823): The bulb behind the right flipper. The two boards differ by 0.003 (bare-underside-a: 0.0357 beyond its controls, 2 controls held out over 0.1272, worst error 0.0116; bare-top-c: 0.0357 beyond its controls, 2 controls held out over 0.168, worst error 0.0128).
- `gi.24`, (0.86, 0.809): The bulb at the right front. The two boards differ by 0.0058 (bare-underside-a: 0.127 beyond its controls, 20 controls held out over 0.2551, worst error 0.0146; bare-top-c: 0.127 beyond its controls, 16 controls held out over 0.2551, worst error 0.0166).
- `gi.7`, (0.273, 0.131): A bulb left of the left saucer. The two boards differ by 0.0024 (bare-underside-a: 0.019 beyond its controls, 2 controls held out over 0.0731, worst error 0.0027; bare-top-c: 0 beyond its controls, largest leave-one-out error 0.0126).
- `gi.8`, (0.198, 0.159): The bulb behind the left lane arrows. The two boards differ by 0.0021 (bare-underside-a: 0.0134 beyond its controls, 2 controls held out over 0.0731, worst error 0.0027; bare-top-c: 0 beyond its controls, largest leave-one-out error 0.0126).
- `lamp.10-left`, (0.089, 0.206): The left extra ball insert. The two boards differ by 0.0009 (bare-underside-a: 0.0422 beyond its controls, 3 controls held out over 0.0913, worst error 0.0031; bare-top-c: 0.0278 beyond its controls, 2 controls held out over 0.1123, worst error 0.0029).
- `lamp.10-right`, (0.837, 0.31): The right extra ball insert. The two boards differ by 0.0037 (bare-underside-a: 0.0028 beyond its controls, 2 controls held out over 0.0221, worst error 0.0078; bare-top-c: 0.007 beyond its controls, 2 controls held out over 0.164, worst error 0.0031).
- `lamp.42-right`, (0.829, 0.233): The maze arrow of the right saucer. The two boards differ by 0.0052 (bare-underside-a: 0.0187 beyond its controls, 2 controls held out over 0.1594, worst error 0.0079; bare-top-c: 0.0103 beyond its controls, 2 controls held out over 0.0403, worst error 0.0054).
- `lamp.43`, (0.462, 0.861): Same player shoots again. The two boards differ by 0.003 (bare-underside-a: 0.0283 beyond its controls, 2 controls held out over 0.1584, worst error 0.013; bare-top-c: 0.0303 beyond its controls, 2 controls held out over 0.1584, worst error 0.0145).
- `lamp.58`, (0.152, 0.591): The gate arrow. The two boards differ by 0.0014 (bare-underside-a: 0.0241 beyond its controls, 2 controls held out over 0.1093, worst error 0.0028; bare-top-c: 0.0241 beyond its controls, 2 controls held out over 0.1194, worst error 0.0058).
- `lamp.59`, (0.182, 0.89): The credit indicator's hole, under the apron. The two boards differ by 0.0045 (bare-underside-a: 0.126 beyond its controls, 11 controls held out over 0.2743, worst error 0.0044; bare-top-c: 0.1276 beyond its controls, 25 controls held out over 0.2558, worst error 0.0064).
- `lamp.9-left`, (0.09, 0.407): The left 10,000 arrow. The two boards differ by 0.0025 (bare-underside-a: 0.0133 beyond its controls, 2 controls held out over 0.0467, worst error 0.0029; bare-top-c: 0.0132 beyond its controls, 2 controls held out over 0.0467, worst error 0.0046).
- `outhole`, (0.476, 0.97): The opening of the outhole. The two boards differ by 0.0014 (bare-underside-a: 0.1096 beyond its controls, 17 controls held out over 0.2291, worst error 0.0165; bare-top-c: 0.1103 beyond its controls, 17 controls held out over 0.2291, worst error 0.0179).
- `saucer.left`, (0.273, 0.077): The left saucer. The two boards differ by 0.0003 (bare-underside-a: 0.0706 beyond its controls, 8 controls held out over 0.2019, worst error 0.0052; bare-top-c: 0.0057 beyond its controls, 2 controls held out over 0.0781, worst error 0.0032).
- `slot.outhole-kicker`, (0.253, 0.961): The slot of the outhole kicker's arm. The two boards differ by 0.0039 (bare-underside-a: 0.1298 beyond its controls, 20 controls held out over 0.2743, worst error 0.0136; bare-top-c: 0.1336 beyond its controls, 19 controls held out over 0.2743, worst error 0.0163).
- `switch.12-left`, (0.128, 0.693): The slot of the left return lane. The two boards differ by 0.003 (bare-underside-a: 0.0725 beyond its controls, 9 controls held out over 0.1649, worst error 0.0047; bare-top-c: 0.0747 beyond its controls, 8 controls held out over 0.1649, worst error 0.0074).
- `switch.12-right`, (0.855, 0.726): The slot of the right outlane. The two boards differ by 0.0042 (bare-underside-a: 0.0608 beyond its controls, 2 controls held out over 0.1272, worst error 0.0116; bare-top-c: 0.0608 beyond its controls, 2 controls held out over 0.168, worst error 0.0128).
- `switch.13`, (0.785, 0.725): The slot of the right return lane. The two boards differ by 0.003 (bare-underside-a: 0.0139 beyond its controls, 2 controls held out over 0.1272, worst error 0.0116; bare-top-c: 0.0139 beyond its controls, 2 controls held out over 0.168, worst error 0.0128).
- `switch.14`, (0.071, 0.693): The slot of the left outlane. The two boards differ by 0.0034 (bare-underside-a: 0.1218 beyond its controls, 11 controls held out over 0.2743, worst error 0.0044; bare-top-c: 0.1236 beyond its controls, 23 controls held out over 0.2516, worst error 0.0069).
- `switch.15`, (0.726, 0.913): The middle between the two screws of the panel tilt's bracket, on the underside. The two boards differ by 0.0034 (bare-underside-a: 0.1189 beyond its controls, 19 controls held out over 0.2537, worst error 0.0145; wired-underside: 0.1563 beyond its controls, 13 controls held out over 0.333, worst error 0.0191).
- `switch.19-front`, (0.218, 0.75): The front contact of the left slingshot. The two boards differ by 0.0033 (bare-underside-a: 0.0241 beyond its controls, 2 controls held out over 0.1093, worst error 0.0028; bare-top-c: 0.0246 beyond its controls, 2 controls held out over 0.1131, worst error 0.0061).
- `switch.19-rear`, (0.196, 0.694): The rear contact of the left slingshot. The two boards differ by 0.0037 (bare-underside-a: 0.0141 beyond its controls, 2 controls held out over 0.1093, worst error 0.0028; bare-top-c: 0.0175 beyond its controls, 2 controls held out over 0.1131, worst error 0.0061).
- `switch.30-left`, (0.058, 0.547): The left spinner. The two boards differ by 0.0012 (bare-underside-a: 0.0754 beyond its controls, 7 controls held out over 0.2678, worst error 0.004; bare-top-c: 0.0764 beyond its controls, 7 controls held out over 0.1808, worst error 0.0066).
- `switch.30-right`, (0.889, 0.544): The right spinner. The two boards differ by 0.0058 (bare-underside-a: 0.0504 beyond its controls, 7 controls held out over 0.164, worst error 0.0142; bare-top-c: 0.0521 beyond its controls, 2 controls held out over 0.1389, worst error 0.0041).

## Lamps

A lamp is placed on the centre of its insert, the credit indicator 59 on its hole under the apron. Seven outputs light two inserts each, one at the left and one at the right: 8, 9, 10, 25, 41, 42 and 57. Each of them has two places. The maze has 25 inserts, `maze.1` to `maze.25`, for 50 lamps; its board is described in [the maze](maze.md).

## Contacts

- The drop targets and the back targets are read on the complete playfield of machine D and on the pictures of machine E, since a bank hides its targets on a bare board. The two machines agree within 0.0115. The table's target objects stand 0.0005 to 0.0167 away from them.
- Each slingshot has a contact toward either end of its rubber; the kicking arm works in the opening between them.
- The rebounds 29 and the spinners 30 are read at the slots of their contacts.
- The panel tilt hangs on two screws on the underside at the right front. The holes of the screws are read on machine A, the bracket on machine D. The table does not model it.

## Coils

The reset coils are placed on the middle of the opening of their bank, the saucer coils on their saucer, the slingshot coils on the openings of their kicking arms, the gate on its axle.

## Lighting sockets

`gi.1` to `gi.24` are the bulb holes that belong to no lamp output. The pictures of the undersides with harness show sockets on the wires of the general illumination there. Three more bulbs of the string stand at positions of other parts: under the roll-over button 21 and in the two thumper bumpers.

## Open holes

The openings of the bare underside that are neither lane slots nor screw holes were listed one by one: 119. 115 are places of this register. The other 4 are named with their part: round hole under the apron, between the slot of the outhole kicker and the outhole; no harness picture shows a socket there; plugged bore on the right, in front of the right targets; plugged bore on the left, in front of the left targets; round hole at the front right that passes wires. So no lamp hole is left over.

## Defects of the table

Its playfield picture is redrawn: it is right for the inserts but compressed at the apron. The light `L59` stands 0.0212 from the hole of the credit indicator, `L28` 0.0157 from its insert, and the lane triggers `sw12` and `sw14` 0.0205 and 0.0204 behind their slots.
