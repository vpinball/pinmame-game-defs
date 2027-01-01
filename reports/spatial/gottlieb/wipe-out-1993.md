# Wipe Out (Gottlieb, 1993) spatial review

Status: observed. The machine record stays `partial` at `machines/partial/gottlieb/wipe-out-1993.json`; its spatial dimension stays open because of the 7 blockers below.

The geometry source is the retained `Wipe Out (Premier 1993) 1.1.0.vpx`, SHA-256 `9365d68fd0106176f5a89c87ff0d572bd17143eab597a655f12fc3f736af18c5`. Its embedded script (SHA-256 `d7198561431baad2f01581fac13afdf02ef9d4f778c28d5e8de418e246551ed5`) binds every controller address as the pinned known-working script does. Bounds are `left=0 top=0 right=952 bottom=2162`; every coordinate is x/952 and y/2162, rounded to at most six places. `evidence/excerpts/gottlieb.wipe-out.1993/vpx-table-objects.md` lists each placed object and its coordinate, and the curator's `verify_retained_table` re-derives every coordinate from the retained extraction and OBJ export.

## Evidence decisions

- Every published coordinate is that of the table object the script binds to the address. Nothing was moved.
- The six bulb covers on the slalom and the four flash domes are placed at the centre of their world-space mesh.
- Coils and the trough switch, which have no object of their own, are documented projections onto their mechanism's object.
- 83 placements are validated by `tools/wipe_out_register.py`, which compares them with sources other than the table. The factory's top view as the instruction sheet prints it, a drawing of the assembled playfield, and two photographed undersides are each fitted to inserts of the table's playfield picture. Two readers marked every page without table data, and every mark lies within 0.02 normalized of the table's object.
- An insert that only the drawing shows is validated by it, as it draws the part itself, its controls enclose it and no other page disagrees. The drawing shows where an insert is, not which lamp lights it; that comes from the ROM's names and the script.
- On an underside a rollover shows its switch board, which stands beside the slot or over a part of it: the two readers and the two machines put the boards of 102, 103, 112 and 113 up to .033 from the table's slots. So those marks neither check a rollover nor control a page.
- Parts above the board are located by cameras fitted to ten photographs of eight complete machines. Their controls are patches of printed artwork, found in the photograph and in the table's playfield picture by image matching, so they tie each camera to the playfield's own print and not to a modelled part. A part counts only if it moves by no more than .02 with every lens the controls allow and every mixture of the two readers' marks.
- 9 more placements are validated on the manual's plain playfield drawing, as its section below says. The instruction sheet prints the same drawing in another scan, so the two count as one source, and the inserts that only the sheet confirmed are not among the controls.
- The drawing and the photographs disagree about the slalom: the drawing puts its caps and slots .017 to .032 left of the table's, the photographs of eight machines within .013. The photographs show real machines, so they decide, and the drawing is not used for the slalom.

## Measured on flat pages

| Placement | x, y | Checks | Largest offset | Controls |
| --- | --- | --- | --- | --- |
| `device.left-bottom-flasher.emitter` | 0.149, 0.778 | 4 | 0.0055 | enclosed |
| `device.right-bottom-flasher.emitter` | 0.759, 0.778 | 3 | 0.014 | enclosed |
| `device.tilt-relay-t.emitter.1` | 0.193, 0.792 | 4 | 0.0088 | enclosed |
| `lamp.matrix-0.emitter` | 0.454, 0.824 | 6 | 0.0044 | enclosed |
| `lamp.matrix-102.emitter` | 0.592, 0.168 | 3 | 0.0037 | enclosed |
| `lamp.matrix-103.emitter` | 0.593, 0.204 | 3 | 0.0042 | enclosed |
| `lamp.matrix-104.emitter` | 0.572, 0.244 | 3 | 0.0079 | enclosed |
| `lamp.matrix-105.emitter` | 0.572, 0.271 | 3 | 0.0062 | enclosed |
| `lamp.matrix-106.emitter` | 0.571, 0.297 | 3 | 0.0047 | enclosed |
| `lamp.matrix-107.emitter` | 0.57, 0.323 | 3 | 0.0062 | enclosed |
| `lamp.matrix-23.emitter` | 0.059, 0.673 | 5 | 0.0027 | beyond: drawing: 0.0276 beyond its controls, 2 controls held out over 0.1854, worst error 0.007; underside-a: 0.097 beyond its controls, 5 controls held out over 0.3207, worst error 0.0114; the two differ by 0.0050 |
| `lamp.matrix-25.emitter` | 0.27, 0.641 | 5 | 0.0054 | enclosed |
| `lamp.matrix-26.emitter` | 0.225, 0.612 | 5 | 0.0091 | enclosed |
| `lamp.matrix-27.emitter` | 0.179, 0.582 | 5 | 0.0057 | enclosed |
| `lamp.matrix-33.emitter` | 0.334, 0.509 | 6 | 0.0193 | enclosed |
| `lamp.matrix-34.emitter` | 0.353, 0.474 | 6 | 0.0045 | enclosed |
| `lamp.matrix-35.emitter` | 0.375, 0.61 | 7 | 0.0029 | enclosed |
| `lamp.matrix-36.emitter` | 0.346, 0.576 | 5 | 0.0073 | enclosed |
| `lamp.matrix-37.emitter` | 0.315, 0.543 | 3 | 0.0017 | enclosed |
| `lamp.matrix-45.emitter` | 0.582, 0.515 | 6 | 0.0067 | enclosed |
| `lamp.matrix-46.emitter` | 0.617, 0.484 | 6 | 0.0069 | enclosed |
| `lamp.matrix-47.emitter` | 0.651, 0.451 | 6 | 0.0057 | enclosed |
| `lamp.matrix-54.emitter` | 0.582, 0.607 | 7 | 0.0056 | enclosed |
| `lamp.matrix-55.emitter` | 0.622, 0.579 | 5 | 0.0035 | enclosed |
| `lamp.matrix-56.emitter` | 0.662, 0.551 | 6 | 0.009 | enclosed |
| `lamp.matrix-57.emitter` | 0.707, 0.519 | 5 | 0.0067 | enclosed |
| `lamp.matrix-63.emitter` | 0.788, 0.651 | 5 | 0.0093 | enclosed |
| `lamp.matrix-64.emitter` | 0.85, 0.673 | 7 | 0.0048 | beyond: drawing: 0.0166 beyond its controls, 2 controls held out over 0.1853, worst error 0.0084; underside-a: 0.0671 beyond its controls, 2 controls held out over 0.1652, worst error 0.0118; the two differ by 0.0007 |
| `lamp.matrix-65.emitter` | 0.626, 0.648 | 3 | 0.0021 | enclosed |
| `lamp.matrix-66.emitter` | 0.672, 0.619 | 4 | 0.0031 | enclosed |
| `lamp.matrix-67.emitter` | 0.722, 0.59 | 5 | 0.0039 | enclosed |
| `lamp.matrix-75.emitter` | 0.339, 0.432 | 7 | 0.0063 | enclosed |
| `lamp.matrix-76.emitter` | 0.32, 0.397 | 3 | 0.0007 | enclosed |
| `lamp.matrix-80.emitter` | 0.365, 0.757 | 7 | 0.0021 | enclosed |
| `lamp.matrix-81.emitter` | 0.543, 0.757 | 7 | 0.0026 | enclosed |
| `lamp.matrix-82.emitter` | 0.365, 0.669 | 7 | 0.0024 | enclosed |
| `lamp.matrix-83.emitter` | 0.543, 0.669 | 7 | 0.0063 | enclosed |
| `lamp.matrix-85.emitter` | 0.453, 0.522 | 3 | 0.0022 | enclosed |
| `lamp.matrix-86.emitter` | 0.446, 0.487 | 3 | 0.0014 | enclosed |
| `lamp.matrix-87.emitter` | 0.44, 0.451 | 3 | 0.0013 | enclosed |
| `lamp.matrix-90.emitter` | 0.455, 0.793 | 7 | 0.0029 | enclosed |
| `lamp.matrix-91.emitter` | 0.455, 0.769 | 7 | 0.0019 | enclosed |
| `lamp.matrix-92.emitter` | 0.455, 0.745 | 5 | 0.0038 | enclosed |
| `lamp.matrix-93.emitter` | 0.454, 0.713 | 5 | 0.0012 | enclosed |
| `lamp.matrix-94.emitter` | 0.454, 0.676 | 7 | 0.0023 | enclosed |
| `lamp.matrix-95.emitter` | 0.454, 0.643 | 3 | 0.0011 | enclosed |
| `lamp.matrix-96.emitter` | 0.454, 0.61 | 3 | 0.0003 | enclosed |
| `switch.matrix-35.sensor` | 0.793, 0.548 | 3 | 0.0074 | enclosed |

## Located above the board

x, y is where the cameras see the part; the placement keeps the table's coordinate.

| Placement | Seen at x, y | From the table | Photographs | Moves with lens and reads | With all reads at their worst |
| --- | --- | --- | --- | --- | --- |
| `lamp.matrix-42.emitter` | 0.726, 0.229 | 0.011 | 8 | 0.012 | 0.016 |
| `lamp.matrix-43.emitter` | 0.754, 0.322 | 0.009 | 8 | 0.011 | 0.014 |
| `lamp.matrix-44.emitter` | 0.777, 0.415 | 0.005 | 8 | 0.007 | 0.011 |
| `lamp.matrix-72.emitter` | 0.904, 0.219 | 0.007 | 8 | 0.012 | 0.023 |
| `lamp.matrix-73.emitter` | 0.932, 0.311 | 0.006 | 8 | 0.008 | 0.016 |
| `lamp.matrix-74.emitter` | 0.961, 0.397 | 0.006 | 7 | 0.01 | 0.016 |
| `lamp.matrix-12.emitter` | 0.537, 0.906 | 0.004 | 4 | 0.005 | 0.007 |
| `lamp.matrix-13.emitter` | 0.58, 0.896 | 0.0 | 4 | 0.003 | 0.003 |
| `lamp.matrix-14.emitter` | 0.623, 0.884 | 0.002 | 4 | 0.004 | 0.005 |
| `lamp.matrix-15.emitter` | 0.666, 0.873 | 0.005 | 4 | 0.008 | 0.008 |
| `lamp.matrix-16.emitter` | 0.709, 0.862 | 0.007 | 4 | 0.01 | 0.011 |
| `lamp.matrix-17.emitter` | 0.751, 0.852 | 0.011 | 3 | 0.017 | 0.021 |
| `switch.matrix-20.sensor` | 0.765, 0.244 | 0.012 | 6 | 0.017 | 0.031 |
| `switch.matrix-21.sensor` | 0.802, 0.325 | 0.005 | 5 | 0.006 | 0.008 |
| `switch.matrix-22.sensor` | 0.832, 0.414 | 0.005 | 7 | 0.007 | 0.018 |
| `switch.matrix-30.sensor` | 0.861, 0.224 | 0.009 | 6 | 0.015 | 0.026 |
| `switch.matrix-31.sensor` | 0.887, 0.315 | 0.006 | 6 | 0.009 | 0.015 |
| `switch.matrix-32.sensor` | 0.905, 0.415 | 0.009 | 6 | 0.012 | 0.019 |
| `switch.matrix-92.sensor` | 0.66, 0.217 | 0.008 | 6 | 0.012 | 0.022 |
| `switch.matrix-93.sensor` | 0.666, 0.239 | 0.01 | 6 | 0.013 | 0.019 |
| `switch.matrix-94.sensor` | 0.67, 0.266 | 0.006 | 6 | 0.009 | 0.014 |
| `switch.matrix-95.sensor` | 0.67, 0.299 | 0.005 | 5 | 0.007 | 0.012 |
| `switch.matrix-10.sensor` | 0.466, 0.197 | 0.006 | 8 | 0.011 | 0.013 |
| `switch.matrix-12.sensor` | 0.428, 0.377 | 0.003 | 7 | 0.004 | 0.007 |
| `device.top-pop-bumper-flasher.emitter` | 0.466, 0.197 | 0.006 | 8 | 0.011 | 0.013 |
| `device.bottom-pop-bumper-flasher.emitter` | 0.428, 0.377 | 0.003 | 7 | 0.004 | 0.007 |
| `device.left-center-flasher.emitter` | 0.157, 0.471 | 0.006 | 7 | 0.008 | 0.013 |
| `device.left-top-flasher.emitter` | 0.058, 0.249 | 0.007 | 7 | 0.013 | 0.015 |
| `device.right-top-flasher.emitter` | 0.681, 0.228 | 0.013 | 8 | 0.019 | 0.033 |
| `device.right-center-flasher.emitter` | 0.794, 0.489 | 0.012 | 8 | 0.014 | 0.019 |
| `device.left-slalom-coil.effect` | 0.878, 0.436 | 0.012 | 8 | 0.013 | 0.015 |
| `device.right-slalom-coil.effect` | 0.878, 0.436 | 0.012 | 8 | 0.013 | 0.015 |

These take the place of the confirmed part they act on: `device.upkicker-coil.effect` (switch.matrix-35.sensor), `device.top-pop-bumper-coil.effect` (switch.matrix-10.sensor), `device.bottom-pop-bumper-coil.effect` (switch.matrix-12.sensor).

## Checked on the manual's drawing

The plain playfield drawing (last page, without a number) was read by two readers, one after the other, from gridded enlargements of the page and without any table data. Each reading is fitted by 40 controls: inserts that a photographed underside had confirmed before, two pop bumpers that cameras had located, and three corners of the drawn board. The importer's instruction sheet prints the same drawing, so the inserts that only the sheet confirms take no part, and the two prints count as one source. The front right corner is .021 off and takes no part either. Left out one at a time, the controls miss by at most 0.0139 and 0.014. A placement counts if the drawing shows the part itself, both readings put it within 0.02 normalized of the published point, and the controls enclose it.

These positions rest on one drawing and the table. All drawings of the manual are one drawing, so its numbered pages are no second source.

| Placement | x, y | Drawn part | Largest offset |
| --- | --- | --- | --- |
| `lamp.matrix-77.emitter` | 0.301996, 0.360546 | an insert half hidden under the left wire ramp | 0.0045 |
| `lamp.matrix-100.emitter` | 0.472689, 0.282493 | an insert half hidden between the rails of the middle wire ramp | 0.0104 |
| `lamp.matrix-101.emitter` | 0.5927, 0.109274 | the insert behind the two wire ramps at the rear | 0.0035 |
| `switch.matrix-102.sensor` | 0.054097, 0.719241 | the slot of the left outlane | 0.0018 |
| `device.left-kicking-rubber-coil.effect` | 0.231426, 0.696836 | the end of the kicking arm behind the left rubber | 0.0143 |
| `device.right-kicking-rubber-coil.effect` | 0.676663, 0.696836 | the end of the kicking arm behind the right rubber | 0.0086 |
| `switch.matrix-11.sensor` | 0.332983, 0.282377 | the visible arc of the center pop bumper's ring, whose centre was read, | 0.0141 |
| `device.center-pop-bumper-coil.effect` | 0.332983, 0.282377 | the visible arc of the center pop bumper's ring, whose centre was read, | 0.0141 |
| `device.center-pop-bumper-flasher.emitter` | 0.332983, 0.282377 | the visible arc of the center pop bumper's ring, whose centre was read, | 0.0141 |

## Explicit projections

- Switch 34: The script keeps the trough as a virtual stack and has no object for this switch. It is projected onto the trough exit, Kicker Ballrelease.
- Solenoid 4: Projected onto the left kicking rubber it drives; the coil has no object of its own.
- Solenoid 5: Projected onto the right kicking rubber it drives; the coil has no object of its own.
- Solenoid 6: Projected onto the top right kicking rubber it drives; the coil has no object of its own.
- Solenoid 7: Projected onto the pivot of the gate blade it swings; the coil has no object of its own.
- Solenoid 8: Projected onto the post at the front end of the slalom, the playfield part it tips; the coil has no object of its own.
- Solenoid 9: Projected onto the post at the front end of the slalom, the playfield part it tips; the coil has no object of its own.
- Solenoid 10: Projected onto the hole the script kicks the ball out of; the coil has no object of its own.
- Solenoid 11: Projected onto the middle of the four drop targets it raises; the coil has no object of its own.
- Solenoid 25: Projected onto a pulley of the lift's belt, which its motor turns; the relay and the motor have no object of their own.
- Solenoid 28: Projected onto the trough exit the script releases balls from; the coil has no object of its own.
- Solenoid 29: Projected onto the outhole kicker the script receives drained balls on; the coil has no object of its own.

## Counts

- Placements: 148 (observed 56, validated 92)
- Located input addresses: 40
- Located output bindings: 87
- Inputs with an omitted spatial key: 0
- Outputs with an omitted spatial key: 0
- Inputs with a controlled `cabinet_or_service` record: 14
- Inputs with a controlled `unused` record: 53
- Inputs with a controlled `virtual` record: 1
- Outputs with a controlled `cabinet_or_service` record: 7
- Outputs with a controlled `unused` record: 34
- Outputs with a controlled `virtual` record: 4

## Excluded table objects

- GiL<n>d and GiL<n>T<target> Light doubles of the G.I. bulbs, and GiLS1-GiLS3 under the slalom, which have no bulb mesh
- GiL23-GiL25, the glow of the three pop bumpers, whose cap lamps are outputs 14-16
- Flasher sprites f<n> and the backbox sprites fbb1-fbb41, f123, f123a, f123b, f124, f124a and f124b; a sprite is a render helper, not a socket
- The slalom's rubbers and side blades (BRubberSX/DX<n>, FlipperSxS, FlipperDxS), which model its tipping and carry no address

## Blockers

- Playfield G.I., emitters 2-22 of the tilt relay (31): the wiring hides their sockets on the two undersides found, or shows one on one picture alone. Holes of the table's own playfield picture lie under most of them, but that is the table again. The manual counts 21 lamps on the playboard and three on the slalom; the table has 22 with a bulb, and three without one for the slalom. A stripped board from below, or an underside with the harness tied back, would settle them.
- Parts at the rear: switches 85, 100 and 110, the ski lift gate (7), the starting gate's pin (13) and the back-panel lamp 11. The factory's drawing stops short of them or covers them, no photographed underside reaches the rear squarely, and the cameras place the pin and lamp 11 no closer than .023-.024 once the reads are mixed, over the .02 allowed. A photograph from above with the slalom and the rear ramp off would settle them.
- Spot targets 16, 26, 36, 105 and 115, drop targets 7, 17, 27 and 37 with the reset coil 11, and the panic button's 23 and 33: no two independent reads of the same point of a target's face were made. The drawing hides the drop targets and M-O-G under the ski lift and the plastics, has only the ball deflector in front of 105, and shows the panic button as a step in a plastic's edge.
- The kicking rubbers' switches 13-15, which have two contacts each and one wall in the table, and the top kicking rubber's coil (6), which the slalom covers on the drawing.
- Rollovers 25, 103, 112 and 113: the drawing has the slots of 25 and 103 within .011 of the table's, but beyond its controls, since the board's front right corner does not fit. Its lane lines do not match the slots at 112 and 113. An underside shows a switch's board and not the slot; the boards at 103 were read .007 and .033 away on two machines. The left scoop opto 80 and the ski lift rollover 104 have no check at all.
- Outhole and trough (24, 34, 28, 29) and the ski lift motor relay (25): the table has virtual objects or none. One underside shows the two switches and two coils; a second machine's would settle them. The motor is placed on a pulley of the belt, and the drawing shows only the belt.
- Lamps 24 and 97. 24: no reader marked it on a page that could check it. 97: one reading of an underside lies .0211 away, just over the .02 allowed, though the drawing agrees within .002.

## Promotion decision

Every controller address is enumerated with a semantic disposition taken from the ROM's own service tests, the mechanisms are covered, and polarity is settled for every switch by the read path, the ROM's Switch Matrix Test and the known-working script. Promotion to `author_ready` is refused because 56 placements still rest on one community table's geometry alone, so `coverage.missing` is `["spatial_placement"]`.
