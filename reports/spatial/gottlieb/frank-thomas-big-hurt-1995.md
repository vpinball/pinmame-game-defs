# Frank Thomas' Big Hurt (Gottlieb, 1995) spatial review

Status: observed. The machine record stays `partial` at `machines/partial/gottlieb/frank-thomas-big-hurt-1995.json`; its spatial dimension stays open because of the 8 spatial blockers below.

The geometry source is ninuzzu's retained `Frank Thomas Big Hurt (Gottlieb 1995) LW.vpx`, SHA-256 `c4e9edd4e677979548486928b9c3f8c659757a2ad1bca3817d04c22d229c28da` (embedded script SHA-256 `68b121c54bada7cad96c965614b72a4121112a95bdca372e3f75aadf33564b63`). Bounds are `left=0 top=0 right=966 bottom=2140`; every coordinate is x/966 and y/2140, rounded to at most six places. `evidence/excerpts/gottlieb.frank-thomas-big-hurt.1995/vpx-table-objects.md` lists each placed object, and the curator's `verify_retained_table` re-derives every coordinate from the retained extractions and OBJ export.

## Evidence decisions

- A placement is the table object the script binds to the address, or a documented projection onto the part a coil moves.
- The check is a flat scan of the bare factory playfield (SHA-256 `dfc9f40d2f5db96bff97e733c05ae22095acce004bf38ade2b30409cabdc6082`) that the second retained table carries among its images without displaying it. Independent readers read inserts, slots, cut-outs and holes on it without table data; `tools/seeds/gottlieb/frank-thomas-big-hurt-1995-board-scan.json` holds every read, and `board-scan-reads.md` its fitted offset.
- One homography maps the scan onto the table. Each part is checked with every control within 0.02 of it left out. A position is `validated` only when the part lies inside the hull of the remaining controls and the board's side edges, its read lands within 0.025 of the table object, and the second table's own bound object is as close. 70 of 71 read parts pass; the largest enclosed offset is 0.0238.
- For 7 parts (sw11, sw21, sw105, sw106, sw115, Light50, Light51) the second table disagrees, but the placed object meets the part's own opening or printed legend on the board within 0.01 and the second table's does not meet it within 0.025, so the board settles them.
- Lamps 85-87: the table's lights lie 0.022-0.024 from the baseball inserts of the board. They are placed where the scan shows the inserts, which the second table's lights meet within 0.005.
- The second table never moves a coordinate. For switches 107 and 116 its script's handlers name no object in the table, so it takes no side there; the scan's slot and the factory switch card settle them.
- A light without a bulb mesh marks an insert, dome or sign, not a socket. Its placement stays `observed` even where the scan confirms the insert, unless an underside photograph also shows its socket or lamp board there.
- The underside photograph (SHA-256 `fe5a505bc31b0a04f1f85d2a7cee98029504458fa1f2cb31544a05943877c9a8`) shows a complete wired playfield. Two readers read its lens holes and lamp sockets separately, without table data, and `underside-reads.md` lists both readings. Fitted on the other lens holes, 18 of 19 inserts have their hole and socket within 0.025, the farthest socket at 0.0222; a bracket holds the bulb at a slant, so the ring sits beside the hole. The position stays the insert's.
- 32 more placements are measured on photographs by `tools/big_hurt_register.py`: a second bare board or an underside gives the place, an underside of another machine must show the part there within 0.02, and a second reader read the undersides without the positions. `measured-photographs.md` says what they show; `photograph_check` in the JSON report has every figure.
- Apart from lamps 85-87 and the placements measured on photographs, coordinates stay the geometry table's; the scan only confirms them.
- Primitives whose stored position is not the part's centre (the glove and the two lifting ramps) are placed at the centre of their world-space mesh from `vpxtool export obj --units vpu`.
- Backbox and cabinet devices take controlled `not_applicable` records.

## Read parts not confirmed

- DropPost (the round hole at the top right): offset 0.0033; the second table's object is 0.0560 away

## Measured on photographs

| Placement | Position | Shown by | Checks | Largest offset | Beyond the controls |
| --- | --- | --- | --- | ---: | --- |
| `device.tilt-relay-t.emitter.1` | 0.214, 0.741 | board-ch | underside-kg, underside-em-front, underside-dt, underside-ar, underside-kq-middle | 0.0101 |  |
| `device.tilt-relay-t.emitter.4` | 0.696, 0.742 | board-ch | underside-kg, underside-em-front, underside-dt, underside-ar, underside-kq-middle | 0.0122 |  |
| `device.tilt-relay-t.emitter.6` | 0.861, 0.58 | board-ch | underside-dt, underside-em-front | 0.0066 |  |
| `device.tilt-relay-t.emitter.9` | 0.607, 0.228 | board-ch | underside-em-rear, underside-kq-rear | 0.0077 |  |
| `device.tilt-relay-t.emitter.10` | 0.309, 0.229 | board-ch | underside-em-rear, underside-zu, underside-kq-rear, underside-kg | 0.0106 |  |
| `device.tilt-relay-t.emitter.12` | 0.047, 0.283 | board-ch | underside-ar | 0.0008 | board-ch: 0.0109 beyond its controls, 2 controls held out over 0.0423, worst error 0.0015; underside-ar: 0.0474 beyond its controls, 2 controls held out over 0.136, worst error 0.0061; apart 0.0008 |
| `device.tilt-relay-t.emitter.14` | 0.82, 0.027 | board-ch | underside-em-rear | 0.0038 | board-ch: 0.0319 beyond its controls, 2 controls held out over 0.2185, worst error 0.0017; underside-em-rear: 0.031 beyond its controls, 3 controls held out over 0.3767, worst error 0.011; apart 0.0038 |
| `device.tilt-relay-t.emitter.17` | 0.055, 0.507 | board-ch | underside-ar, underside-kg, underside-dt | 0.0097 | board-ch: 0 beyond its controls, largest leave-one-out error 0.0051; underside-ar: 0.0159 beyond its controls, 2 controls held out over 0.1584, worst error 0.0036; apart 0.0068 |
| `device.tilt-relay-t.emitter.18` | 0.172, 0.796 | board-ch | underside-kg, underside-em-front, underside-dt, underside-ar | 0.0105 |  |
| `device.tilt-relay-t.emitter.19` | 0.726, 0.801 | board-ch | underside-kg, underside-em-front, underside-dt, underside-ar | 0.0078 |  |
| `device.tilt-relay-t.emitter.24` | 0.889, 0.393 | board-ch | underside-dt, underside-kg | 0.0144 |  |
| `lamp.matrix-5.emitter` | 0.674, 0.532 | board-ch | underside-kq-middle | 0.0085 | board-ch: 0 beyond its controls, largest leave-one-out error 0.0049; underside-kq-middle: 0.0091 beyond its controls, 2 controls held out over 0.0861, worst error 0.0065; apart 0.0085 |
| `lamp.matrix-24.emitter` | 0.153, 0.365 | board-ch | underside-kq-rear, underside-zu | 0.0032 |  |
| `lamp.matrix-26.emitter` | 0.111, 0.295 | board-ch | underside-em-rear, underside-zu | 0.0035 | board-ch: 0 beyond its controls, largest leave-one-out error 0.0049; underside-em-rear: 0.1898 beyond its controls, 5 controls held out over 0.4083, worst error 0.006; apart 0.0014 |
| `lamp.matrix-27.emitter` | 0.09, 0.259 | board-ch | underside-em-rear | 0.0010 | board-ch: 0 beyond its controls, largest leave-one-out error 0.0049; underside-em-rear: 0.1813 beyond its controls, 5 controls held out over 0.4083, worst error 0.006; apart 0.0010 |
| `lamp.matrix-33.emitter` | 0.454, 0.589 | board-ch | underside-kq-middle, underside-dt | 0.0024 |  |
| `lamp.matrix-34.emitter` | 0.456, 0.561 | board-ch | underside-kq-middle | 0.0006 |  |
| `lamp.matrix-51.emitter` | 0.765, 0.046 | board-ch | underside-em-rear | 0.0010 |  |
| `lamp.matrix-53.emitter` | 0.457, 0.714 | board-ch | underside-kq-middle | 0.0036 | board-ch: 0 beyond its controls, largest leave-one-out error 0.0049; underside-kq-middle: 0.0036 beyond its controls, 2 controls held out over 0.0692, worst error 0.0141; apart 0.0036 |
| `lamp.matrix-66.emitter` | 0.174, 0.456 | board-ch | underside-kg | 0.0041 |  |
| `lamp.matrix-67.emitter` | 0.237, 0.376 | board-ch | underside-zu, underside-kq-rear | 0.0121 |  |
| `lamp.matrix-76.emitter` | 0.755, 0.582 | board-ch | underside-ar | 0.0199 |  |
| `lamp.matrix-77.emitter` | 0.641, 0.568 | board-ch | underside-kq-middle, underside-em-front, underside-ar | 0.0144 |  |
| `lamp.matrix-84.emitter` | 0.456, 0.371 | board-ch | underside-zu | 0.0045 | board-ch: 0 beyond its controls, largest leave-one-out error 0.0049; underside-zu: 0.0219 beyond its controls, 2 controls held out over 0.0842, worst error 0.0169; apart 0.0045 |
| `lamp.matrix-85.emitter` | 0.569, 0.411 | board-ch | underside-ar, underside-em-front, underside-kg | 0.0181 |  |
| `lamp.matrix-86.emitter` | 0.616, 0.431 | board-ch | underside-kg, underside-em-front, underside-dt, underside-ar | 0.0115 |  |
| `device.pop-bumper-area-flasher.emitter` | 0.691, 0.22 | board-ch | underside-em-rear | 0.0021 | board-ch: 0 beyond its controls, largest leave-one-out error 0.0049; underside-em-rear: 0.0233 beyond its controls, 2 controls held out over 0.0691, worst error 0.0035; apart 0.0021 |
| `lamp.aux-123.emitter` | 0.553, 0.201 | board-ch | underside-em-rear, underside-zu, underside-kq-rear | 0.0116 |  |
| `switch.matrix-24.sensor` | 0.517, 0.94 | underside-kg | underside-dt, underside-kq-front, underside-em-front | 0.0030 |  |
| `switch.matrix-14.sensor` | 0.755, 0.889 | underside-kg | underside-dt | 0.0033 |  |
| `device.shooter-lane-kicker.effect` | 0.961, 0.892 | underside-kg | underside-dt, underside-em-front | 0.0052 | underside-kg: 0.0167 beyond its controls, 2 controls held out over 0.1204, worst error 0.0035; underside-dt: 0.0167 beyond its controls, 2 controls held out over 0.1204, worst error 0.0064; apart 0.0024 |

`device.outhole-kicker.effect` takes the position of `switch.matrix-24.sensor`.

## Explicit projections

- Switch 12: Projected onto the retained table's slingshot wall sw12, whose centre falls on the kicker-arm opening; the switch contacts themselves are not modelled.
- Switch 13: Projected onto the retained table's slingshot wall sw13, whose centre falls on the kicker-arm opening; the switch contacts themselves are not modelled.
- Switch 23: Projected onto the glove, Primitive GloveToy (world mesh centre in the middle of its swing, the pose the table initializes; its glove stops wherever it is when 25 turns off). Where the machine parks the glove and where the switch is mounted are not known.
- Switch 117: Projected onto the glove, Primitive GloveToy (world mesh centre in the middle of its swing, the pose the table initializes; its glove stops wherever it is when 25 turns off). Where the machine parks the glove and where the switch is mounted are not known.
- Switch 21: Projected onto the hole, Kicker sw21; no source shows the contact itself.
- Switch 22: Projected onto the hole, Kicker sw22; no source shows the contact itself.
- Switch 110: Projected onto the hole, Kicker sw110; no source shows the contact itself.
- Solenoid 1: Coil placed at the left pop bumper (Bumper sw10).
- Solenoid 2: Coil placed at the right pop bumper (Bumper sw11).
- Solenoid 3: Coil placed at the left slingshot (Wall sw12).
- Solenoid 4: Coil placed at the right slingshot (Wall sw13).
- Solenoid 6: Coil placed at the right upkicker's hole (Kicker sw21).
- Solenoid 7: Coil placed at the left upkicker's hole (Kicker sw110).
- Solenoid 8: Coil placed at the middle target of the 3-bank (HitTarget sw17).
- Solenoid 9: Coil placed at drop target #1 (HitTarget sw7).
- Solenoid 10: Coil placed at drop target #2 (HitTarget sw17).
- Solenoid 11: Coil placed at drop target #3 (HitTarget sw27).
- Solenoid 12: Coil placed at the center ramp's lifting section (Primitive CenterRamp (world mesh centre)).
- Solenoid 13: Coil placed at the Big Hurt pothole (Kicker sw22).
- Solenoid 14: Coil placed at the shooter lane ramp (Primitive ShootRamp (world mesh centre)).
- Solenoid 16: Coil placed at the post at the top right that the output drops (Wall DropPost).
- Solenoid 17: Coil placed at the gate at the top of the loop (Gate TopGate).
- Solenoid 25: Coil placed at the glove the relay's motor swings (Primitive GloveToy (world mesh centre)).
- Solenoid 28: Coil placed at the trough's release position (Kicker Slot1).
- Solenoid 20: Projected onto the "HOME RUN" insert's Light Light82, because the ROM's quoted name is that insert's printed legend. The table lights its F20 for this output instead, which sits under the GRAND SLAM insert, while its F21 for output 21 sits under HOME RUN: its two flashers are crossed against the board's legends.
- Solenoid 21: Projected onto the "GRAND SLAM" insert's Light Light83, because the ROM's quoted name is that insert's printed legend. The table lights its F21 for this output instead, which sits under the HOME RUN insert, while its F20 for output 20 sits under GRAND SLAM: its two flashers are crossed against the board's legends.
- Solenoid 18: Projected onto the lit part at Light F18a under its left apron dome, which the script lights from it; the table draws no bulb.
- Solenoid 19: Projected onto the lit part at Light F19a under its right apron dome, which the script lights from it; the table draws no bulb.
- Lamp 2: Projected onto the lit part at Light Light2; the table draws no bulb.
- Lamp 3: Projected onto the lit part at Light Light3; the table draws no bulb.
- Lamp 4: Projected onto the lit part at Light Light4; the table draws no bulb.
- Lamp 6: Projected onto the lit part at Light Light6; the table draws no bulb.
- Lamp 7: Projected onto the lit part at Light Light7; the table draws no bulb.
- Lamp 10: Projected onto the lit part at Light Light10; the table draws no bulb.
- Lamp 20: Projected onto the lit part at Light Light20; the table draws no bulb.
- Lamp 21: Projected onto the lit part at Light Light21; the table draws no bulb.
- Lamp 22: Projected onto the lit part at Light Light22; the table draws no bulb.
- Lamp 23: Projected onto the lit part at Light Light23; the table draws no bulb.
- Lamp 25: Projected onto the lit part at Light Light25; the table draws no bulb.
- Lamp 30: Projected onto the lit part at Light Light30; the table draws no bulb.
- Lamp 40: Projected onto the lit part at Light Light40; the table draws no bulb.
- Lamp 41: Projected onto the lit part at Light Light41; the table draws no bulb.
- Lamp 50: Projected onto the lit part at Light Light50; the table draws no bulb.
- Lamp 65: Projected onto the lit part at Light Light65; the table draws no bulb.
- Lamp 75: Projected onto the lit part at Light Light75; the table draws no bulb.
- Lamp 82: Projected onto the lit part at Light Light82; the table draws no bulb.
- Lamp 83: Projected onto the lit part at Light Light83; the table draws no bulb.
- Lamp 91: Projected onto the lit part at Light Light91; the table draws no bulb.
- Lamp 92: Projected onto the lit part at Light Light92; the table draws no bulb.
- Lamp 93: Projected onto the lit part at Light Light93; the table draws no bulb.
- Lamp 122: Projected onto the lit part at Light F3; the table draws no bulb.
- Lamp 125: Projected onto the lit part at Light F6; the table draws no bulb.
- Lamp 126: Projected onto the lit part at Light F7; the table draws no bulb.
- Lamp 127: Projected onto the lit part at Light F8b; the table draws no bulb.

## Counts

- Placements: 141 (observed 66, validated 75)
- Located input addresses: 32
- Located output bindings: 86
- Inputs with an omitted spatial key: 0
- Outputs with an omitted spatial key: 12
- Inputs with a controlled `cabinet_or_service` record: 14
- Inputs with a controlled `unused` record: 61
- Inputs with a controlled `virtual` record: 1
- Outputs with a controlled `cabinet_or_service` record: 5
- Outputs with a controlled `unused` record: 33
- Outputs with a controlled `virtual` record: 4

## Excluded table objects

- Flasher sprites (L42-L47, L91b-L93b, F2, F5 and the F<n>a/F<n>b overlays): a sprite is a render helper, not a socket
- Light<n>a doubles the script fades with Light<n>
- Lights F20 and F21, which the table crosses against the printed inserts
- The second table's coordinates: they only check the placed ones
- Cabinet, side-blade and backbox objects

## Blockers

- No factory location drawing is retained: IPDB lists the English manual as limited by copyright and no other copy was found. The machine's printed switch-location card confirms each switch number, part and side, but the only photograph of it is too distorted near the top to check a position.
- The two retained tables disagree by more than 0.025 on the loop, ramp, home run and scoop optos (80, 81, 90, 91, 100, 101), the scoreboard targets (87, 97), the plunger gate post (16), the flashers 18-21 (0.07-0.13 apart) and the lamps 10 and 30, and the bare board does not settle them.
- The optos, the scoreboard and dome lamps, the raised signs, the gates and the glove are not on the bare board, and nothing else retained can check them. The undersides show SHOOTER LANE ROLLOVER (20) only as a long leaf switch whose end is hidden, and the ball release coil (28), printed 26451, in the cut-out at (0.86, 0.95), but not where it meets the ball.
- No source shows where the contacts of the slingshots (12, 13), the upkickers (21, 110) and the hole kicker (22) sit; they are projected onto the opening.
- The undersides show the lamp of 33 inserts. For lamps 2-4, 6 and 7 a lamp board covers the insert, but which of its solder joints carry the lamp cannot be told; for 20-23, 25, 50, 65, 75 and 82 no lamp could be read, mostly because the harness or a bracket is in the way; and two sockets stand under the insert of 83, where one may be flasher 21. Those placements are projections onto the lit part. Apart from flashers 120 and 123, the tables draw no bulb for the dome, sign and flasher lights either.
- Lamps 94-97 (ramp lamps) are bound by no table; lamps 42-47 (roof lamps) and auxiliary flashers 121 and 124 are drawn only as sprites, so none is placed.
- Flashers 20 and 21 are projected onto the inserts whose legends the ROM's names quote; the table crosses them, and nothing shows whether the flasher bulbs sit under those inserts.
- Solenoid 31 (Tilt Relay, playfield G.I.): the 24 placements are the bulb lights the table's TiltRelay switches. Undersides show the socket of 11 of them. For 11 and 16 the photographs' controls do not reach far enough, a mechanism or the harness hides the others, one lies on no hole, and the machines put the bulb of 5 in two different holes. The board has further holes of that size, so the bulb count and which bulbs the relay feeds stay unknown.

## Promotion decision

Every controller address is enumerated with a semantic disposition taken from the ROM's own service tests, the mechanisms are covered, and polarity is settled for every switch by the read path and, for the front door, by a ROM probe. Promotion to `author_ready` is refused because of the blockers above, so `coverage.missing` is `["spatial_placement"]`. The instruction manual's switch, lamp and coil location drawings would close most of them.
