# Strikes and Spares (Bally 1978) spatial audit

Coverage: **author_ready**. Author ready: every playfield device has a validated placement, from the photo register or from a table object that Figure V's callouts or a photograph confirms, and no authoring question is open.

The coordinate frame is the retained `Strikes and Spares (Bally 1978).vpx` (32assassin, version 1.1) at SHA-256 `d9e0bece0c5d10e3581c866a454b645d32b966e7030e563660b2952cb7fed559`, extracted with vpxtool git:v0.33.3 (791 files, 24,560,750 bytes, canonical manifest `e52757e69c3914fe47ef94a3e6bcc77dd8067f454f91dde973517e3d2463e5ce`). Its bounds are `left=0 top=0 right=952 bottom=1974`, so table coordinates are x/952 and y/1974 rounded to six places; measured coordinates carry three.

There are 121 placements: 121 validated. Every other device carries a controlled `not_applicable` record (29 cabinet_or_service, 32 dip_switch, 21 unused, 2 virtual).

## Lamp sockets measured on photographs

The table draws its inserts as lights without bulbs, which mark no socket, and the manual has no lamp drawing. The sockets were therefore measured on photographs. The frame is the table's own playfield picture: a rectified photograph of a real bare playfield, with every drilled hole and the printed number 1135-E, and the same board as IPDB image 25. The evidence for what sits below the wood is two photographs of other machines' wired undersides. Independent readers took the pixels without seeing any table or definition data. Each underside is fitted to the picture through parts visible from both sides, such as rollover slots, pin buttons, drilled lamp holes, board corners and the screw holes in the board's rim.

| Page | Photograph | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `pinside-underside-5` | Pinside gallery underside photo: another machine's wired underside, player's end at the left | 36 | 0.0199 | 0.0217 |
| `pinside-underside-8` | Pinside gallery underside photo IMG_3443.JPG: wired underside, square on, player's end at the top | 45 | 0.0165 | 0.0212 |
| `table-playfield` | Playfield.jpg of the retained table: a rectified photograph of a real bare playfield marked 1135-E, which the table draws edge to edge | the frame itself | - | - |

61 positions come from this register: 49 lamp sockets, the two rebound switches, both contacts of each slingshot, the panel tilt, the outhole and, as a check on the table's own points, the saucer, the left bumper and the two flipper shafts. Each is confirmed on another page, and the largest offset is 0.026 against a limit of 0.035 normalized; generation fails beyond it. The controls enclose every position a device uses except the outhole, which lies at the front edge of the wood. It is measured in the picture, so only its check below is an extrapolation, and it rests on Figure V as well: callouts 08 and SOL 01 confirm it, each on a fit without the other. The photographs also settle the table's swapped lights: the R and E sockets follow the printed letters, so l4 and l5 are on each other's inserts.

## Figure V check

The manual's Figure V numbers every playfield switch and solenoid. 36 of 36 checked placements agree with their own callout within 0.07 normalized under both fits of `tools/drawing_callouts.py`. The bottom bumper's cap bulb is checked against the same bumper's solenoid callout in the coil's place, 0.041 from it.

13 checked placements share their place with another checked part of the same assembly, or are themselves a control of the fit (the lane slots). Each was checked again on fits without the rest of its assembly: all agree, the largest offset being 0.0598.

Placements left out of this check, all confirmed by the photo register instead:

- `device.left-flipper.effect`: the boxed 14 beside each flipper is the K1 relay's number, not the flipper coil's.
- `device.left-thumper-bumper.effect`: without the other half of the assembly in the fits its callout lies just beyond the limit; the bumper's cut-out and its bracket on the underside confirm it instead.
- `device.right-flipper.effect`: the boxed 14 beside each flipper is the K1 relay's number, not the flipper coil's.
- `device.saucer-kicker.effect`: without the other half of the assembly in the fits its callout, drawn beside the hole, lies just beyond the limit; the hole itself and the kicker's bracket on the underside confirm it.
- `switch.left-slingshot.rear`: Figure V prints 37 once for the two parallel contacts; the front one is checked.
- `switch.left-thumper-bumper.sensor`: without the other half of the assembly in the fits its callout lies just beyond the limit; the bumper's cut-out and its bracket on the underside confirm it instead.
- `switch.right-slingshot.rear`: Figure V prints 36 once for the two parallel contacts; the front one is checked.
- `switch.saucer.sensor`: without the other half of the assembly in the fits its callout, drawn beside the hole, lies just beyond the limit; the hole itself and the kicker's bracket on the underside confirm it.

## General illumination

The playfield string `gi.general-illumination` has 26 bulbs. It is on whenever the machine is on; no driver and no PinMAME output switches it, so its binding is the controller profile's own identity for the string and not an output address. The back box and coin door strings have their own devices and no playfield position.

24 sockets are measured: 21 at their drilled holes in the playfield picture, and the three on the brackets of the S, A and E targets on the first underside photograph. Each is confirmed on an underside photograph. The controls enclose all of them. At the rim that rests on the screw holes drilled through the board, which show from both sides. A fit of the first underside without those holes already predicts each of them within 0.0115. The hole in the rear left corner lies in worn paint in the picture; the same fit puts the underside's hole 0.0039 from it. The offsets:

| Socket | x | y | Check offsets |
| --- | ---: | ---: | --- |
| `gi.a-target` | 0.84 | 0.472 | 0.0152 |
| `gi.e-target` | 0.831 | 0.571 | 0.013 |
| `gi.left-bumper-front` | 0.17 | 0.272 | 0.0039, 0.0036 |
| `gi.left-bumper-rear` | 0.2 | 0.177 | 0.0018, 0.0023 |
| `gi.left-edge-1` | 0.053 | 0.412 | 0.0056, 0.0022 |
| `gi.left-edge-2` | 0.06 | 0.464 | 0.003, 0.0037 |
| `gi.left-edge-3` | 0.065 | 0.592 | 0.0026 |
| `gi.left-slingshot-1` | 0.179 | 0.702 | 0.0091 |
| `gi.left-slingshot-2` | 0.223 | 0.747 | 0.009 |
| `gi.rear-left-1` | 0.182 | 0.036 | 0.0084 |
| `gi.rear-left-2` | 0.1 | 0.072 | 0.0123 |
| `gi.rear-right-1` | 0.817 | 0.036 | 0.0005 |
| `gi.rear-right-2` | 0.901 | 0.071 | 0.0037, 0.0129 |
| `gi.rear-right-3` | 0.79 | 0.124 | 0.0113 |
| `gi.right-bumper-side` | 0.675 | 0.204 | 0.0026 |
| `gi.right-edge-1` | 0.877 | 0.206 | 0.0009 |
| `gi.right-edge-2` | 0.875 | 0.301 | 0.0031 |
| `gi.right-slingshot-1` | 0.725 | 0.707 | 0.0098, 0.0217 |
| `gi.right-slingshot-2` | 0.683 | 0.751 | 0.0096 |
| `gi.s-target` | 0.848 | 0.375 | 0.0039 |
| `gi.top-lane-1` | 0.296 | 0.137 | 0.0014, 0.0037 |
| `gi.top-lane-2` | 0.402 | 0.137 | 0.0008, 0.0043 |
| `gi.top-lane-3` | 0.501 | 0.137 | 0.0053, 0.0023 |
| `gi.top-lane-4` | 0.607 | 0.137 | 0.0008 |

The bulbs of the two upper thumper bumper caps sit inside the bumpers, at their centres. The coils hide their sockets from below, but two photographs of a powered game show both "100" caps glowing from inside while the bottom bumper's cap, the only one with a controlled lamp (42), is dark. So both upper caps carry a bulb on the unswitched illumination. The photographs are the sources photo.strikes-and-spares.lit-playfield-pinside-49 and photo.strikes-and-spares.lit-playfield-pinside-51. The bulbs are `gi.left-bumper-cap` (0.283, 0.237) and `gi.right-bumper-cap` (0.614, 0.240).

The inventory is closed from the wood's side. A reader listed every hole of lamp size or larger in the playfield picture, 34 in all. 21 are illumination sockets; the others are the kick-out hole, the slingshot and rebound switches, the flipper shafts, the credit window lamp, the spinner's switch blade and two holes in the front apron wood. No hole is left over. The underside photograph was read again for sockets by another reader, whose only other entries are the bulbs of the credit window and of lamps 21, 37, 53 and 58. The sockets of the S, A and E targets stand in the targets' own cut-outs; the P and R targets carry none on either machine.

## Projections

- `switch.outhole`, `device.outhole-kicker`: one assembly: the switch and the kicker share the outhole opening in the apron wood.
- `device.left-slingshot`, `device.right-slingshot`: hidden coil projected onto the centre of the table's slingshot wall.
- `switch.right-slingshot`, `switch.left-slingshot`: two parallel contacts on one address, one placement per contact at its hole through the wood.
- `switch.saucer`, `device.saucer-kicker`, `device.left-thumper-bumper`, `device.right-thumper-bumper`, `device.bottom-thumper-bumper`, `switch.left-thumper-bumper`, `switch.right-thumper-bumper`, `switch.bottom-thumper-bumper`: coil and switch of one assembly at that assembly's centre.
- `gi.general-illumination`: the bulb of each upper thumper bumper placed at the bumper's centre, which its cap holds; every other socket is placed where it was measured.

## Excluded objects

- The insert lights l1-l60 are overlays with no bulb and mark no socket; the photo register does not use them. Lights l4 and l5 lie on each other's inserts.
- L59 is a bulb light with no bulb model; the drilled hole is used.
- GI_1-GI_36, GI_Bumper_1, GI_Bumper_2 and the GI_LaneGuide lights are general illumination, whose sockets are measured on the photographs instead. GI_31-GI_34, on the right wall, mark no socket: the real ones there sit on the S, A and E target brackets. The table has no light for the socket beside the right bumper.
- RubberTemp1 and RubberTemp3 are the rubbers beside the rebound switches 13 and 14, not the switches.
- Drain and BallRelease are the table's own ball-handling helpers.
