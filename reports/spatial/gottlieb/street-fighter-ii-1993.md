# Street Fighter II (Gottlieb, 1993) spatial review

Status: observed. The machine record stays `partial` at `machines/partial/gottlieb/street-fighter-ii-1993.json`; its spatial dimension stays open because of the 7 blockers below.

The geometry source is the retained `Street Fighter II (Gottlieb 1993) VPW 1.1.vpx`, SHA-256 `c53df537c0f1fdca2a43fa2a6363bfe961cc5a2fa0df176bb0714011c1286d28`. Its embedded script (SHA-256 `ced68eba6a6e09e6c0664c2e77fe829308b225991240fcd6cd775ad10136893b`) binds every controller address as the pinned known-working script does. Bounds are `left=0 top=0 right=952 bottom=2162`; every coordinate is x/952 and y/2162, rounded to at most six places. `evidence/excerpts/gottlieb.street-fighter-ii.1993/vpx-table-objects.md` lists each placed object and its coordinate, and the curator's `verify_retained_table` re-derives every coordinate from the retained extraction.

## Evidence decisions

- Every published coordinate is that of a table object: the one the script binds to the address, or for 20 and 30 the one that bears the number. The script swaps these two; their notes say why the definition does not.
- Coils, the trough switch and the two car switches, which have no object of their own, are documented projections onto their mechanism's object.
- 51 placements are validated by `tools/street_fighter_ii_register.py`. Four photographs show one complete machine from above, rear to front, and one its underside. Each is fitted to the table's playfield picture by the inserts, holes and slots that both show and by patches of printed artwork matched between them. Two readers marked every photograph without table data. A placement counts if every mark and the table's object lie within 0.02 normalized of it, if both readers marked it on at least one photograph, and if the controls of at least one photograph enclose it. A control closer than .02 to the placement takes no part in its check.
- The photographs show where an insert or slot is, not which lamp or switch belongs to it. For lamps that comes from the printed insert, the ROM's names and the script.
- The retained table's playfield picture is baked into a perspective texture. `playfield-picture.png` is that texture warped back onto the table's plane; the photographs' README.md gives the matrix.
- Controls dropped because they missed the fit: the upper right green insert on `top-1.jpg`, GUILE and its DOUBLE there for the second reader, the left upkicker's hole on `top-2.jpg` and `top-3.jpg`, and three openings on the underside. `underside-2.jpg` gave too few controls and is not used.
- All five photographs show one machine. So no position outside their controls is accepted.

## Measured on a real machine

| Placement | x, y | Opening | Checks | Largest offset |
| --- | --- | --- | --- | --- |
| `lamp.matrix-0.emitter` | 0.454, 0.847 | insert | 3 | 0.0057 |
| `lamp.matrix-10.emitter` | 0.055, 0.666 | insert | 5 | 0.0036 |
| `lamp.matrix-11.emitter` | 0.127, 0.666 | insert | 3 | 0.0042 |
| `lamp.matrix-12.emitter` | 0.78, 0.666 | insert | 3 | 0.006 |
| `lamp.matrix-13.emitter` | 0.852, 0.667 | insert | 5 | 0.0049 |
| `lamp.matrix-14.emitter` | 0.453, 0.761 | insert | 5 | 0.0032 |
| `lamp.matrix-15.emitter` | 0.284, 0.63 | insert | 5 | 0.0037 |
| `lamp.matrix-16.emitter` | 0.244, 0.6 | insert | 5 | 0.0031 |
| `lamp.matrix-17.emitter` | 0.203, 0.567 | insert | 5 | 0.0072 |
| `lamp.matrix-20.emitter` | 0.63, 0.651 | insert | 5 | 0.005 |
| `lamp.matrix-21.emitter` | 0.669, 0.622 | insert | 6 | 0.0057 |
| `lamp.matrix-22.emitter` | 0.703, 0.594 | insert | 7 | 0.0046 |
| `lamp.matrix-23.emitter` | 0.746, 0.562 | insert | 5 | 0.0021 |
| `lamp.matrix-24.emitter` | 0.659, 0.552 | insert | 4 | 0.0123 |
| `lamp.matrix-25.emitter` | 0.678, 0.522 | insert | 5 | 0.0024 |
| `lamp.matrix-26.emitter` | 0.708, 0.492 | insert | 5 | 0.0063 |
| `lamp.matrix-30.emitter` | 0.539, 0.419 | insert | 5 | 0.0136 |
| `lamp.matrix-31.emitter` | 0.545, 0.445 | insert | 5 | 0.0144 |
| `lamp.matrix-32.emitter` | 0.472, 0.394 | insert | 7 | 0.0054 |
| `lamp.matrix-33.emitter` | 0.536, 0.373 | insert | 6 | 0.0117 |
| `lamp.matrix-34.emitter` | 0.601, 0.352 | insert | 5 | 0.0038 |
| `lamp.matrix-35.emitter` | 0.59, 0.256 | insert | 4 | 0.0165 |
| `lamp.matrix-40.emitter` | 0.118, 0.374 | insert | 4 | 0.0057 |
| `lamp.matrix-41.emitter` | 0.099, 0.34 | insert | 5 | 0.0049 |
| `lamp.matrix-43.emitter` | 0.354, 0.323 | insert | 5 | 0.0027 |
| `lamp.matrix-44.emitter` | 0.333, 0.289 | insert | 5 | 0.0024 |
| `lamp.matrix-45.emitter` | 0.314, 0.255 | insert | 5 | 0.003 |
| `lamp.matrix-46.emitter` | 0.475, 0.329 | insert | 5 | 0.0049 |
| `lamp.matrix-47.emitter` | 0.609, 0.298 | insert | 5 | 0.0077 |
| `lamp.matrix-50.emitter` | 0.31, 0.422 | insert | 5 | 0.0026 |
| `lamp.matrix-51.emitter` | 0.289, 0.39 | insert | 7 | 0.004 |
| `lamp.matrix-52.emitter` | 0.272, 0.359 | insert | 5 | 0.0025 |
| `lamp.matrix-54.emitter` | 0.421, 0.193 | insert | 5 | 0.0043 |
| `lamp.matrix-57.emitter` | 0.475, 0.239 | pop bumper | 7 | 0.0159 |
| `switch.matrix-10.sensor` | 0.475, 0.239 | pop bumper | 7 | 0.0159 |
| `switch.matrix-33.sensor` | 0.145, 0.518 | upkicker hole | 5 | 0.0171 |
| `switch.matrix-34.sensor` | 0.84, 0.497 | upkicker hole | 3 | 0.0074 |
| `switch.matrix-95.sensor` | 0.055, 0.721 | slot | 7 | 0.0186 |
| `switch.matrix-96.sensor` | 0.853, 0.722 | slot | 7 | 0.0198 |
| `switch.matrix-105.sensor` | 0.146, 0.711 | slot | 7 | 0.0143 |
| `switch.matrix-106.sensor` | 0.763, 0.712 | slot | 4 | 0.0112 |
| `switch.matrix-115.sensor` | 0.331, 0.105 | slot | 3 | 0.0128 |
| `switch.matrix-103.sensor` | 0.476, 0.286 | target cut-out | 3 | 0.0044 |
| `switch.matrix-94.sensor` | 0.633, 0.415 | target face | 3 | 0.011 |
| `switch.matrix-104.sensor` | 0.642, 0.439 | target face | 3 | 0.0085 |
| `device.tilt-relay-t.emitter.1` | 0.238, 0.805 | lamp hole | 3 | 0.006 |
| `device.tilt-relay-t.emitter.2` | 0.209, 0.715 | lamp hole | 5 | 0.0077 |
| `device.left-flipper-flasher.emitter` | 0.154, 0.78 | lamp hole | 3 | 0.0028 |

These take the place of the confirmed part they act on: `device.pop-bumper-coil.effect` (switch.matrix-10.sensor), `device.bottom-left-upkicker-coil.effect` (switch.matrix-33.sensor), `device.bottom-right-upkicker-coil.effect` (switch.matrix-34.sensor).

## Explicit projections

- Switch 15: Projected onto the car, which the ball under the window hits; the script pulses the switch from the car's movement, and the switch has no object of its own.
- Switch 31: Projected onto the second place of the trough, whose ball the script reports here.
- Switch 81: Projected onto the car whose end position the opto sees; the script pulses the switch from the car's movement, and the opto has no object of its own.
- Solenoid 2: Projected onto the left kicking rubber it drives; the coil has no object of its own.
- Solenoid 3: Projected onto the right kicking rubber it drives; the coil has no object of its own.
- Solenoid 4: Projected onto the hole the script kicks the ball out of; the coil has no object of its own.
- Solenoid 5: Projected onto the hole the script kicks the ball out of; the coil has no object of its own.
- Solenoid 8: Projected onto the middle of the raised shape of the ramp entrance it lifts; the coil has no object of its own.
- Solenoid 9: Projected onto the middle of the raised shape of the ramp entrance it lifts; the coil has no object of its own.
- Solenoid 10: Projected onto the hole the script kicks the ball out of; the coil has no object of its own.
- Solenoid 11: Projected onto the hole the script kicks the ball out of; the coil has no object of its own.
- Solenoid 14: Projected onto the car it resets; the coil has no object of its own.
- Solenoid 24: Projected onto the pivot of the flipper in front of the car, which it enables; the relay has no object of its own.
- Solenoid 25: Projected onto the pivot of the spinning flipper its motor turns; the relay and the motor have no object of their own.
- Solenoid 28: Projected onto the front end of the trough, from which the script releases balls; the coil has no object of its own.
- Solenoid 29: Projected onto the outhole kicker the script receives drained balls on; the coil has no object of its own.

## Counts

- Placements: 131 (observed 80, validated 51)
- Located input addresses: 37
- Located output bindings: 81
- Inputs with an omitted spatial key: 0
- Outputs with an omitted spatial key: 0
- Inputs with a controlled `cabinet_or_service` record: 14
- Inputs with a controlled `unused` record: 56
- Inputs with a controlled `virtual` record: 1
- Outputs with a controlled `cabinet_or_service` record: 13
- Outputs with a controlled `unused` record: 42
- Outputs with a controlled `virtual` record: 4

## Excluded table objects

- The second lights l17, l22, l23, l26, l27, l34, l37, l42, l45, l47, l52 and l53, which follow the bound lights at the same places
- Lights L1, L120-L127, F01, F02 and gibg beside the playfield, which stand for the cabinet and the backbox
- Lightmap and baked-mesh primitives (LM_..., BM_...), which are render helpers; their place is used for no part
- Walls WireDiverter1 and WireDiverter2 and triggers TriggerWD1 and TriggerWD2, the wire gate at the rear right that the balls turn

## Blockers

- The raised rear playfield, the ramps and the wire ramps: top holes 13 and 14 (coils 10, 11), loop 32, optos 91, 100, 101, 110 and 111, the spinning flipper's motor relay (25) and flashers 15, 16, 18 and 22. A plan of the main board does not hold for parts above it, and the one photograph of a bare rear playfield shows the board by itself. Pictures of two machines from different heights, fitted as cameras, or the manual's playfield drawing would settle them.
- The ways under the playfield and the lower playfield: optos 80 and 90, car switches 15 and 81, car lamps 2-7, WINNER (60), the car reset (14) and the flipper relay (24). The undersides show their boxes from below, without a legible socket or switch.
- Main playfield parts that the photographs show but whose reads no controls enclose or that miss the limit: lamps 27, 36, 37, 42, 53, 55 and 56, the targets 92, 93, 102, 112 and 113, the rollovers 114 and 116 and the shooter lane rollover 22. They lie at the edge of every photograph or under a ramp. The bracelet target's two switches (20, 30) share one cut-out, which only one of the two readers marked. A machine without its ramps, photographed from above, would settle them.
- Kicking rubbers (11, 12, coils 2, 3): the table has one wall for each and no coil.
- Playfield G.I., emitters 3-14 of the tilt relay (31), and flashers 17, 20, 21 and 23: they lie under plastics or ramps, or the table's light has no opening near it. The photographed machine has further bulbs for which the table has no light.
- The seven LEDs 61-67 on the apron, above the board.
- Outhole and trough (21, 31, 28, 29), and the coils of the plunger gates (6, 7) and ramp flaps (8, 9): the table has virtual objects or the moved part.

## Promotion decision

Every controller address is enumerated with a semantic disposition taken from the ROM's own service tests, the mechanisms are covered, and polarity is settled for every switch by the read path, the ROM's Switch Matrix Test and the known-working script. Promotion to `author_ready` is refused because 80 placements still rest on one community table's geometry, so `coverage.missing` is `["spatial_placement"]`.
