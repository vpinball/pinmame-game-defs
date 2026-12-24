# Evel Knievel (Bally 1977) spatial audit

Coverage: **author_ready**. Author ready: every playfield device has a validated placement, from the photo register or from a table object that the manual's drawings or a photograph confirms, and no authoring question is open.

The coordinate frame is the retained `Evel Knievel (Bally 1977) HF 32A v4.0.1.vpx` (HauntFreaks and 32assassin) at SHA-256 `f5d8d307f95119bd8b6146ed8e2db272f391f416ccbfec515b870a32d87b453b`, extracted with vpxtool git:v0.33.3 (764 files, 37,848,883 bytes, canonical manifest `03aec28edad0acfdcf9917f4bf9145ec5546e5d2f9faedeeb849642873e318b6`). Its bounds are `left=0 top=0 right=952 bottom=1974`, so table coordinates are x/952 and y/1974 rounded to six places; measured coordinates carry three.

There are 103 placements: 103 validated. Every other device carries a controlled `not_applicable` record (37 cabinet_or_service, 32 dip_switch, 33 unused, 2 virtual).

## Positions measured on photographs

The table draws its inserts as lights without bulbs, which mark no socket, and the manual has no lamp drawing. The sockets were therefore measured on photographs. The frame is the table's own playfield picture, `Playfield2.png`: a clean redraw of the artwork, the inserts and the cut-outs, which the table draws edge to edge. It shows no drilled holes, so it serves as the frame and measures nothing. The measurements come from a bare board photographed from both sides, and the checks from three photographs of a wired underside and one of another machine's stripped playfield. Independent readers took the pixels without seeing any table or definition data. Each photograph is fitted to the picture through the inserts, cut-outs and lane slots it shares with it. The two faces of the bare board also use the corners where the side edges meet the front edge; the front corners themselves are notched, so each corner is the intersection of the extended edges.

| Page | Photograph | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `bare-playfield` | IPDB 4499 image 20: a bare playfield board from above, no parts fitted | 75 | 0.012 | 0.0134 |
| `bare-underside` | IPDB 4499 image 21: the underside of a bare playfield board, player's end at the bottom, left and right mirrored | 73 | 0.0126 | 0.0141 |
| `stripped-playfield` | Pinside restoration thread photo 28: the rear half of another machine's playfield from above, stripped of its plastics and bumpers, bulbs still in some lane sockets | 11 | 0.0061 | 0.0093 |
| `table-playfield` | Playfield2.png of the retained table: a clean redraw of the playfield's artwork, inserts and cut-outs, which the table draws edge to edge | the frame itself | - | - |
| `wired-angle` | IPDB 4499 image 37: the same wired underside, seen at an angle, player's end at the top | 46 | 0.0154 | 0.02 |
| `wired-front` | IPDB 4499 image 35: the wired underside, front two thirds, player's end at the top | 30 | 0.0057 | 0.0071 |
| `wired-rear` | IPDB 4499 image 36: the same wired underside, rear two thirds, player's end at the top | 23 | 0.0093 | 0.0105 |

56 positions besides the general illumination come from this register: 40 lamp sockets, both contacts of each slingshot, the panel tilt, the outhole, the two ends of the drop target bank and, as a check on the table's own points, the saucer, the five bumpers and the two flipper shafts. Each is confirmed on another page or by the table's object, and the largest offset is 0.0269 against a limit of 0.035 normalized; generation fails beyond it. The controls enclose every position, both where it is measured and in a photograph that checks it.

Two sets of positions rest on fewer views. The sockets of the U and R letters in the rear wheel and the left spinner's lamp are checked only between the two faces of the bare board, because the saucer's coil and the wiring hide them on the wired one. The panel tilt is a weighted blade switch screwed under the wood, so it is measured on one photograph of the wired underside and checked on two others.

## Figure V and Figure II check

The manual's Figure V numbers every playfield switch and solenoid, and Figure II draws the parts themselves. 76 of 76 checked placements agree with their own callout or part within 0.07 normalized under both fits of `tools/drawing_callouts.py`.

12 checked placements share their place with another placement checked on the same drawing, or with a control of the fit. Each was checked again on fits without the rest of its assembly: all agree, the largest offset being 0.0352.

Placements left out of this check, all confirmed by the photo register instead:

- `device.drop-target-reset.rear`: without the rest of the page's help its box, drawn against the side wall behind the bank, lies just beyond the limit; the rear end of the bank's routed slot is measured on both faces of the bare board.
- `device.outhole-kicker.effect`: the boxed 01 stands on the apron in front of the outhole and its dashed leader ends lower still, just beyond the limit from the opening; the opening is measured on both faces of the bare board, and callout 08 of the same assembly confirms it.
- `lamp.credit-indicator.emitter`: Figure II draws the credit window in the apron, which lies beside the bulb's own hole in the wood and just beyond the limit from it; the hole is measured on both faces of the bare board and two wired undersides.
- `switch.left-slingshot.front`: Figure V prints 37 once for the two parallel contacts; the rear one is checked.
- `switch.right-slingshot.front`: Figure V prints 36 once for the two parallel contacts; the rear one is checked.

## General illumination

The playfield string `gi.general-illumination` has 18 bulbs. It is on whenever the machine is on; no driver and no PinMAME output switches it, so its binding is the controller profile's own identity for the string and not an output address. The back box and coin door strings have their own devices and no playfield position.

Each socket is measured at its drilled hole in the bare board seen from above and checked on the board's other face, on the wired undersides or on the stripped playfield. The offsets:

| Socket | x | y | Check offsets |
| --- | ---: | ---: | --- |
| `gi.left-of-c-lane` | 0.159 | 0.181 | 0.0009, 0.0022, 0.0116 |
| `gi.left-of-y-lane` | 0.637 | 0.181 | 0.0004, 0.0021 |
| `gi.left-slingshot-front` | 0.223 | 0.759 | 0.0011, 0.0029, 0.0024 |
| `gi.left-slingshot-rear` | 0.181 | 0.714 | 0.0011, 0.005, 0.0036 |
| `gi.left-wall-front` | 0.059 | 0.527 | 0.0017, 0.0124 |
| `gi.left-wall-rear` | 0.044 | 0.425 | 0.0015, 0.001 |
| `gi.rear-left-lower` | 0.1 | 0.072 | 0.0006, 0.0011, 0.0073 |
| `gi.rear-left-upper` | 0.18 | 0.035 | 0.0015, 0.0008, 0.003 |
| `gi.rear-right-inner` | 0.817 | 0.036 | 0.0018, 0.004, 0.0172 |
| `gi.rear-right-outer` | 0.901 | 0.07 | 0.0016, 0.0012, 0.0015 |
| `gi.right-guide-front` | 0.736 | 0.341 | 0.0006, 0.0043, 0.0012, 0.012 |
| `gi.right-guide-rear` | 0.752 | 0.248 | 0.0002, 0.002, 0.0062 |
| `gi.right-of-c-lane` | 0.267 | 0.181 | 0.0006, 0.0021, 0.0041 |
| `gi.right-of-y-lane` | 0.745 | 0.18 | 0.0013, 0.006, 0.0028 |
| `gi.right-slingshot-front` | 0.683 | 0.763 | 0.0017, 0.0015, 0.0059 |
| `gi.right-slingshot-rear` | 0.726 | 0.718 | 0.0014, 0.0011 |
| `gi.right-wall-front` | 0.865 | 0.53 | 0.0004, 0.0018, 0.0022 |
| `gi.right-wall-rear` | 0.852 | 0.445 | 0.0004, 0.0019 |

The inventory is closed from the wood's side. A reader listed every open hole of lamp size or larger in the bare board that is not an insert, 30 in all. 18 are illumination sockets and 8 are other positions of the register. The remaining 4:

- the actuator wire of the left spinner's switch (31).
- the actuator wire of the right spinner's switch (30).
- an empty hole in the bare wood under the apron; no photograph of a wired board shows a part in it.
- an empty hole in the bare wood under the apron, beside the outhole kicker; no photograph of a wired board shows a socket in it.

Three bright round parts near the rear edge of the wired underside look like sockets at first sight; they are the nuts of the three arch-rail posts that Figure II draws there. The cut-outs of the two E.K. bumpers hold no socket on the wired board or the stripped one.

## Projections

- `switch.outhole`, `device.outhole-kicker`: one assembly: the switch and the kicker share the outhole opening in the wood under the apron.
- `device.left-slingshot`, `device.right-slingshot`: hidden coil projected onto the centre of the table's slingshot wall.
- `switch.right-slingshot`, `switch.left-slingshot`: two parallel contacts on one address, one placement per contact at its hole through the wood.
- `switch.top-saucer`, `device.saucer-kicker`, `device.top-thumper-bumper`, `device.middle-thumper-bumper`, `device.bottom-thumper-bumper`, `switch.top-thumper-bumper`, `switch.middle-thumper-bumper`, `switch.bottom-thumper-bumper`, `lamp.bottom-thumper-bumper`, `lamp.top-and-middle-thumper-bumpers`: coil, switch and cap lamp of one assembly at that assembly's centre.
- `device.drop-target-reset`: one placement per reset coil, at the coil's own end of the bank's routed slot.
- `switch.tilt-panel-plumb-bob-and-ball-tilts`: the panel tilt alone, the one of its three contacts that sits under the playfield.

## Excluded objects

- The insert lights L1-L57 are overlays with no bulb and mark no socket; the measured sockets are used instead. The ones the photo register names as an object check are the bumpers' cap lights L37, L53 and L53a and the credit window's L59.
- L59 is a bulb light with no bulb model; the drilled hole is used.
- gi10-gi14, Light1-Light9, Light13-Light19 and Light23-Light25 are general illumination, whose sockets are measured on the photographs instead. GI_Bumper_4 and GI_Bumper_5 light the two E.K. bumpers, which hold no bulb on the machine.
- The table numbers its drop targets from the front, SW1 to SW5; the manual numbers them from the rear. The placements follow the manual.
- Drain and BallRelease are the table's own ball-handling helpers.
