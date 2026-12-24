# Black Knight 2000 (Williams, 1989) spatial review

Status: author_ready.

Geometry comes from the retained known-working Flupper 1.1 table (SHA-256 `98ffb10a95b9a584bca9d11dd2da1bce7fca42108f1082d8ebf616efc0d2c7ba`), whose embedded script (SHA-256 `955bc5ba128b3be1cbab9e7d3afab87389195c76b63185c406477240a880b21d`) is the runtime authority. Exact bounds are `left=0 top=0 right=954 bottom=2052`; every coordinate is x/954 and y/2052. The retained table models the split-level playfield in one x/y frame. Its coordinates are checked, corrected and completed with a register of photographs, a scan and the manual's drawings, and with the numbered callouts of the manual's location drawings.

## Evidence decisions

- Coin chutes follow the switches list, the ROM and the cabinet wiring drawing (4 right, 6 left) over the matrix table's reversed pair.
- Drawbridge targets follow the matrix and list (33 upper, 34 middle, 35 lower), which the retained table's DBTrgt1-3 walls agree with; the ROM numbers them UPPER TARGET 3, 2, 1 for 33, 34, 35.
- Jet bumpers: switches 17/19/21 and coils 17/19/21 are the left, right and lower bumpers; the retained table's Bumper1/2/3 are the same left-to-right order and the script pulses 17, 19 and 21 from them.
- Speaker-panel R-A-N-S-O-M lamps (1-4, 6, 7), the insert-board G.I. (9), the knocker (14) and the A/C relay (12) take controlled non-playfield records.
- G.I. strings 10 and 11 are placed at the nineteen and eleven sockets that the photographed boards show; the table's nine lights without a socket are retired.

## Photo register

| Page | Picture | Controls | Largest residual | Largest leave-one-out error |
| --- | --- | --- | --- | --- |
| lower-picture | the retained table's lower playfield picture | 0 | frame | frame |
| upper-picture | the retained table's upper playfield picture | 0 | frame | frame |
| lower-scan | flat scan of a bare lower board, a stitched image in the contributor's resource collection | 30 | 0.0127 | 0.0159 |
| lower-bare | Pinside post 2549965, picture 4: bare lower board from above | 30 | 0.0064 | 0.0085 |
| upper-bare | Pinside post 2549965, picture 6: bare upper board from above | 30 | 0.0122 | 0.0172 |
| lower-stripped | Pinside post 8890774, picture 2: stripped lower playfield with its bulbs in place | 30 | 0.0111 | 0.0145 |
| lower-built | Pinside post 8894616, picture 4: the same lower playfield rebuilt | 28 | 0.005 | 0.0063 |
| upper-stripped | Pinside post 8894612, picture 2: stripped upper playfield with its bulbs in place | 17 | 0.0067 | 0.0291 |
| upper-built | Pinside post 8894612, picture 1: the same upper playfield rebuilt | 13 | 0.0075 | 0.015 |
| third-front | Pinside post 5287663, picture 2: upper playfield from its front edge | 19 | 0.0049 | 0.0085 |
| below-front | Pinside post 2397103, picture 12: wired underside of the lower playfield, front half | 21 | 0.0158 | 0.024 |
| below-middle | Pinside post 2397103, picture 13: the same underside, middle | 29 | 0.0111 | 0.012 |
| below-upper-1 | Pinside post 8398956, picture 1: wired underside of the upper playfield | 30 | 0.0088 | 0.0094 |
| below-upper-2 | Pinside post 2778263, picture 1: wired underside of another upper playfield | 30 | 0.0139 | 0.0148 |
| drawing-lower | Operations Manual PDF page 70 (printed 66), Lower Playfield Switches drawing, 300 dpi | 30 | 0.0069 | 0.0077 |
| drawing-upper | Operations Manual PDF page 75 (printed 71), Upper Playfield Solenoids/Flashers drawing, 300 dpi | 30 | 0.0078 | 0.0095 |
| lower-bare-front | Pinside post 2549965, picture 3: front end of the bare lower board | 25 | 0.0076 | 0.0092 |

133 placements are measured, each confirmed on another picture within 0.035; 124 of them lie among the controls of two pictures.

## Positions beyond the controls

- device.lpf-ramp-flasher.emitter: two boards agree within 0.004; lower-scan: 0.0097 beyond its controls, 2 controls held out over 0.0693, worst error 0.0096; lower-bare: 0.0097 beyond its controls, 2 controls held out over 0.0269, worst error 0.0061.
- device.outhole-kicker.effect: two boards agree within 0.0088; lower-stripped: 0.1008 beyond its controls, 3 controls held out over 0.2026, worst error 0.0161; lower-bare-front: 0.0659 beyond its controls, 9 controls held out over 0.1509, worst error 0.0102.
- device.right-eject-and-upper-flipper-flashers.emitter.2: two boards agree within 0.002; upper-bare: 0 beyond its controls, largest leave-one-out error 0.0172; upper-built: 0.112 beyond its controls, 4 controls held out over 0.2612, worst error 0.0091.
- device.upf-big-blue-bolt-flasher.emitter: two boards agree within 0.0005; below-upper-1: 0 beyond its controls, largest leave-one-out error 0.0094; below-upper-2: 0.0403 beyond its controls, 2 controls held out over 0.3407, worst error 0.01.
- switch.matrix-10.sensor: two boards agree within 0.0088; lower-stripped: 0.1008 beyond its controls, 3 controls held out over 0.2026, worst error 0.0161; lower-bare-front: 0.0659 beyond its controls, 9 controls held out over 0.1509, worst error 0.0102.
- switch.matrix-13.sensor: two boards agree within 0.0089; lower-stripped: 0 beyond its controls, largest leave-one-out error 0.0145; below-front: 0.0096 beyond its controls, 2 controls held out over 0.0602, worst error 0.0145.

## Location drawings

| Drawing | Controls | Largest leave-one-out control error | Callouts that agree |
| --- | --- | --- | --- |
| Operations Manual PDF page 73 (printed 69): Lower Playfield Lamps | 12 | 0.0059 | 24 |
| Operations Manual PDF page 77 (printed 73): Lower Playfield Solenoids/Flashers | 12 | 0.0051 | 13 |
| Operations Manual PDF page 70 (printed 66): Lower Playfield Switches | 12 | 0.0052 | 14 |
| Operations Manual PDF page 75 (printed 71): Upper Playfield Parts | 8 | 0.0109 | 5 |
| Operations Manual PDF page 75 (printed 71): Upper Playfield Solenoids/Flashers | 9 | 0.0101 | 5 |
| Operations Manual PDF page 76 (printed 72): Upper Playfield Switches | 8 | 0.0088 | 15 |

- Callout 14, "Jet Bumper (3)", has one balloon whose leader the drawing carries on from the right bumper to the hubs of the other two; the reader gave its first end and described the rest, so the other two hubs are entered at the bumper centres the reader measured. The balloon for item 1 is lettered "U1".

## Retired placements

- device.upf-g-i-relay.emitter.8: the table's light GI12 has no socket on any photographed board.
- device.upf-g-i-relay.emitter.16: the table's light GI6 has no socket on any photographed board.
- device.upf-g-i-relay.emitter.17: the table's light GI7 has no socket on any photographed board.
- device.upf-g-i-relay.emitter.19: the table's light GI31 has no socket on any photographed board.
- device.upf-g-i-relay.emitter.20: the table's light GI32 has no socket on any photographed board.
- device.upf-g-i-relay.emitter.22: the table's light GI33 has no socket on any photographed board.
- device.upf-g-i-relay.emitter.23: the table's light GI34 has no socket on any photographed board.
- device.lpf-g-i-relay.emitter.8: the table's light GI18 has no socket on any photographed board.
- device.lpf-g-i-relay.emitter.9: the table's light GI20 has no socket on any photographed board.

## Explicit projections

- pinmame.input.switch 16: UP (Motor Targets) is a roller snap-action switch (5647-12073-06, item 6 of Motor Assembly B-12465) that the motor cam (item 4, A-12463) closes at one end of the drawbridge targets' travel; it sits on the motor assembly under the upper playfield.
- pinmame.input.switch 18: The slingshot switch pair (A-4834-H; A-11538-1, "Paired Kicker Actuating Sw") is inside the kicker; anchored at the drag-point centroid of the retained LSling wall.
- pinmame.input.switch 20: Anchored at the drag-point centroid of the retained RSling wall.
- pinmame.input.switch 24: DOWN (Motor Targets) is the second roller snap-action switch (5647-12073-06, item 6 of Motor Assembly B-12465) that the same motor cam (item 4, A-12463) closes at the other end.
- pinmame.input.switch 33: Anchored at the drag-point centroid of the retained DBTrgt1 wall, the table's upper drawbridge target.
- pinmame.input.switch 34: Anchored at the drag-point centroid of the retained DBTrgt2 wall, the middle drawbridge target.
- pinmame.input.switch 35: Anchored at the drag-point centroid of the retained DBTrgt3 wall, the lower drawbridge target.
- pinmame.input.switch 40: The Right Eject Hole switch (5647-12073-10) closes in the eject hole; anchored at the retained REject kicker, which the script closes 40 from.
- pinmame.input.switch 47: The Ball Popper switch (A-11658, a switch and diode assembly under the popper cap) closes in the popper; anchored at the retained BallPopper1 kicker, which the script closes 47 from.
- pinmame.output.solenoid 3: Left Drop Target Reset placed on the middle target (sw5) of the bank it resets.
- pinmame.output.solenoid 4: Right Drop Target Reset placed on the middle target (sw2) of the bank it resets.
- pinmame.output.solenoid 16: Motor Targets relay placed on the middle drawbridge-target wall (DBTrgt2), over the target bank's slot, that the table's motor model moves.

## Counts

- Placements: 161
- Located input addresses: 44
- Located output bindings: 83
- Unresolved records: 0
- Inputs with a controlled `cabinet_or_service` record: 17
- Inputs with a controlled `dip_switch` record: 1
- Inputs with a controlled `internal_nonvisual` record: 1
- Inputs with a controlled `unused` record: 14
- Outputs with a controlled `cabinet_or_service` record: 8
- Outputs with a controlled `internal_nonvisual` record: 1
- Outputs with a controlled `unused` record: 2
- Outputs with a controlled `virtual` record: 20

## Retained evidence

- Extraction manifest `external:pinmame-vpx-sources/williams/black-knight-2000-1989/extracted-vpxtool.manifest.json`, SHA-256 `2e49d7c77422ed9e19133163172aa28bd1e18df6b36c03be69fd68835303a764`, 842 files, 47134919 bytes.
- Manual SHA-256 `4d9225b61d86072eaaeb8a6a1b2dd2365f1d25442641b9908a1cd1f8deff00b3`; committed excerpts under `evidence/excerpts/williams.black-knight-2000.1989/`.
- Runtime evidence `evidence/runtime/system-11/black-knight-2000-l4-service-and-mechanisms.json`.
- `external:pinmame-review-artifacts/williams.black-knight-2000.1989/photos/`, manifest SHA-256 `a745dc8128ced0d0b2b7ee875f5a63116d3b72bc3e65d08df92cdbd4c5fc6cb1`.
- `external:pinmame-review-artifacts/williams.black-knight-2000.1989/scan/`, manifest SHA-256 `f5ce4da3296fd99f0e8fec74cf4ef075e230fd4e5d1540401940831bc03cf861`.
- `external:pinmame-review-artifacts/williams.black-knight-2000.1989/placement-reads/`, manifest SHA-256 `d37cad51519aa3eb3a9756efd74536102c5a8bebf3688c802c109d99c84e839a`.
