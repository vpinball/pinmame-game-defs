# Genesis (Gottlieb 1986) spatial audit

23 switches, 23 lamps and 7 coils have one placement each, except `flasher.left-ramp-flashers` with 2 and `flasher.right-ramp-flashers` with 2 and `lamp.left-outlane-50k-and-right-kicker-10k` with 2 and `lamp.right-outlane-50k-and-left-kicker-10k` with 2 and `switch.return-inlanes` with 2 and `switch.slingshots` with 2, 59 in all, and every one is `validated`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, a scan of a bare board that the table draws edge to edge, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.015 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

The holes, slots and inserts of the playfield picture were outlined on it, and every photograph was read from enlarged crops under running numbers in shuffled order. The reader was told what feature to mark and was shown neither positions nor other reads. Eleven controls near the edges of the board (`artwork ...`) were not read by eye: they are points of the printed artwork matched between a photograph and the picture.

A reader marked the outlined parts of the playfield picture as well, in the same way; the largest difference is 0.0067 of the board. Features that a photograph shows more than 0.006 from their place on the picture were left out of its controls: the right lane slot on `bare-top-a` (0.007), insert 25 on `top-b` (0.0105), the general illumination hole at the right side on `underside-b` (0.0086), and inserts 19 and 22 on `underside-c` (0.0077 and 0.0088). Their places still agree within the limit.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `bare-top-a` | Pinside picture 5773385-01: board A from above, with its plastics and ramps off | 69 | 0.0056 | 0.0058 |
| `playfield-picture` | GenisisPF.png, the table's playfield picture: a scan of a bare board | frame | - | - |
| `top-b` | Pinside picture 3640491-01: board B from above, its lower half | 33 | 0.0055 | 0.0067 |
| `top-b-front` | Pinside picture 3640491-05: the front half of board B from above, its apron off and its release coil out | 24 | 0.0051 | 0.0075 |
| `underside-b` | Pinside picture 3640491-08: board B from below | 28 | 0.006 | 0.0084 |
| `underside-c` | Pinside picture ad108763-4469b59b2fb6: board C from below | 20 | 0.0044 | 0.0056 |

## Projections

- `lamp.extra-ball.l2`: the insert; its bulb stands in a socket below it.
- `lamp.shoot-again.l3`: the insert; its bulb stands in a socket below it.
- `lamp.vari-target-10k.l5`: the insert; its bulb stands in a socket below it.
- `lamp.vari-target-20k.l6`: the insert; its bulb stands in a socket below it.
- `lamp.vari-target-30k.l7`: the insert; its bulb stands in a socket below it.
- `lamp.vari-target-40k.l8`: the insert; its bulb stands in a socket below it.
- `lamp.drop-target-1.l9`: the insert; its bulb stands in a socket below it.
- `lamp.drop-target-2.l10`: the insert; its bulb stands in a socket below it.
- `lamp.drop-target-3.l11`: the insert; its bulb stands in a socket below it.
- `coil.ball-release.ballrelease`: the cut-out at the shooter end of the trough, where the coil's lever pushes the ball out.
- `lamp.spot-letter.l19`: the insert; its bulb stands in a socket below it.
- `lamp.arms-letter.l20`: the insert; its bulb stands in a socket below it.
- `lamp.legs-letter.l21`: the insert; its bulb stands in a socket below it.
- `lamp.left-brain-letter.l22`: the insert; its bulb stands in a socket below it.
- `lamp.right-brain-letter.l23`: the insert; its bulb stands in a socket below it.
- `lamp.lifeforce-generator.l24`: the insert; its bulb stands in a socket below it.
- `lamp.top-lane-a.l25`: the insert; its bulb stands in a socket below it.
- `lamp.top-lane-b.l26`: the insert; its bulb stands in a socket below it.
- `lamp.top-lane-c.l27`: the insert; its bulb stands in a socket below it.
- `lamp.left-special.l45`: the insert; its bulb stands in a socket below it.
- `lamp.right-special.l46`: the insert; its bulb stands in a socket below it.
- `lamp.right-outlane-50k-and-left-kicker-10k.l47`: the insert at the outside lane and the one in front of the kicking target; a bulb stands below each.
- `lamp.right-outlane-50k-and-left-kicker-10k.l47b`: the insert at the outside lane and the one in front of the kicking target; a bulb stands below each.
- `lamp.left-outlane-50k-and-right-kicker-10k.l51`: the insert at the outside lane and the one in front of the kicking target; a bulb stands below each.
- `lamp.left-outlane-50k-and-right-kicker-10k.l51b`: the insert at the outside lane and the one in front of the kicking target; a bulb stands below each.
- `coil.vari-target-reset.varitarget`: the front end of the vari-target's slot, where the coil lets the target return to; the coil is on the assembly below the board.
- `coil.legs-lock-kicker.legslock`: the hole that the coil empties.
- `flasher.left-ramp-flashers.fl2`: the two holes in the board under the ramp, the rear one first, in which its bulbs stand.
- `flasher.left-ramp-flashers.fl3`: the two holes in the board under the ramp, the rear one first, in which its bulbs stand.
- `coil.arms-lock-kicker.armslock`: the hole that the coil empties.
- `coil.drop-target-bank-reset.dt-mean`: the middle one of the three drop targets, which the coil below the board raises at once.
- `flasher.right-ramp-flashers.fr2`: the two holes in the board under the ramp, the rear one first, in which its bulbs stand.
- `flasher.right-ramp-flashers.fr3`: the two holes in the board under the ramp, the rear one first, in which its bulbs stand.
- `coil.outhole-kicker.drain`: the slot of the outhole, where the coil's arm strikes the ball.
- `switch.vari-target-1.varitarget1`: the front end of the slot in which the vari-target travels, where the target rests; the four contacts are on the assembly below the board.
- `switch.drop-target-1.dt1`: the drop target in its slot; the contact that reads it is on the bank below the board.
- `switch.top-lane-a.toplane1`: the slot of the rollover's wire.
- `switch.arms-lock.armslock`: the hole in which the ball comes to rest.
- `switch.return-inlanes.left-inlane`: the slot of the rollover's wire.
- `switch.return-inlanes.right-inlane`: the slot of the rollover's wire.
- `switch.left-kicking-target.leftkick2`: the opening of the kicking target, behind whose rubber the contact stands.
- `switch.vari-target-2.varitarget2`: the front end of the slot in which the vari-target travels, where the target rests; the four contacts are on the assembly below the board.
- `switch.drop-target-2.dt2`: the drop target in its slot; the contact that reads it is on the bank below the board.
- `switch.top-lane-b.toplane2`: the slot of the rollover's wire.
- `switch.left-lane.leftlane`: the slot of the rollover's wire.
- `switch.left-outlane.leftoutlane`: the slot of the rollover's wire.
- `switch.outhole.drain`: the slot of the outhole.
- `switch.tilt.playboard-contact`: the playboard's own tilt contact, a weighted leaf switch below the board. The plumb-bob and ball-roll contacts are in the cabinet and have no placement.
- `switch.vari-target-3.varitarget3`: the front end of the slot in which the vari-target travels, where the target rests; the four contacts are on the assembly below the board.
- `switch.drop-target-3.dt3`: the drop target in its slot; the contact that reads it is on the bank below the board.
- `switch.top-lane-c.toplane3`: the slot of the rollover's wire.
- `switch.right-lane.sw63`: the slot through which the rollunder's wire reaches up into the lane; the switch itself is below the board.
- `switch.right-outlane.rightoutlane`: the slot of the rollover's wire.
- `switch.right-kicking-target.rightkick2`: the opening of the kicking target, behind whose rubber the contact stands.
- `switch.vari-target-4.varitarget4`: the front end of the slot in which the vari-target travels, where the target rests; the four contacts are on the assembly below the board.
- `switch.slingshots.left-slingshot`: the slots of the two kicking rubbers, the left one first, in which the scoring contacts stand.
- `switch.slingshots.right-slingshot`: the slots of the two kicking rubbers, the left one first, in which the scoring contacts stand.
- `switch.legs-lock.legslock`: the hole in which the ball comes to rest.
- `switch.trough-ball-2.trough-slot`: the slot in the trough through which the second ball presses the switch.

## Extrapolated placements

- `switch.tilt.playboard-contact`: extrapolated from photographs of two boards that agree within 0.0094 (underside-c: 0 beyond its controls, largest leave-one-out error 0.0056; underside-b: 0.0465 beyond its controls, 2 controls held out over 0.11, worst error 0.0091).

## General illumination

`gi.playboard-illumination` has 17 more placements, all `validated`: the eleven lamp holes without an insert that no other circuit uses, the bulbs in the corners behind the two kicking targets, and the centres of the four pop bumpers, whose bulbs are in their bodies.

- `gi.playboard-illumination.top-1` (0.38, 0.104): `gi-hole-top-1`.
- `gi.playboard-illumination.top-2` (0.461, 0.097): `gi-hole-top-2`.
- `gi.playboard-illumination.top-3` (0.541, 0.091): `gi-hole-top-3`.
- `gi.playboard-illumination.top-4` (0.622, 0.084): `gi-hole-top-4`.
- `gi.playboard-illumination.behind-bumpers` (0.327, 0.153): `gi-hole-behind-bumpers`.
- `gi.playboard-illumination.right-side` (0.858, 0.235): `gi-hole-right-side`.
- `gi.playboard-illumination.below-bumpers` (0.547, 0.383): `gi-hole-below-bumpers`.
- `gi.playboard-illumination.above-right-target` (0.845, 0.473): `gi-hole-above-right-target`.
- `gi.playboard-illumination.above-left-target` (0.062, 0.479): `gi-hole-above-left-target`.
- `gi.playboard-illumination.left-kicking-rubber` (0.18, 0.686): `gi-hole-left-kicking-rubber`.
- `gi.playboard-illumination.right-kicking-rubber` (0.728, 0.686): `gi-hole-right-kicking-rubber`.
- `gi.playboard-illumination.left-target-corner` (0.046, 0.531): `left-target-corner`.
- `gi.playboard-illumination.right-target-corner` (0.852, 0.532): `right-target-corner`.
- `gi.playboard-illumination.bumper-top-left` (0.515, 0.203): `bumper-top-left`.
- `gi.playboard-illumination.bumper-top-right` (0.734, 0.184): `bumper-top-right`.
- `gi.playboard-illumination.bumper-bottom-left` (0.439, 0.302): `bumper-bottom-left`.
- `gi.playboard-illumination.bumper-bottom-right` (0.66, 0.286): `bumper-bottom-right`.

## Parts above and below the board

36 more placements belong to parts that a homography of the board cannot place: the pop bumpers and the right flipper, the lamps in the robot's window below the board, and the letters on the panel behind it. 12 photographs of 6 machines show them. A camera is fitted to each, two readers read every part without seeing the other's reads, and the place is where the sight lines meet. Where the board has a hole for the part, the hole on the scanned board is the recorded place and the cameras have to agree with it within 0.02. All placements are `validated`.

The controls were not read by eye. Each photograph was matched to the table's playfield picture, a scan of a bare board, by its printed artwork; one control was kept in each cell of the board, and matches farther than 6 pixels from a common camera were left out. The parts were read by eye, twice.

The cameras see the four pop bumpers and the two flipper shafts within 0.010 and 0.004 of the holes that the scanned board has for them; the holes are the recorded places.

The ten bulbs of the auxiliary lamps hang 34 to 73 units below the board's surface in the window of the robot, so no bare board shows a place for them. The four coloured windows with their lettering lie deeper, 68 to 144 units below it.

The seventeen letters stand upright on the panel behind the board's rear edge, about 127 to 138 units above its surface. A camera cannot tell a letter's depth well, so they are recorded where the sight lines meet the plane of the panel, at the rear edge; free of that plane the sight lines meet within 0.014 of it.

| Photograph | Machine | Controls | Root mean square, pixels | Largest, pixels |
| --- | --- | ---: | ---: | ---: |
| `3640491-01` | board B | 29 | 2.0 | 4.8 |
| `3640491-03` | board B | 24 | 2.4 | 5.7 |
| `3640491-04` | board B | 30 | 2.2 | 5.0 |
| `3640491-05` | board B | 23 | 1.9 | 3.6 |
| `5768577-02` | machine E | 35 | 0.7 | 1.7 |
| `5773385-01` | board A | 45 | 1.1 | 2.7 |
| `5773385-02` | board A | 33 | 0.7 | 2.0 |
| `5878424-02` | machine D | 27 | 1.7 | 3.9 |
| `5878424-03` | machine D | 20 | 1.8 | 3.5 |
| `ad124742-77a` | machine G | 30 | 0.8 | 1.8 |
| `ad210183-42d` | machine F | 24 | 1.3 | 2.3 |
| `ad210183-ac7` | machine F | 31 | 0.8 | 1.5 |

No sight line may miss its part by more than 30 pixels.

| Part | x | y | Height | Photographs | Largest misfit, pixels | Offset from the hole | Worst | Mixed |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| arms-window | 0.341 | 0.526 | -70 | 6 | 20.9 | - | 0.005 | 0.002 |
| body-window | 0.567 | 0.511 | -138 | 6 | 19.9 | - | 0.01 | 0.003 |
| brain-window | 0.331 | 0.523 | -111 | 6 | 23.9 | - | 0.011 | 0.004 |
| bumper-bottom-left | 0.436 | 0.301 | 80 | 6 | 14.3 | 0.003 | 0.019 | 0.005 |
| bumper-bottom-right | 0.662 | 0.285 | 76 | 6 | 10.3 | 0.002 | 0.018 | 0.006 |
| bumper-top-left | 0.52 | 0.194 | 65 | 6 | 20.2 | 0.01 | 0.025 | 0.013 |
| bumper-top-right | 0.733 | 0.185 | 84 | 4 | 5.2 | 0.001 | 0.015 | 0.003 |
| left-bulb-1 | 0.311 | 0.532 | -41 | 5 | 4.1 | - | 0.004 | 0.002 |
| left-bulb-2 | 0.319 | 0.57 | -40 | 5 | 10.7 | - | 0.004 | 0.001 |
| left-bulb-3 | 0.348 | 0.609 | -49 | 6 | 16.2 | - | 0.003 | 0.001 |
| left-bulb-4 | 0.376 | 0.654 | -48 | 5 | 6.3 | - | 0.006 | 0.004 |
| left-bulb-5 | 0.394 | 0.697 | -55 | 5 | 23.0 | - | 0.002 | 0.001 |
| left-flipper | 0.28 | 0.802 | 38 | 7 | 5.8 | 0.004 | 0.017 | 0.009 |
| legs-window | 0.567 | 0.514 | -96 | 6 | 25.5 | - | 0.005 | 0.003 |
| letter-28 | 0.109 | 0.0 | 127 | 4 | 5.5 | - | 0.009 | 0.006 |
| letter-29 | 0.155 | 0.0 | 127 | 4 | 4.9 | - | 0.009 | 0.006 |
| letter-30 | 0.206 | 0.0 | 128 | 4 | 4.4 | - | 0.009 | 0.006 |
| letter-31 | 0.256 | 0.0 | 129 | 4 | 4.2 | - | 0.009 | 0.006 |
| letter-32 | 0.305 | 0.0 | 126 | 4 | 3.5 | - | 0.009 | 0.006 |
| letter-33 | 0.354 | 0.0 | 127 | 4 | 3.5 | - | 0.011 | 0.007 |
| letter-34 | 0.404 | 0.0 | 131 | 4 | 2.4 | - | 0.01 | 0.008 |
| letter-35 | 0.453 | 0.0 | 129 | 4 | 3.2 | - | 0.01 | 0.006 |
| letter-36 | 0.503 | 0.0 | 129 | 4 | 3.2 | - | 0.013 | 0.007 |
| letter-37 | 0.554 | 0.0 | 128 | 4 | 4.3 | - | 0.012 | 0.009 |
| letter-38 | 0.603 | 0.0 | 130 | 4 | 4.5 | - | 0.009 | 0.006 |
| letter-39 | 0.654 | 0.0 | 129 | 4 | 5.3 | - | 0.009 | 0.007 |
| letter-40 | 0.705 | 0.0 | 131 | 4 | 5.9 | - | 0.01 | 0.007 |
| letter-41 | 0.752 | 0.0 | 130 | 4 | 6.7 | - | 0.011 | 0.007 |
| letter-42 | 0.801 | 0.0 | 136 | 4 | 6.1 | - | 0.009 | 0.006 |
| letter-43 | 0.849 | 0.0 | 138 | 4 | 6.3 | - | 0.009 | 0.007 |
| letter-44 | 0.898 | 0.0 | 138 | 4 | 7.0 | - | 0.01 | 0.007 |
| right-bulb-1 | 0.599 | 0.533 | -39 | 4 | 5.8 | - | 0.004 | 0.001 |
| right-bulb-2 | 0.594 | 0.575 | -54 | 5 | 9.4 | - | 0.005 | 0.002 |
| right-bulb-3 | 0.572 | 0.606 | -57 | 6 | 11.1 | - | 0.004 | 0.002 |
| right-bulb-4 | 0.545 | 0.644 | -73 | 4 | 13.6 | - | 0.007 | 0.003 |
| right-bulb-5 | 0.515 | 0.695 | -34 | 4 | 12.3 | - | 0.002 | 0.001 |
| right-flipper | 0.627 | 0.8 | 24 | 7 | 5.4 | 0.003 | 0.007 | 0.004 |

"Worst" is the largest distance of a part from its recorded place when its reads all move by the largest difference between the two readers, and every photograph takes any lens that its controls allow. "Mixed" is the same over every mixture of the two readers' reads, and decides: it stays within the limit for every part. "Worst" does so too, except for the top left bumper.

The focal lengths tried, in lengths of each photograph's long side: `3640491-01` 0.833 to 0.858; `3640491-03` 0.807 to 0.85; `3640491-04` 0.835 to 0.868; `3640491-05` 0.844 to 0.906; `5768577-02` 0.808 to 0.82; `5773385-01` 0.793 to 0.827; `5773385-02` 0.814 to 0.824; `5878424-02` 0.813 to 0.85; `5878424-03` 0.853 to 0.866; `ad124742-77a` 0.809 to 0.825; `ad210183-42d` 0.699 to 0.722; `ad210183-ac7` 0.707 to 0.722. A range ends where the residual of the controls has grown by 10 %.

Not used: bumper-top-right on 3640491-01: both readers noted that the crop shows two caps and took the neighbouring one.
Not used: bumper-top-right on ad124742-77a: both readers noted that the crop shows two caps and took the neighbouring one.
