# Freddy: A Nightmare on Elm Street (Gottlieb, 1994) spatial review

Status: observed. The machine record stays `partial` at `machines/partial/gottlieb/freddy-a-nightmare-on-elm-street-1994.json`; its spatial dimension stays open because of the 9 blockers below.

The geometry source is the retained `Freddy A Nightmare On Elm Street (Gottlieb 1994).vpx`, SHA-256 `eaf62e3c2851acb110918dfc17ca08d077abed74da0a86771d56136c50d38fb4`. Its embedded script (SHA-256 `959095225bb5aaeb5a75c0d12d638147ea30fe25e59e5ba220113b9d395c5eaf`) binds every controller address as the pinned known-working script does. Bounds are `left=0 top=0 right=952 bottom=2150`; every coordinate is x/952 and y/2150, rounded to at most six places. `evidence/excerpts/gottlieb.freddy-a-nightmare-on-elm-street.1994/vpx-table-objects.md` lists each placed object and its coordinate, and the curator's `verify_retained_table` re-derives every coordinate from the retained extraction.

## Evidence decisions

- Every published coordinate is that of a table object: the one the script binds to the address, or the one on which the part is projected. The script swaps the flashers 18 and 19; their notes say why the definition does not.
- Coils, the trough switch, the boiler door's switches and the outer bullseye, which have no object of their own, are documented projections onto their mechanism's object.
- 105 placements are validated by `tools/freddy_register.py`. The frame is the table's playfield picture, which its makers redrew and which is not made from the scan: the two differ in the printing and by up to .012 in place. Two readers marked the picture and a flat scan of a real bare playfield without table data. Four photographs show four other machines. Each real page is fitted to the picture by inserts, holes, slots and printed details that both show. A placement counts if every mark and the table's object lie within 0.02 normalized of it, if the controls of at least one real page enclose it, and if two readers or two machines show it. A control closer than .02 to the placement takes no part in its check.
- The pictures show where an insert, hole or slot is, not which lamp or switch belongs to it. For lamps that comes from the printed insert, the ROM's names and the script.
- Controls dropped because they missed the fit: on `board-1.jpg` the right glove flipper insert, the right jackpot insert and the soul inserts 2 to 4; on `board-2.jpg` the two flipper bushings and the right jackpot insert; on `board-3.png` the final nightmare insert, which is cut off; on both readings of the scan the printed letter M of ROOM.

## Measured on real playfields

| Placement | x, y | Opening | Real playfields | Checks | Largest offset |
| --- | --- | --- | --- | --- | --- |
| `device.glove-flipper-relay-b.effect` | 0.097, 0.521 | bushing of the flipper's shaft | 1 | 3 | 0.0025 |
| `device.left-and-right-flipper-flashers.emitter.1` | 0.15, 0.791 | lamp hole | 3 | 5 | 0.0144 |
| `device.left-and-right-flipper-flashers.emitter.2` | 0.745, 0.79 | lamp hole | 3 | 5 | 0.0042 |
| `device.left-kicking-rubber.effect` | 0.216, 0.712 | opening of the kicker arm | 3 | 3 | 0.0135 |
| `device.lower-right-ball-gate.effect` | 0.878, 0.512 | slot of the gate | 1 | 3 | 0.0072 |
| `device.pop-bumper-flasher.emitter` | 0.141, 0.281 | insert | 2 | 4 | 0.0084 |
| `device.right-kicking-rubber.effect` | 0.667, 0.711 | opening of the kicker arm | 2 | 2 | 0.0037 |
| `device.tilt-relay-t.emitter.1` | 0.084, 0.045 | lamp hole | 1 | 3 | 0.0049 |
| `device.tilt-relay-t.emitter.14` | 0.205, 0.723 | lamp hole | 3 | 5 | 0.0141 |
| `device.tilt-relay-t.emitter.15` | 0.69, 0.73 | lamp hole | 2 | 2 | 0.0101 |
| `device.tilt-relay-t.emitter.2` | 0.472, 0.019 | lamp hole | 1 | 3 | 0.0058 |
| `device.tilt-relay-t.emitter.6` | 0.07, 0.382 | lamp hole | 2 | 4 | 0.0047 |
| `device.tilt-relay-t.emitter.9` | 0.052, 0.478 | lamp hole | 3 | 5 | 0.007 |
| `device.top-left-ball-gate.effect` | 0.209, 0.053 | slot of the gate | 1 | 3 | 0.003 |
| `lamp.matrix-0.emitter` | 0.437, 0.73 | insert | 3 | 5 | 0.0066 |
| `lamp.matrix-10.emitter` | 0.217, 0.221 | pop bumper | 1 | 3 | 0.0071 |
| `lamp.matrix-11.emitter` | 0.274, 0.322 | pop bumper | 1 | 3 | 0.0055 |
| `lamp.matrix-13.emitter` | 0.765, 0.367 | insert | 2 | 4 | 0.0116 |
| `lamp.matrix-14.emitter` | 0.802, 0.334 | insert | 4 | 6 | 0.0116 |
| `lamp.matrix-15.emitter` | 0.836, 0.3 | insert | 3 | 5 | 0.0125 |
| `lamp.matrix-16.emitter` | 0.872, 0.266 | insert | 1 | 3 | 0.0148 |
| `lamp.matrix-17.emitter` | 0.905, 0.229 | insert | 1 | 3 | 0.0167 |
| `lamp.matrix-23.emitter` | 0.636, 0.38 | insert | 4 | 6 | 0.01 |
| `lamp.matrix-24.emitter` | 0.657, 0.344 | insert | 4 | 6 | 0.008 |
| `lamp.matrix-25.emitter` | 0.68, 0.31 | insert | 3 | 5 | 0.0128 |
| `lamp.matrix-26.emitter` | 0.7, 0.273 | insert | 4 | 6 | 0.0156 |
| `lamp.matrix-27.emitter` | 0.72, 0.233 | insert | 1 | 3 | 0.012 |
| `lamp.matrix-30.emitter` | 0.432, 0.266 | insert | 4 | 6 | 0.0101 |
| `lamp.matrix-31.emitter` | 0.488, 0.252 | insert | 3 | 5 | 0.0123 |
| `lamp.matrix-32.emitter` | 0.535, 0.238 | insert | 3 | 5 | 0.009 |
| `lamp.matrix-33.emitter` | 0.579, 0.224 | insert | 3 | 5 | 0.0061 |
| `lamp.matrix-34.emitter` | 0.236, 0.432 | insert | 4 | 6 | 0.0136 |
| `lamp.matrix-35.emitter` | 0.215, 0.4 | insert | 3 | 5 | 0.0112 |
| `lamp.matrix-36.emitter` | 0.189, 0.361 | insert | 1 | 3 | 0.0107 |
| `lamp.matrix-37.emitter` | 0.164, 0.325 | insert | 3 | 5 | 0.01 |
| `lamp.matrix-40.emitter` | 0.364, 0.777 | insert | 3 | 3 | 0.0049 |
| `lamp.matrix-41.emitter` | 0.417, 0.772 | insert | 3 | 3 | 0.0068 |
| `lamp.matrix-42.emitter` | 0.466, 0.768 | insert | 3 | 3 | 0.0094 |
| `lamp.matrix-43.emitter` | 0.519, 0.774 | insert | 3 | 3 | 0.0144 |
| `lamp.matrix-45.emitter` | 0.227, 0.555 | insert | 5 | 7 | 0.0134 |
| `lamp.matrix-46.emitter` | 0.194, 0.521 | insert | 5 | 7 | 0.0116 |
| `lamp.matrix-47.emitter` | 0.166, 0.484 | insert | 4 | 6 | 0.0103 |
| `lamp.matrix-50.emitter` | 0.537, 0.74 | insert | 4 | 6 | 0.0074 |
| `lamp.matrix-51.emitter` | 0.843, 0.687 | insert | 3 | 5 | 0.0096 |
| `lamp.matrix-52.emitter` | 0.779, 0.664 | insert | 3 | 5 | 0.0095 |
| `lamp.matrix-53.emitter` | 0.678, 0.573 | insert | 1 | 3 | 0.0098 |
| `lamp.matrix-54.emitter` | 0.943, 0.52 | insert | 1 | 3 | 0.0039 |
| `lamp.matrix-55.emitter` | 0.448, 0.459 | insert | 1 | 3 | 0.0119 |
| `lamp.matrix-56.emitter` | 0.502, 0.427 | insert | 1 | 3 | 0.0066 |
| `lamp.matrix-57.emitter` | 0.546, 0.401 | insert | 1 | 3 | 0.0101 |
| `lamp.matrix-60.emitter` | 0.336, 0.739 | insert | 5 | 7 | 0.0092 |
| `lamp.matrix-61.emitter` | 0.042, 0.706 | insert | 3 | 4 | 0.0061 |
| `lamp.matrix-62.emitter` | 0.107, 0.675 | insert | 4 | 6 | 0.0114 |
| `lamp.matrix-63.emitter` | 0.197, 0.618 | insert | 4 | 6 | 0.0117 |
| `lamp.matrix-65.emitter` | 0.484, 0.33 | insert | 4 | 6 | 0.0111 |
| `lamp.matrix-66.emitter` | 0.422, 0.303 | insert | 1 | 3 | 0.0105 |
| `lamp.matrix-67.emitter` | 0.361, 0.27 | insert | 1 | 3 | 0.0158 |
| `lamp.matrix-70.emitter` | 0.526, 0.294 | insert | 4 | 6 | 0.0087 |
| `lamp.matrix-71.emitter` | 0.591, 0.273 | insert | 4 | 6 | 0.0091 |
| `lamp.matrix-72.emitter` | 0.666, 0.182 | insert | 4 | 6 | 0.0106 |
| `lamp.matrix-73.emitter` | 0.545, 0.124 | insert | 1 | 3 | 0.0082 |
| `lamp.matrix-74.emitter` | 0.492, 0.065 | insert | 1 | 3 | 0.0137 |
| `lamp.matrix-75.emitter` | 0.642, 0.522 | insert | 1 | 3 | 0.0055 |
| `lamp.matrix-85.emitter` | 0.513, 0.645 | insert | 3 | 5 | 0.0082 |
| `lamp.matrix-86.emitter` | 0.594, 0.645 | insert | 4 | 6 | 0.0057 |
| `lamp.matrix-87.emitter` | 0.673, 0.643 | insert | 4 | 6 | 0.0061 |
| `lamp.matrix-91.emitter` | 0.437, 0.7 | insert | 5 | 7 | 0.0074 |
| `lamp.matrix-92.emitter` | 0.437, 0.673 | insert | 5 | 7 | 0.0077 |
| `lamp.matrix-93.emitter` | 0.439, 0.642 | insert | 5 | 7 | 0.0065 |
| `lamp.matrix-94.emitter` | 0.439, 0.612 | insert | 5 | 7 | 0.0074 |
| `lamp.matrix-95.emitter` | 0.437, 0.583 | insert | 5 | 7 | 0.0073 |
| `lamp.matrix-96.emitter` | 0.438, 0.549 | insert | 5 | 7 | 0.0055 |
| `lamp.matrix-97.emitter` | 0.437, 0.517 | insert | 4 | 6 | 0.0063 |
| `switch.matrix-10.sensor` | 0.217, 0.221 | pop bumper | 3 | 5 | 0.0163 |
| `switch.matrix-100.sensor` | 0.816, 0.045 | hole to the boiler's subway | 1 | 3 | 0.0122 |
| `switch.matrix-102.sensor` | 0.037, 0.772 | slot | 5 | 7 | 0.0091 |
| `switch.matrix-103.sensor` | 0.841, 0.74 | slot | 4 | 6 | 0.0152 |
| `switch.matrix-104.sensor` | 0.313, 0.233 | hole behind the target | 3 | 5 | 0.0137 |
| `switch.matrix-105.sensor` | 0.944, 0.089 | hole behind the target | 1 | 3 | 0.0103 |
| `switch.matrix-106.sensor` | 0.433, 0.216 | target face | 2 | 2 | 0.0108 |
| `switch.matrix-107.sensor` | 0.492, 0.201 | target face | 2 | 2 | 0.0166 |
| `switch.matrix-11.sensor` | 0.274, 0.322 | pop bumper | 3 | 5 | 0.0129 |
| `switch.matrix-110.sensor` | 0.789, 0.109 | slot of the boiler door | 1 | 3 | 0.0083 |
| `switch.matrix-14.sensor` | 0.061, 0.354 | hole behind the target | 1 | 3 | 0.0129 |
| `switch.matrix-15.sensor` | 0.89, 0.161 | hole behind the target | 1 | 3 | 0.0098 |
| `switch.matrix-16.sensor` | 0.763, 0.552 | hole behind the target | 3 | 5 | 0.0117 |
| `switch.matrix-20.sensor` | 0.107, 0.431 | upkicker hole | 1 | 3 | 0.0074 |
| `switch.matrix-21.sensor` | 0.104, 0.082 | upkicker hole | 1 | 3 | 0.0088 |
| `switch.matrix-27.sensor` | 0.341, 0.366 | slot of the drop target bank | 1 | 3 | 0.0057 |
| `switch.matrix-80.sensor` | 0.325, 0.128 | upkicker hole | 1 | 3 | 0.0025 |
| `switch.matrix-92.sensor` | 0.139, 0.72 | slot | 5 | 7 | 0.0066 |
| `switch.matrix-93.sensor` | 0.753, 0.721 | slot | 4 | 6 | 0.0149 |
| `switch.matrix-94.sensor` | 0.152, 0.583 | hole behind the target | 5 | 7 | 0.0104 |
| `switch.matrix-95.sensor` | 0.684, 0.138 | hole behind the target | 4 | 6 | 0.0119 |
| `switch.matrix-96.sensor` | 0.401, 0.223 | target face | 2 | 2 | 0.0113 |
| `switch.matrix-97.sensor` | 0.463, 0.208 | target face | 2 | 2 | 0.0119 |

These take the place of the confirmed part they act on: `device.top-pop-bumper.effect` (switch.matrix-10.sensor), `device.bottom-pop-bumper.effect` (switch.matrix-11.sensor), `device.left-kicking-target.effect` (switch.matrix-14.sensor), `device.right-kicking-target.effect` (switch.matrix-15.sensor), `device.top-left-upkicker.effect` (switch.matrix-21.sensor), `device.freddy-s-head-upkicker.effect` (switch.matrix-80.sensor), `device.bottom-left-upkicker.effect` (switch.matrix-20.sensor), `device.drop-target-bank-reset.effect` (switch.matrix-27.sensor), `device.boiler-door-motor.effect` (switch.matrix-110.sensor).

## Explicit projections

- Switch 22: Projected onto the kicker the script releases balls from; the trough and its switch have no object of their own.
- Switch 24: Projected onto the front of the boiler door whose closed end it reports; the switch stands at the door's motor under the playfield and has no object of its own.
- Switch 26: Projected onto the one target whose outer plate it is; the table's own wall for it stands beside that target.
- Switch 34: Projected onto the front of the boiler door whose open end it reports; the switch stands at the door's motor under the playfield and has no object of its own.
- Switch 80: Projected onto the kicker at the end of the subway from the boiler, at the head upkicker's hole; the script's ball stack has no object of its own.
- Solenoid 3: Projected onto the left kicking rubber it drives; the coil has no object of its own.
- Solenoid 4: Projected onto the right kicking rubber it drives; the coil has no object of its own.
- Solenoid 5: Projected onto the kicking target it drives; the coil has no object of its own.
- Solenoid 6: Projected onto the kicking target it drives; the coil has no object of its own.
- Solenoid 9: Projected onto the shooter lane rollover, where the ball it kicks lies; the table's impulse plunger is at the same place.
- Solenoid 12: Projected onto the hole the script kicks the ball out of; the coil has no object of its own.
- Solenoid 13: Projected onto the kicker at the end of the subway from the boiler, at the head upkicker's hole; the coil has no object of its own.
- Solenoid 14: Projected onto the hole the script kicks the ball out of; the coil has no object of its own.
- Solenoid 16: Projected onto the middle one of the three drop targets it raises; the coil has no object of its own.
- Solenoid 24: Projected onto the front of the boiler door it moves; the motor stands under the playfield and has no object of its own.
- Solenoid 25: Projected onto the pivot of the glove flipper it enables; the relay has no object of its own.
- Solenoid 28: Projected onto the kicker the script releases balls from; the coil has no object of its own.
- Solenoid 29: Projected onto the outhole kicker the script receives drained balls on; the coil has no object of its own.

## Counts

- Placements: 146 (observed 41, validated 105)
- Located input addresses: 34
- Located output bindings: 94
- Inputs with an omitted spatial key: 0
- Outputs with an omitted spatial key: 10
- Inputs with a controlled `cabinet_or_service` record: 15
- Inputs with a controlled `unused` record: 58
- Inputs with a controlled `virtual` record: 1
- Outputs with a controlled `cabinet_or_service` record: 5
- Outputs with a controlled `unused` record: 19
- Outputs with a controlled `virtual` record: 4

## Excluded table objects

- The second lights l<n>a of the inserts, l10In, l11In and l<n>d of the Freddy Meter, which follow the bound lights at the same places
- Further lights of the collection GI without a modelled bulb, or outside the playfield (cards, apron, glove and launch button lights), which only add to the picture
- GILeft6, which doubles GILeft10, and GIRight3GIB1 and GIRight3GIB2, which the script does not switch with the others or which double a neighbour
- Flasher objects, F17Lint, F19Lint, F17L, F19L, FLaneL12, FLaneL2, F25L1, Flash21 and Flash22b, which are render helpers beside the placed part
- Wall sw26, beside the target of which it is the outer plate

## Blockers

- Freddy Meter (lamps 103-107 and 113-117): no position is published. The table's ten lights stand 12 units behind its rear edge, while camera fits of two photographs put the meter in front of it, at x .49 to .91 and y .095 to .126, and differ from the table and from each other by up to .05. A second machine photographed from two heights with enough of the rear playfield in view would settle them.
- Sleep/awake LEDs (3-7): the board stands upright above the playfield. The manual's parts drawing places the five LEDs up to .03 from the table's lights, which all lie at one point. The original drawing, or a machine from two heights, would settle them.
- Flashers 18, 20, 21, 22 and 23: the two domes, the two bulbs in the head, the two on the boiler and the one in the house stand above the board, and the table's light for the boiler is one in its middle where the machine has two at its sides. Photographs of one machine's rear from two heights, with twelve or more known points each, would settle them.
- The front of the playfield: trough and outhole (22, 23, 28, 29), shooter lane rollover and kicker (25, coil 9), kick save (7) and claw (8). The scan ends before the apron, and the table's claw lies .02 behind the four slots of the real board. An underside taken square from below, with its harness tied back, would settle them.
- Kicking rubbers' contacts (12, 13): two leaf contacts stand behind each rubber, and the table has one wall for both.
- The outer two drop targets (17, 37), whose place in the bank's one slot the table has .02 to .03 off; the outer bullseye (26), which shares the inner target's object; the top left lane opto (90), a pair of openings of which the table has the middle; and the jaw (15).
- The boiler door's two micro switches (24, 34), which are placed at the door and not at the motor below it.
- Lamps 76 and 77, whose inserts are almost black on the scan, so that the two readers disagree about them. A lit machine photographed from above would settle them.
- Playfield G.I., emitters 3, 4, 5, 7, 8, 10, 11, 12, 13, 16 and 17 of the tilt relay (31): the table's light has no socket of the real board within .02, or only the scan's rim shows one. The real board has further sockets for which the table has no light, for example at (.063, .121), (.321, .205), (.174, .803) and (.706, .799).

## Promotion decision

Every controller address is enumerated with a semantic disposition taken from the ROM's own service tests, the mechanisms are covered, and polarity is settled for every switch by the read path, the ROM's Switch Matrix Test and the known-working script. Promotion to `author_ready` is refused because 41 placements still rest on one community table's geometry, so `coverage.missing` is `["spatial_placement"]`.
