# Super Mario Bros. (Gottlieb, 1992) spatial review

Status: observed. The machine record stays `partial` at `machines/partial/gottlieb/super-mario-bros-1992.json`; its spatial dimension stays open because of the 7 blockers below.

The geometry source is the retained `Super Mario Bros (Gottlieb 1992).vpx`, SHA-256 `e090f2219627f599582ddbba6d2be0875598e474534258e0536cdb6df1be8109`. Its embedded script (SHA-256 `9ca17dbed4bd8d925d24f502006895c3be6287934d7f155f1b92e570257530c7`) binds every controller address as the pinned known-working script does. Bounds are `left=0 top=0 right=952 bottom=2162`; every coordinate is x/952 and y/2162, rounded to at most six places. `evidence/excerpts/gottlieb.super-mario-bros.1992/vpx-table-objects.md` lists each placed object and its coordinate, and the curator's `verify_retained_table` re-derives every coordinate from the retained extraction.

## Evidence decisions

- Every published coordinate is that of the table object the script binds to the address, with two exceptions. The three domes and the ten bulb covers on the back panel, which the table puts 1.2 to 2.1 units behind the playfield's rear edge, are placed on that edge. Flasher 21 is placed at a hole of the bare board instead of the table's light, .12 away, because a machine's underside shows the large socket there.
- Coils and the trough switch, which have no object of their own, are documented projections onto their mechanism's object.
- 90 placements are validated by `tools/super_mario_bros_register.py`. Four photographs show a bare, unused main playfield from above, rear to front. Each is fitted to the table's playfield picture by the inserts, holes and slots that both show and by patches of printed artwork matched between them. Two readers marked every photograph without table data. A placement counts if both pictures have its opening, every mark and the table's object lie within 0.02 normalized of it, and the controls of at least one photograph enclose it. A control closer than .02 to the placement takes no part in its check.
- The bare board shows where an opening is, not which lamp or switch belongs to it. For lamps that comes from the printed insert, the ROM's names and the script; the eleven G.I. holes carry no print, and their device is the one relay that switches them all.
- One control, the large hole in the upper right red area, was dropped from two photographs, where it missed the fit by .013. The marks of the G.I. holes at emitters 1 and 13 miss the picture's by as much, so these two stay observed.
- All four photographs show one board. So no position outside their controls is accepted.
- 24 more placements are validated on the manual's plain playfield drawing, as the section below says.

## Measured on the bare board

| Placement | x, y | Opening | Checks | Largest offset |
| --- | --- | --- | --- | --- |
| `lamp.matrix-0.emitter` | 0.458, 0.785 | insert | 3 | 0.0014 |
| `lamp.matrix-10.emitter` | 0.399, 0.751 | insert | 3 | 0.0018 |
| `lamp.matrix-11.emitter` | 0.457, 0.751 | insert | 3 | 0.0021 |
| `lamp.matrix-12.emitter` | 0.517, 0.751 | insert | 3 | 0.0027 |
| `lamp.matrix-13.emitter` | 0.458, 0.714 | insert | 3 | 0.0011 |
| `lamp.matrix-14.emitter` | 0.46, 0.672 | insert | 5 | 0.0038 |
| `lamp.matrix-15.emitter` | 0.46, 0.646 | insert | 5 | 0.0036 |
| `lamp.matrix-16.emitter` | 0.46, 0.619 | insert | 3 | 0.0007 |
| `lamp.matrix-17.emitter` | 0.46, 0.591 | insert | 3 | 0.001 |
| `lamp.matrix-20.emitter` | 0.271, 0.659 | insert | 5 | 0.0039 |
| `lamp.matrix-21.emitter` | 0.24, 0.632 | insert | 5 | 0.006 |
| `lamp.matrix-22.emitter` | 0.21, 0.606 | insert | 3 | 0.0046 |
| `lamp.matrix-23.emitter` | 0.181, 0.578 | insert | 3 | 0.0055 |
| `lamp.matrix-24.emitter` | 0.228, 0.517 | insert | 3 | 0.004 |
| `lamp.matrix-25.emitter` | 0.204, 0.481 | insert | 5 | 0.0041 |
| `lamp.matrix-26.emitter` | 0.177, 0.457 | insert | 5 | 0.0018 |
| `lamp.matrix-27.emitter` | 0.147, 0.422 | insert | 5 | 0.001 |
| `lamp.matrix-30.emitter` | 0.302, 0.59 | insert | 3 | 0.0026 |
| `lamp.matrix-31.emitter` | 0.371, 0.562 | insert | 3 | 0.003 |
| `lamp.matrix-32.emitter` | 0.457, 0.553 | insert | 3 | 0.0017 |
| `lamp.matrix-33.emitter` | 0.544, 0.563 | insert | 3 | 0.0016 |
| `lamp.matrix-34.emitter` | 0.615, 0.59 | insert | 3 | 0.0015 |
| `lamp.matrix-35.emitter` | 0.663, 0.643 | insert | 5 | 0.0037 |
| `lamp.matrix-36.emitter` | 0.696, 0.616 | insert | 3 | 0.0022 |
| `lamp.matrix-37.emitter` | 0.726, 0.587 | insert | 3 | 0.0052 |
| `lamp.matrix-40.emitter` | 0.06, 0.719 | insert | 3 | 0.0011 |
| `lamp.matrix-41.emitter` | 0.061, 0.669 | insert | 3 | 0.003 |
| `lamp.matrix-42.emitter` | 0.133, 0.669 | insert | 3 | 0.0012 |
| `lamp.matrix-43.emitter` | 0.784, 0.67 | insert | 5 | 0.0033 |
| `lamp.matrix-44.emitter` | 0.856, 0.669 | insert | 5 | 0.0036 |
| `lamp.matrix-50.emitter` | 0.48, 0.494 | insert | 5 | 0.003 |
| `lamp.matrix-51.emitter` | 0.502, 0.45 | insert | 5 | 0.0032 |
| `lamp.matrix-52.emitter` | 0.523, 0.407 | insert | 5 | 0.0032 |
| `lamp.matrix-53.emitter` | 0.544, 0.363 | insert | 5 | 0.0049 |
| `lamp.matrix-54.emitter` | 0.562, 0.333 | insert | 7 | 0.0024 |
| `lamp.matrix-55.emitter` | 0.575, 0.301 | insert | 6 | 0.0063 |
| `lamp.matrix-56.emitter` | 0.599, 0.258 | insert | 5 | 0.0022 |
| `lamp.matrix-57.emitter` | 0.623, 0.212 | insert | 5 | 0.0023 |
| `lamp.matrix-60.emitter` | 0.276, 0.482 | insert | 5 | 0.0091 |
| `lamp.matrix-61.emitter` | 0.258, 0.446 | insert | 5 | 0.0054 |
| `lamp.matrix-62.emitter` | 0.316, 0.43 | insert | 5 | 0.0022 |
| `lamp.matrix-63.emitter` | 0.316, 0.408 | insert | 5 | 0.0022 |
| `lamp.matrix-64.emitter` | 0.316, 0.387 | insert | 5 | 0.0019 |
| `lamp.matrix-65.emitter` | 0.316, 0.364 | insert | 5 | 0.0021 |
| `lamp.matrix-66.emitter` | 0.313, 0.337 | insert | 5 | 0.002 |
| `lamp.matrix-67.emitter` | 0.311, 0.297 | insert | 6 | 0.0072 |
| `lamp.matrix-70.emitter` | 0.406, 0.447 | insert | 5 | 0.0019 |
| `lamp.matrix-71.emitter` | 0.424, 0.411 | insert | 5 | 0.0074 |
| `lamp.matrix-72.emitter` | 0.58, 0.516 | insert | 5 | 0.0022 |
| `lamp.matrix-73.emitter` | 0.607, 0.482 | insert | 5 | 0.0054 |
| `lamp.matrix-74.emitter` | 0.665, 0.532 | insert | 3 | 0.0022 |
| `lamp.matrix-75.emitter` | 0.701, 0.499 | insert | 5 | 0.0039 |
| `lamp.matrix-76.emitter` | 0.716, 0.472 | insert | 5 | 0.0009 |
| `lamp.matrix-77.emitter` | 0.744, 0.439 | insert | 5 | 0.0042 |
| `switch.matrix-10.sensor` | 0.453, 0.341 | pop bumper hole | 5 | 0.0047 |
| `switch.matrix-11.sensor` | 0.678, 0.315 | pop bumper hole | 5 | 0.0062 |
| `switch.matrix-12.sensor` | 0.627, 0.415 | pop bumper hole | 5 | 0.0062 |
| `lamp.matrix-45.emitter` | 0.453, 0.341 | pop bumper hole | 5 | 0.0047 |
| `lamp.matrix-46.emitter` | 0.678, 0.315 | pop bumper hole | 5 | 0.0062 |
| `lamp.matrix-47.emitter` | 0.627, 0.415 | pop bumper hole | 5 | 0.0062 |
| `switch.matrix-20.sensor` | 0.424, 0.381 | slot | 5 | 0.0023 |
| `switch.matrix-22.sensor` | 0.62, 0.451 | slot | 5 | 0.0036 |
| `switch.matrix-23.sensor` | 0.234, 0.397 | cut-out | 5 | 0.0035 |
| `switch.matrix-32.sensor` | 0.946, 0.893 | slot | 3 | 0.0032 |
| `switch.matrix-40.sensor` | 0.833, 0.168 | slot | 5 | 0.0044 |
| `switch.matrix-41.sensor` | 0.057, 0.762 | slot | 3 | 0.0051 |
| `switch.matrix-42.sensor` | 0.132, 0.72 | slot | 3 | 0.0031 |
| `switch.matrix-43.sensor` | 0.785, 0.72 | slot | 3 | 0.0029 |
| `switch.matrix-44.sensor` | 0.856, 0.72 | slot | 3 | 0.0031 |
| `switch.matrix-30.sensor` | 0.46, 0.854 | slot | 3 | 0.0015 |
| `switch.matrix-16.sensor` | 0.127, 0.537 | upkicker hole | 3 | 0.0047 |
| `switch.matrix-26.sensor` | 0.785, 0.536 | upkicker hole | 3 | 0.0055 |
| `device.tilt-relay-t.emitter.2` | 0.182, 0.713 | lamp hole | 3 | 0.0018 |
| `device.tilt-relay-t.emitter.3` | 0.734, 0.713 | lamp hole | 3 | 0.0034 |
| `device.tilt-relay-t.emitter.4` | 0.868, 0.569 | lamp hole | 3 | 0.0022 |
| `device.tilt-relay-t.emitter.5` | 0.743, 0.254 | lamp hole | 5 | 0.0032 |
| `device.tilt-relay-t.emitter.6` | 0.499, 0.197 | lamp hole | 5 | 0.0087 |
| `device.tilt-relay-t.emitter.7` | 0.783, 0.15 | lamp hole | 5 | 0.0045 |
| `device.tilt-relay-t.emitter.8` | 0.196, 0.33 | lamp hole | 5 | 0.0018 |
| `device.tilt-relay-t.emitter.9` | 0.07, 0.483 | lamp hole | 5 | 0.005 |
| `device.tilt-relay-t.emitter.10` | 0.06, 0.594 | lamp hole | 3 | 0.0017 |
| `device.tilt-relay-t.emitter.12` | 0.216, 0.738 | lamp hole | 3 | 0.0017 |
| `device.tilt-relay-t.emitter.15` | 0.701, 0.738 | lamp hole | 3 | 0.0025 |

These take the place of the confirmed part they act on: `device.left-pop-bumper-coil.effect` (switch.matrix-10.sensor), `device.top-pop-bumper-coil.effect` (switch.matrix-11.sensor), `device.bottom-pop-bumper-coil.effect` (switch.matrix-12.sensor), `device.left-upkicker-coil.effect` (switch.matrix-16.sensor), `device.right-upkicker-coil.effect` (switch.matrix-26.sensor), `device.shield-reset.effect` (switch.matrix-30.sensor), `device.shield-trip.effect` (switch.matrix-30.sensor).

## Checked on the manual's drawing

The plain playfield drawing (last page, without a number) was read by two readers, one after the other, from gridded enlargements of the page and without any table data. Each reading is fitted by 57 controls: inserts and the shooter lane's slot, which the photographs had settled before, and three corners of the drawn board. The front right corner lies under a drawn part, and where its two edges would meet is .022 off, so it takes no part. Left out one at a time, the controls miss by at most 0.013 and 0.0117. A placement counts if the drawing shows the part itself, both readings put it within 0.02 normalized of the published point, and the controls enclose it.

These positions rest on one drawing and the table. All drawings of the manual are one drawing, so its numbered pages are no second source.

| Placement | x, y | Drawn part | Largest offset |
| --- | --- | --- | --- |
| `lamp.matrix-1.emitter` | 0.495166, 0.921337 | the LED, number 1 of the seven on the apron | 0.0071 |
| `lamp.matrix-2.emitter` | 0.540489, 0.909823 | the LED, number 2 of the seven on the apron | 0.0032 |
| `lamp.matrix-3.emitter` | 0.583684, 0.897875 | the LED, number 3 of the seven on the apron | 0.0037 |
| `lamp.matrix-4.emitter` | 0.627649, 0.886579 | the LED, number 4 of the seven on the apron | 0.0025 |
| `lamp.matrix-5.emitter` | 0.67026, 0.874548 | the LED, number 5 of the seven on the apron | 0.0045 |
| `lamp.matrix-6.emitter` | 0.712268, 0.864482 | the LED, number 6 of the seven on the apron | 0.0034 |
| `lamp.matrix-7.emitter` | 0.756514, 0.852611 | the LED, number 7 of the seven on the apron | 0.0032 |
| `lamp.matrix-90.emitter` | 0.227721, 0.156667 | the lamp insert of the upper playboard | 0.0027 |
| `lamp.matrix-91.emitter` | 0.232045, 0.130534 | the lamp insert of the upper playboard | 0.0013 |
| `lamp.matrix-92.emitter` | 0.240126, 0.103501 | the lamp insert of the upper playboard | 0.0024 |
| `lamp.matrix-93.emitter` | 0.309497, 0.148955 | the lamp insert of the upper playboard | 0.0013 |
| `lamp.matrix-94.emitter` | 0.325029, 0.118118 | the lamp insert of the upper playboard | 0.0037 |
| `lamp.matrix-95.emitter` | 0.381091, 0.155379 | the lamp insert of the upper playboard | 0.002 |
| `lamp.matrix-96.emitter` | 0.404632, 0.131763 | the lamp insert of the upper playboard | 0.0021 |
| `lamp.matrix-97.emitter` | 0.428629, 0.107612 | the lamp insert of the upper playboard | 0.0026 |
| `device.left-ramp-flasher.emitter` | 0.207855, 0.341712 | the clear dome at the left ramp (parts list item 13) | 0.0041 |
| `device.right-ramp-flasher.emitter` | 0.795812, 0.522293 | the clear dome on the right rail (parts list item 13) | 0.0065 |
| `device.upper-center-flashers.emitter.1` | 0.473077, 0.185925 | the clear dome at the edge of the upper playboard (parts list item 13) | 0.0015 |
| `device.upper-right-flashers.emitter.1` | 0.89895, 0.386418 | the clear dome beside the billboard (parts list item 13) | 0.004 |
| `device.left-kicking-rubber-coil.effect` | 0.237921, 0.707662 | the end of the kicking arm behind the left rubber | 0.0113 |
| `device.right-kicking-rubber-coil.effect` | 0.678506, 0.707662 | the end of the kicking arm behind the right rubber | 0.0082 |
| `device.castle-motor-relay.effect` | 0.681126, 0.12091 | the centre of the castle's disc | 0.0043 |
| `switch.matrix-36.sensor` | 0.242, 0.060435 | the ring of the wireform over the upkicker of the upper playboard | 0.0057 |
| `device.upper-upkicker-coil.effect` | 0.242, 0.060435 | the ring of the wireform over the upkicker of the upper playboard | 0.0057 |

## Explicit projections

- Switch 34: Projected onto Kicker Slot3, the trough place whose ball the script reports here.
- Solenoid 4: Projected onto the left kicking rubber it drives; the coil has no object of its own.
- Solenoid 5: Projected onto the right kicking rubber it drives; the coil has no object of its own.
- Solenoid 6: Projected onto the drop target it raises; the coil has no object of its own.
- Solenoid 7: Projected onto the drop target it drops; the coil has no object of its own.
- Solenoid 10: Projected onto the hole the script kicks the ball out of; the coil has no object of its own.
- Solenoid 11: Projected onto the hole the script kicks the ball out of; the coil has no object of its own.
- Solenoid 12: Projected onto the hole the script kicks the ball out of; the coil has no object of its own.
- Solenoid 25: Projected onto the castle its motor turns; the relay and the motor have no object of their own.
- Solenoid 28: Projected onto the front end of the trough, from which the script releases balls; the coil has no object of its own.
- Solenoid 29: Projected onto the outhole kicker the script receives drained balls on; the coil has no object of its own.

## Counts

- Placements: 159 (observed 45, validated 114)
- Located input addresses: 25
- Located output bindings: 103
- Inputs with an omitted spatial key: 0
- Outputs with an omitted spatial key: 0
- Inputs with a controlled `cabinet_or_service` record: 13
- Inputs with a controlled `unused` record: 69
- Inputs with a controlled `virtual` record: 1
- Outputs with a controlled `cabinet_or_service` record: 23
- Outputs with a controlled `unused` record: 2
- Outputs with a controlled `virtual` record: 4

## Excluded table objects

- l45, l45b, l46, l46b, l47 and l47b, further lights of the three pop bumper lamps
- Lights F13-F16 and their sprites: the table shows the backbox flashers on the playfield
- Lights and sprites F17-F24 beside the domes and F20b, which draw the glow of the placed flashers, and F21, which stands where a real machine has no socket
- Flasher1-Flasher10, the glow of the back panel's ten bulb covers, and l81a-l81a5; a sprite is a render helper, not a socket
- Kickers sw16, sw26 and Subway's ramps, which only catch and lead the ball

## Blockers

- The mini-playfield: spot target 24, of which the drawing shows the bracket only, and rollover 46, whose slot the drawing has .045 to the left of the table's trigger. Photographs of complete machines from above, fitted as cameras, or a bare upper board would settle them.
- The LEDs 81-87 on the billboard: the drawing has them .011 to .021 off the table's, each nearer to a neighbour's place on it. The billboard stands above the board, so either can be right; two photographs from different sides would settle it.
- Flashers 19 and 20 in the cave and the castle, which no drawing shows; the manual and the ROM count two bulbs for each, and the table has one for 19. Flasher 21 is placed at the board's large hole, whose socket one underside shows; a second machine's underside would settle it. Flasher 22 and the second bulbs of 23 and 24 are on the lightstrip along the rear edge, which photographs show only at an angle.
- Playfield G.I., emitters 1, 11, 13, 14 and 16-28 of the tilt relay (31). At 1 and 13 the hole on the photographs lies about .013 from the one on the table's picture, without an explanation. At 18 the board has a hole as large as a flasher's. The readers found no hole that belongs to 11 and 16, and 14 and 17 lie in openings of the flipper area. 19-28 are on the lightstrip. The manual counts 15 lamps on the playboard, one on the upper playboard and ten on the lightstrip, while the table has eighteen and ten.
- The kicking rubbers' switches (13, 14): each has two contacts and the table one wall. Top spot target 21: the bare board has one slot for the pair of targets and the table two objects.
- Top ramp opto 17, whose number the manual prints on both sides of the castle, and lower trough opto 27 under the playfield, which the table puts at the cave's hole.
- Outhole and trough (33, 34, 28, 29), the shooter (9) and the kicksave (8): the table has virtual objects or the moved part, and the drawing shows none of the coils. Two undersides with their parts legible would settle them; one was found.

## Promotion decision

Every controller address is enumerated with a semantic disposition taken from the ROM's own service tests, the mechanisms are covered, and polarity is settled for every switch by the read path, the ROM's Switch Matrix Test and the known-working script. Promotion to `author_ready` is refused because 45 placements still rest on one community table's geometry alone, so `coverage.missing` is `["spatial_placement"]`.
