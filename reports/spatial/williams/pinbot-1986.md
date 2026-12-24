# Pin-Bot (Williams, 1986) spatial review

Status: validated. The machine record is `author_ready` at `machines/author-ready/williams/pinbot-1986.json`.

The geometry source is the retained known-working `PinBot (Williams 1986).vpx` by bord (v1.1), SHA-256 `5d0f4c4c0908065a7550864e290bff6ed0afcecf1bce5ba46553bb74903f9e56`, whose embedded script (SHA-256 `164eb3b24ae1be991ad2646d2b80292453712eb6f76658f06d9f936e35a23776`) is the binding authority. Bounds are `left=0 top=0 right=952 bottom=1974`; every coordinate is x/952 and y/1974, rounded to at most six places.

## Evidence decisions

- A placement is the centre of the table object the script binds to the address: a trigger, target, kicker or bumper for a switch, the `lN` insert light of each lamp's FadeLights triple, the modelled flasher dome or script-driven Light for a flasher, and the bulb-mesh `LightN` of each GI socket pair.
- 98 of the 99 table placements the manual's numbered drawings check land within 0.07 normalized of their own callout under both fits (rule below) and are validated; the photographs settle the other.
- Sensors and coils with no table object of their own (the lane-change, outhole, trough, ramp-down and visor limit switches, and the outhole, trough-feeder, drop-reset, ramp and visor drives) are documented projections onto their own mechanism's object and are not checked against the drawings.
- Flashers have no factory drawing; their placements are the table's modelled domes or lights, bound by the script and matching the manual's location wording. 27 playfield G.I. bulbs come from the table's GI collection and are checked on photographs; the 28th, the visor's six lamps and their arrangement come from the photographs (below).
- Backbox and cabinet devices take controlled `not_applicable` records: lamps 1-8, the robot-face, insert-board and top backbox flashers, the backbox G.I. relay, the knocker, the cabinet and diagnostic switches, the Country jumper and all eight display positions.

## Callout check

Rule: A placement is validated when its own callout on the factory location drawing (each callout paired with at most one placement of its label, nearest first) lands within 0.07 normalized of it under two least-squares fits of that page: one on independently read controls (jet-bumper caps and flipper pivots, or another crisp mechanism feature where balloons hide a pivot), and one, measured leave-one-out, on the page's other callout reads, from which any read beyond the limit is dropped. Placements without such a read keep their table status. Placements measured on a drawing are never checked against it.

- pdf-56 (Pin-Bot manual PDF 56, printed PIN-BOT 50: Solenoids/Flashers locations drawing): 5 controls, control RMS 0.0009, control leave-one-out max 0.0038; 8 callout pairs, 8 in the callout fit, leave-one-out max 0.0235.
- pdf-57 (Pin-Bot manual PDF 57, printed PIN-BOT 51: Lamps locations drawing): 5 controls, control RMS 0.0009, control leave-one-out max 0.0048; 55 callout pairs, 55 in the callout fit, leave-one-out max 0.0031.
- pdf-58 (Pin-Bot manual PDF 58, printed PIN-BOT 52: Switches locations drawing): 5 controls, control RMS 0.0014, control leave-one-out max 0.0063; 36 callout pairs, 36 in the callout fit, leave-one-out max 0.0652.

Checked 99, validated 98.

Not validated by the check:

- `switch.matrix-40.sensor`: page pdf-58, label 40, control_offset 0.075, callout_offset 0.0652

## Playfield scan and photographs

Seed `tools/seeds/williams/pinbot-1986-photos.json` SHA-256 `8e1ab00855d89e4a122a50c14c639f1578e917ea5160f110b7f4b12bbf51ea92`; files `williams.pinbot.1986/playfield-photos`, manifest SHA-256 `3909697b7a91e512525ba0eac042d8a4bed94962a936839660f716581fd1e9c2`. The scan of a bare factory playfield is fitted to the table through 39 inserts, flipper pivots, guide posts, corners and notches; worst leave-one-out 0.0038, at the board's edge 0.0084.

- Playfield G.I. (12): each of the 27 table lights lies over a lamp hole of its own, at most 0.0054 away. Photographs of two populated playfields show bulbs at all of them but Light17, which the upper jet bumper hides; they are at most 0.0081 away on the board and 0.0376 in the raised jet-bumper caps, which a view from above shifts.
- The 28th G.I. bulb: the lamp hole in the rear right corner is at (0.881923, 0.02962); the two machines' bulbs there are 0.0057 and 0.0066 away. The table has none.
- The other round holes of the same size: left 10-point rubber (56), left of the lifting ramp, left slingshot, front, left slingshot, rear, right 10-point rubber (59), right of the visor, front, right of the visor, rear, right slingshot, front, right slingshot, rear.
- Visor lamps, right (10): rear (0.527978, 0.036422), front (0.482297, 0.09849), saucer (0.553344, 0.087973); left (18): rear (0.380532, 0.036947), front (0.427447, 0.098503), saucer (0.353524, 0.088739). The rear bulbs of one machine are 0.0038 (left) and 0.0016 (right) from their holes, and the saucers' holes 0.001 and 0.002 from the table's kickers. The saucer placements are projections: the lamp is tilted below the saucer.
- Which side is which: the sockets on the blue-red wire, solenoid 18's, turn -101 degrees from the rear to the front one about the eye in a photograph from below; the left side's would turn -91, the right side's 93.
- Enter Ramp (40): the ramp's only switch slot is at (0.217796, 0.092965), 0.0244 from the table's trigger, in a view from above fitted through 7 screws and domes (worst leave-one-out 0.0182). The ramp stands above the board, so this is a check and not a measurement.
- Sun flash lamps (32): front left (0.431349, 0.610817), front right (0.470008, 0.606881), rear left (0.441746, 0.592821), rear right (0.462643, 0.588304). The middle of their opening, not in the fit, is 0.004 from the table's light. A second machine's four sockets are at most 0.0202 from the same ones here.
- Energy flash lamps (30): front (0.896053, 0.327605), left (0.876083, 0.315853), right (0.905088, 0.312919), rear (0.879332, 0.300151). The middle of their opening, not in the fit, is 0.0031 from the table's light. Wires hide most of them on the second machine.
- That view from below has a worst leave-one-out offset of 0.0048, the second machine's 0.0099.

## Explicit projections

- Switch 10: Projected onto the left flipper's own assembly (Flipper LeftFlipper, object centre). The Lane Change switch is item 2b (SW-1A-150) of the C-9954 Flipper Base/Lane Change Assembly below the playfield, and the switch drawing (printed page 52) ends leader 10 on a dashed switch outline beside the left flipper's pivot. The retained script never drives this address; core_updateSw copies public 84 into it.
- Switch 11: Projected onto the right flipper's own assembly (Flipper RightFlipper, object centre); see switch 10.
- Switch 16: Projected onto the table's drain kicker (Kicker Drain, object centre), where its cvpmBallStack receives a drained ball (bsTrough.InitSw 16,17,18). The switch drawing ends leader 16 at the lower-left end of the outhole tube, 0.04 normalized from that kicker.
- Switch 17: Projected onto the table's ball-release kicker (Kicker BallRelease, object centre): the retained script models the two-ball trough as one cvpmBallStack (bsTrough.InitSw 16,17,18 with bsTrough.InitKick BallRelease) and has no object per trough position. The switch drawing ends leader 17 at the shooter end of the trough tube.
- Switch 18: Projected onto the table's ball-release kicker (Kicker BallRelease); see switch 17. The switch drawing ends leader 18 further down the same trough tube, where the second ball waits behind the first.
- Switch 44: Projected onto the table's ramp-lift lever (Primitive lramplever_prim, object position), the ramp lifting mechanism's own moving part. The Ramp Down switch is the B-11304 Ramp Lifting Mechanism's microswitch (5647-12001-00, item 14) below the playfield; the retained script writes this address from its RampTimer when the ramp reaches its lowered position and has no switch object. The switch drawing's leader 44 runs to the lifting mechanism beside the ramp lever, about 0.02 normalized from this point.
- Switch 46: Projected onto the visor (Primitive visorflat_prim, object position): Visor Closed is one of the two 5647-10529-00 limit switches on the visor motor's cam (Visor Motor Assembly B-11169, item 7) below the playfield, and the retained script models it as position 0 of its cvpmMech visor (mVisor.AddSw 46,0,0). The switch drawing draws only a dashed leader line towards the visor box for 46 and 47.
- Switch 47: Projected onto the visor (Primitive visorflat_prim, object position), the other cam limit switch; the retained script places it at the end of the visor's travel (mVisor.AddSw 47,58,58). See switch 46.
- Solenoid 1: Projected onto the drain kicker the trough's cvpmBallStack receives balls on; the outhole kicker coil has no object of its own.
- Solenoid 2: Projected onto the ball-release kicker the script kicks from; the trough feeder coil has no object of its own.
- Solenoid 4: Projected onto the bank's middle drop target; the reset coil sits below the bank and has no object of its own.
- Solenoid 5: Projected onto the ramp-lift lever, the moving part the B-11304 mechanism's raise coil drives.
- Solenoid 6: Projected onto the ramp-lift lever; the lowering coil (SM-26-600-DC, item 22) acts on the same mechanism.
- Solenoid 13: Projected onto the visor the motor moves; the relay and motor sit below the playfield and have no object of their own.
- Solenoid 10: The third lamp is projected onto the middle of the eye saucer's hole, which it lights from below.
- Solenoid 18: The third lamp is projected onto the middle of the eye saucer's hole, which it lights from below.

## Counts

- Placements: 161 (validated 161)
- Located input addresses: 44
- Located output bindings: 77
- Outputs with an omitted spatial key: 0
- Inputs with a controlled `cabinet_or_service` record: 15
- Inputs with a controlled `dip_switch` record: 1
- Inputs with a controlled `unused` record: 17
- Outputs with a controlled `cabinet_or_service` record: 15
- Outputs with a controlled `internal_nonvisual` record: 1
- Outputs with a controlled `unused` record: 1
- Outputs with a controlled `virtual` record: 20

## Promotion decision

Every controller address is enumerated with a semantic disposition, every printed wiring detail is recorded, the mechanisms are covered, polarity is settled by the ROM's Switch Levels test and every placement is validated, so the record is `author_ready`.
