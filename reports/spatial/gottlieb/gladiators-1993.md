# Gladiators (Gottlieb, 1993) spatial review

Status: observed. The machine record stays `partial` at `machines/partial/gottlieb/gladiators-1993.json`; its spatial dimension stays open because of the 7 spatial blockers below.

The geometry source is the retained `Gladiators (Premier 1993) v1.1.1 VR.vpx`, a VR edit of Kiwi's VPX v1.1.1, SHA-256 `b2925083424e053ebf9149657301b4358ef5448008ba41f3fd7e747c1d126ef9`. Its embedded script (SHA-256 `0c8c67f2e39b62597bc4b067fd9b1fb092a402deba8e673067b877d718f2380f`) binds every controller address exactly as the pinned known-working v1.1.1 script does. Bounds are `left=0 top=0 right=952 bottom=2162`; every coordinate is x/952 and y/2162, rounded to at most six places. `evidence/excerpts/gottlieb.gladiators.1993/vpx-table-objects.md` lists each placed object, its coordinate and the script lines that bind it, and the curator's `verify_retained_table` re-derives every coordinate from the retained extraction and OBJ export.

## Evidence decisions

- A placement is the table object the script binds to the address: a trigger, target, spinner, gate, kicker, bumper or slingshot wall for a switch, the `l<n>` light `UpdateLamps` fades for each lamp, the light under each flasher dome, the object a coil moves or kicks from, and each G.I. bulb light `GIRelay` switches.
- Primitives whose stored position is not the part's centre (the kicking targets, the catapult ramp and the billboard LED bulbs) are placed at the centre of their world-space mesh from `vpxtool export obj --units vpu`.
- Sensors and coils with no table object of their own are documented projections onto their own mechanism's object.
- Backbox and cabinet devices take controlled `not_applicable` records: the six lightbox lamps, the four backglass flashers 8, 9, 22 and 24 (whose bulbs photographs show on the lightbox insert panel), the credit-button lamp, the lightbox and game-over relays, the shaker motor, the knocker, the coin meter, the cabinet and flipper-button switches, the test inputs and the DMD.
- 97 placements are validated against the machine's own printed SWITCH LOCATIONS card. A reader without table data read its inserts, domes and switch parts; each placement lies within 0.02 normalized of its own drawn part, with every insert measured by a fit on all the others (largest offset 0.0149). The card shows where an insert is, not which lamp lights it; that comes from the ROM's names and the script.
- 33 more are measured on photographs of real boards and machines by `tools/gladiators_register.py`. Each photograph is fitted to inserts and holes of the table's drilled playfield picture; a stripped real board fits that picture within 0.0033. Three billboard lamps, two spot targets and the three drop targets stand above the board and are located by cameras fitted to photographs of four machines. The sections below give the figures.
- The outhole switch 23 and the trough switch 33 moved most, to the blades that undersides show beside their printed numbers.

## Measured on flat photographs

| Placement | x, y | Checks | Largest offset | Controls |
| --- | --- | --- | --- | --- |
| `device.tilt-relay-t.emitter.1` | 0.161, 0.779 | 3 | 0.0101 | enclosed |
| `device.tilt-relay-t.emitter.2` | 0.726, 0.785 | 2 | 0.006 | enclosed |
| `device.tilt-relay-t.emitter.3` | 0.22, 0.738 | 2 | 0.0175 | enclosed |
| `device.tilt-relay-t.emitter.4` | 0.69, 0.738 | 1 | 0.003 | enclosed |
| `device.tilt-relay-t.emitter.5` | 0.052, 0.566 | 3 | 0.0117 | beyond: underside-ll: 0.0637 beyond its controls, 2 controls held out over 0.156, worst error 0.0119; board-gr: 0.0546 beyond its controls, 3 controls held out over 0.1185, worst error 0.004; the two differ by 0.0053 |
| `device.tilt-relay-t.emitter.6` | 0.077, 0.489 | 2 | 0.0032 | enclosed |
| `device.tilt-relay-t.emitter.7` | 0.8, 0.464 | 5 | 0.0084 | enclosed |
| `device.tilt-relay-t.emitter.8` | 0.563, 0.437 | 3 | 0.0106 | enclosed |
| `device.tilt-relay-t.emitter.9` | 0.865, 0.377 | 4 | 0.0108 | beyond: underside-qr: 0.0921 beyond its controls, 4 controls held out over 0.1873, worst error 0.0077; board-gr: 0.0068 beyond its controls, 2 controls held out over 0.0565, worst error 0.002; the two differ by 0.0067 |
| `device.tilt-relay-t.emitter.10` | 0.703, 0.378 | 3 | 0.0153 | enclosed |
| `device.tilt-relay-t.emitter.11` | 0.166, 0.296 | 3 | 0.0119 | enclosed |
| `device.tilt-relay-t.emitter.12` | 0.795, 0.288 | 3 | 0.0166 | enclosed |
| `device.tilt-relay-t.emitter.13` | 0.657, 0.234 | 2 | 0.0052 | beyond: underside-qr: 0.0697 beyond its controls, 4 controls held out over 0.1873, worst error 0.0077; underside-ce: 0.0716 beyond its controls, 2 controls held out over 0.273, worst error 0.0089; the two differ by 0.0007 |
| `device.tilt-relay-t.emitter.16` | 0.807, 0.144 | 2 | 0.0063 | enclosed |
| `lamp.matrix-27.emitter` | 0.419, 0.65 | 4 | 0.0105 | enclosed |
| `lamp.matrix-37.emitter` | 0.488, 0.65 | 4 | 0.0125 | enclosed |
| `lamp.matrix-30.emitter` | 0.942, 0.646 | 4 | 0.0115 | beyond: underside-qr: 0.0247 beyond its controls, 2 controls held out over 0.181, worst error 0.0044; underside-ll: 0.1839 beyond its controls, 5 controls held out over 0.4115, worst error 0.0162; the two differ by 0.0039 |
| `lamp.matrix-31.emitter` | 0.942, 0.603 | 3 | 0.0025 | beyond: underside-wm: 0.13 beyond its controls, 5 controls held out over 0.3857, worst error 0.0091; underside-gl: 0.128 beyond its controls, 8 controls held out over 0.2777, worst error 0.0058; the two differ by 0.0033 |
| `lamp.matrix-32.emitter` | 0.942, 0.56 | 2 | 0.0046 | beyond: underside-qr: 0.0357 beyond its controls, 2 controls held out over 0.0766, worst error 0.0045; underside-dz-rear: 0.0196 beyond its controls, 2 controls held out over 0.1853, worst error 0.0156; the two differ by 0.0051 |
| `device.spinner-flasher.emitter` | 0.854, 0.431 | 3 | 0.0052 | beyond: board-gr: 0.0356 beyond its controls, 5 controls held out over 0.0792, worst error 0.0028; underside-wm: 0.019 beyond its controls, 2 controls held out over 0.1234, worst error 0.0042; the two differ by 0.0039 |
| `switch.matrix-32.sensor` | 0.784, 0.539 | 1 | 0.008 | enclosed |
| `switch.matrix-23.sensor` | 0.517, 0.928 | 3 | 0.0074 | enclosed |
| `switch.matrix-33.sensor` | 0.765, 0.873 | 2 | 0.0111 | beyond: underside-ce: 0.1226 beyond its controls, 4 controls held out over 0.3799, worst error 0.0152; underside-qr: 0 beyond its controls, largest leave-one-out error 0.0081; the two differ by 0.0048 |

## Located above the board

| Placement | x, y | Height | Photographs | Reads agree within | Moves with lens and reads |
| --- | --- | --- | --- | --- | --- |
| `lamp.matrix-95.emitter` | 0.102, 0.375 | 181 | 4 | 8.8 px | 0.009 |
| `lamp.matrix-96.emitter` | 0.141, 0.363 | 181 | 4 | 8.9 px | 0.009 |
| `lamp.matrix-97.emitter` | 0.178, 0.354 | 161 | 4 | 6.5 px | 0.008 |
| `switch.matrix-15.sensor` | 0.485, 0.455 | 30 | 2 | 1.4 px | 0.009 |
| `switch.matrix-25.sensor` | 0.545, 0.461 | 27 | 2 | 2.0 px | 0.009 |
| `switch.matrix-35.sensor` | 0.604, 0.468 | 27 | 2 | 1.1 px | 0.009 |
| `switch.matrix-95.sensor` | 0.091, 0.511 | 24 | 4 | 5.4 px | 0.004 |
| `switch.matrix-104.sensor` | 0.063, 0.522 | 25 | 4 | 5.8 px | 0.005 |

The dome of flasher 14, which the switch card confirms, checks the cameras: they put it 0.002 from its place. The two coils that act on a measured part, the right upkicker 12 and the 3-bank reset 10, take that part's place.

## Explicit projections

- Switch 30: Projected onto the catapult ramp (Primitive RMotor, world mesh centre), the moving rail the script turns about its top end and whose home step writes this switch (.AddSw 30, 0, 0); the sensor has no object of its own.
- Solenoid 4: Projected onto the left kicking target it drives (the script's KickingT primitive, which it swings on the target's hit); the coil has no object of its own.
- Solenoid 5: Projected onto the right kicking target it drives (the script's KickingT primitive, which it swings on the target's hit); the coil has no object of its own.
- Solenoid 6: Projected onto the left hole the script ejects from; the coil has no object of its own.
- Solenoid 7: Projected onto the top hole the script ejects from; the coil has no object of its own.
- Solenoid 10: Projected onto the bank's middle drop target; the reset coil sits below the bank and has no object of its own.
- Solenoid 11: Projected onto the center upkicker the script lifts the ball from; the coil has no object of its own.
- Solenoid 12: Projected onto the right upkicker the script ejects from; the coil has no object of its own.
- Solenoid 23: Projected onto the catapult ramp its motor turns; the relay and motor have no object of their own.
- Solenoid 28: Projected onto the trough exit the script releases balls from; the coil has no object of its own.
- Solenoid 29: Projected onto the outhole kicker the script receives drained balls on; the coil has no object of its own.

## Counts

- Placements: 153 (observed 23, validated 130)
- Located input addresses: 30
- Located output bindings: 105
- Inputs with an omitted spatial key: 0
- Outputs with an omitted spatial key: 3
- Inputs with a controlled `cabinet_or_service` record: 14
- Inputs with a controlled `unused` record: 63
- Inputs with a controlled `virtual` record: 1
- Outputs with a controlled `cabinet_or_service` record: 16
- Outputs with a controlled `unused` record: 4
- Outputs with a controlled `virtual` record: 4

## Excluded table objects

- Bulb<n>a Light doubles of the G.I. bulbs, and Bulb8T15, Bulb8T25 and Bulb8T35 beside the drop targets: Bulb1-Bulb19, the members with a bulb mesh, are the placements
- giB1-giB3 and LR1-LR3 Light objects, which model no bulb
- Flasher sprites: fgit, the f<n> lamp and flasher overlays, and f19-f21; a sprite is a render helper, not a socket
- The l197a companion light the script fades with l197, and the LEDR primitives of the apron LEDs, which sit at their l<n> lights
- VR room, cabinet and backbox objects

## Blockers

- Right Horseshoe opto 81: the switch card prints its number near the left ramp's exit without drawing a sensor, and the left ramp or the rear sign hides that part of the loop in every photograph found. A photograph of the rear left corner with the left ramp off, or the manual's parts pages, would settle it.
- Left Horseshoe opto 80 and Left Ramp #1 opto 90: the card draws one bracket with two sensor boxes and one pair of screws at the left ramp's turn, and prints both numbers there. It does not show which sensor is which, so the table's positions stay observed. The same photograph would settle them.
- Switches 10, 11, 21, 30, 91, 100 and 101 and the coils that share the two rear pop bumpers and the top hole: the card prints the number without a part it clearly names. Every underside photographed squarely stops short of the rear end or has the harness over it. Two oblique ones show the bumper coils, which hang far below the board, and a camera fitted to them moves by more than .02 with its lens. Photographs show the catapult's home switch (30) at the rear of the catapult, not at the ramp's centre where it is projected. A square photograph of the rear end of the underside, with the board out of the cabinet, would settle them.
- Lamp 94, the left billboard's first lamp: four photographs show it beside lamps 95-97 and the cameras put it at (.072, .387), but nothing that could check them there stands further left. A photograph of the sign from above, or its bracket's holes on a bare board, would settle it.
- Tilt relay 31 (playfield G.I.), bulbs 14, 15, 17, 18 and 19: one photograph alone shows a socket at 14, beyond its controls, and the others lie at the rear end that no square photograph reaches. A photographed pop bumper holds a bulb and the rear light strip ten small sockets that the table lacks, and no source names their circuit.
- Lightstrip flashers 19-21: the photographed strip has three flash sockets, but not where the strip's ends sit or which socket is #1.
- Plunger gate 13, ramp motor relay 23, ball release 28 and outhole kicker 29 are projected onto the parts they move. One photograph shows the two trough coils, at about (.85, .94) and (.60, .95). A second machine's trough from below would settle those two.

## Promotion decision

Every controller address is enumerated with a semantic disposition taken from the ROM's own service tests, the mechanisms are covered, and polarity is settled for every switch by the read path, the ROM's Switch Matrix Test and the known-working script. Promotion to `author_ready` is refused because the placements named above still rest on one community table's geometry and the light strip is unplaced, so `coverage.missing` is `["spatial_placement"]`. The instruction manual's location drawings, or square photographs of the rear of the playfield from above with the ramps off and from below, would close the gap.
