# Galaxy (Stern, 1980) spatial review

**Author ready.** Every playfield device has a validated placement, each checked on photographs of real machines.

The geometry source is the retained `Galaxy (Stern 1980).vpx` (bord, version 1.2) at SHA-256 `5c457aaea7ea8cab3bbe9900756cd90eaa0461413aeea9e3a5e756f21ede77fd`; its embedded script is byte-identical to the pinned known-working corpus script (SHA-256 `ac7e8751a2f26307a8d2ddd9a74c64af944b32aef8f2ddf896c1eab13d2856e4`). Exact playfield bounds are left 0, top 0, right 952, bottom 1974, and every canonical coordinate is x/952 and y/1974 rounded to six decimal places. Coordinate convention: x=0 left, x=1 right; y=0 rear/backglass, y=1 apron, in normalized VPX/player view.

## Evidence decisions

- The script's bindings choose each switch's and coil's object. Each lamp is placed on the bulb light (`L<n>a`) under the insert the script drives from its address, never on the insert overlay.
- The switch, lamp and solenoid assignments agree between the script, this game's lamp lists and the ROM; no table binding defect was found.
- The table's playfield picture is a flat scan of a bare board. Six photographs of five machines are fitted to it and to the inserts, and their sockets, holes, slots and parts were read without the table's coordinates, except the kicker-lane wire on top-156360-1, which was measured with the table's position known.
- A checked table coordinate stays as it is. Where the table has only a stand-in, the measured part is used: `device.ball-kicker.effect`, `device.left-slingshot.effect`, `device.right-slingshot.effect`, `switch.left-slingshot.sensor`, `switch.left-slingshot.sensor.front`, `switch.outhole.sensor`, `switch.right-slingshot.sensor`, `switch.right-slingshot.sensor.front`.
- General illumination: 26 bulbs were found on the photographs. The lights of the table's `GI1` collection stand at the same 26 spots.

## Photograph fits

| Photograph | Controls | Largest residual | Largest error of a control left out |
| --- | ---: | ---: | ---: |
| top-156360-1 | 77 | 0.0122 | 0.0138 |
| top-156360-2 | 67 | 0.0059 | 0.0066 |
| top-164559 | 44 | 0.0048 | 0.0061 |
| underside-123910 | 63 | 0.0201 | 0.0216 |
| underside-34080 | 82 | 0.0115 | 0.0118 |
| underside-7378887 | 107 | 0.0142 | 0.0175 |

The limit between a measurement and each of its checks is 0.02 of the playfield. The largest offset from a table coordinate is 0.0187, at a slingshot wall that stands in for its coil; between two readings it is 0.0138.

## Explicit projections

- pinmame.input.switch 4: Placed at the mean of the drop-target wall's own drag points, the target face the script drops; the leaf switch under the bank has no object.
- pinmame.input.switch 9: Placed at the mean of the drop-target wall's own drag points, the target face the script drops.
- pinmame.input.switch 10: Placed at the mean of the drop-target wall's own drag points, the target face the script drops.
- pinmame.input.switch 11: Placed at the mean of the drop-target wall's own drag points, the target face the script drops.
- pinmame.input.switch 15: Two leaf switches in parallel, one on each side of the kicker arm, placed on the holes of the bare board their blades come up through. The two outer holes of the slingshot hold illumination bulbs.
- pinmame.input.switch 16: Two leaf switches in parallel, one on each side of the kicker arm, placed on the holes of the bare board their blades come up through. The two outer holes of the slingshot hold illumination bulbs.
- pinmame.input.switch 18: One placement per star, on the two triggers the script binds to this address (sw18 left of centre, sw18a at the centre between the lower lanes).
- pinmame.input.switch 33: A bent wire crosses the open out-hole and works a leaf switch below the board; the placement is the middle of that wire, measured on a photograph of the bare front end. The table models no such switch, only its Drain kicker at the left end of the opening.
- pinmame.output.solenoid 1: Placed on the opening of the bare board through which the coil's arm reaches the rubber; the coil hangs under it.
- pinmame.output.solenoid 2: Placed on the opening of the bare board through which the coil's arm reaches the rubber; the coil hangs under it.
- pinmame.output.solenoid 4: Projected onto the 4-bank it resets: the mean of the table's own four drop-target walls. The reset coil sits under the bank and has no object.
- pinmame.output.solenoid 5: Placed on the wide front end of the lane's slot, where the coil's arm comes up through the board; the table's kicker `kicker` is the ball's rest position just behind it.
- pinmame.output.solenoid 8: Placed on the saucer's switch trigger, the pocket the coil ejects from; the table's saucer has no separate kicker object.
- pinmame.output.solenoid 9: Projected onto the red drop target it knocks down: its own coil sits under that target and has no object.
- pinmame.output.solenoid 10: Projected onto the blue drop target it knocks down.
- pinmame.output.solenoid 11: Placed on the table's Drain kicker, at the left end of the out-hole's opening, where the kicker's arm rests. The coil itself lies on top of the board under the apron, to the right of the opening.
- pinmame.output.solenoid 13: Projected onto the yellow drop target it knocks down.
- pinmame.output.solenoid 14: Projected onto the black drop target it knocks down.
- physical.input.direct 1: Placed on the left flipper pivot: the end-of-stroke contact is mounted on its flipper assembly.
- physical.input.direct 2: Placed on the right flipper pivot: the end-of-stroke contact is mounted on its flipper assembly.

## Counts

- Placements: 122 (122 validated) on 93 records
- Records with a controlled `cabinet_or_service` record: 28
- Records with a controlled `dip_switch` record: 32
- Records with a controlled `internal_nonvisual` record: 1
- Records with a controlled `unused` record: 19
- Records with a controlled `virtual` record: 2
- Records with no spatial key: 0 (none)

## Excluded table objects

- l<n> insert overlays, l<n>z and l27c glows: render helpers drawn over or under the inserts; every lamp is placed on its bulb light L<n>a (and L27b) instead
- Flashers and the VR backglass objects: render helpers. Of the GI1 collection one light at each of its 26 spots is used, checked against its socket on photographs; the others are second glows within 7 units of it
- Gate1, Gate2: the two passive gates of the mechanism record, carrying no controller binding; Gate7 is a hidden gate in the shooter lane
- Drain: the table's ball-collection kicker, used only as the point of the out-hole kicker, whose arm rests there

## Promotion decision

The record is `author_ready`: every placement has a second source that could have disagreed, every measurement is enclosed by its controls, and no conflict is open.

## Retained evidence

- Extraction manifest `external:pinmame-vpx-sources/stern/galaxy-1980/bord-1.2/Galaxy (Stern 1980)/manifest.json`, SHA-256 `ebdb7074712c2457cdad50a8e4bea5b9bfac641f59aae6cd10462edccc122446`, 1292 files, 123292884 bytes.
- Photographs at `external:pinmame-review-artifacts/galaxy-1980/photos`, manifest SHA-256 `d821c81df2427d574a7076f6774d752ac7993c1260d499e1bdeb1e123be00740`, and the readings at `external:pinmame-review-artifacts/galaxy-1980/placement-reads`, manifest SHA-256 `94a911b6a6b2922e9dd3c5bcecf775afc0bb84ae608805678d6e2d107ca2a0fc`. Pixel reads and controls: `tools/seeds/stern/galaxy-1980-photo-register.json`.
- Object-centre dump of every extracted game item at `external:pinmame-review-artifacts/galaxy-1980/bord-1.2-geometry.tsv`.
