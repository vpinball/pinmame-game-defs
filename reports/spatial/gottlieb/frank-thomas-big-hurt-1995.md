# Frank Thomas' Big Hurt (Gottlieb, 1995) spatial review

Status: observed. The machine record stays `partial` at `machines/partial/gottlieb/frank-thomas-big-hurt-1995.json`; its spatial dimension stays open because of the 8 spatial blockers below.

The geometry source is ninuzzu's retained `Frank Thomas Big Hurt (Gottlieb 1995) LW.vpx`, SHA-256 `c4e9edd4e677979548486928b9c3f8c659757a2ad1bca3817d04c22d229c28da` (embedded script SHA-256 `68b121c54bada7cad96c965614b72a4121112a95bdca372e3f75aadf33564b63`). Bounds are `left=0 top=0 right=966 bottom=2140`; every coordinate is x/966 and y/2140, rounded to at most six places. `evidence/excerpts/gottlieb.frank-thomas-big-hurt.1995/vpx-table-objects.md` lists each placed object, and the curator's `verify_retained_table` re-derives every coordinate from the retained extractions and OBJ export.

## Evidence decisions

- A placement is the table object the script binds to the address, or a documented projection onto the part a coil moves.
- The check is a flat scan of the bare factory playfield (SHA-256 `dfc9f40d2f5db96bff97e733c05ae22095acce004bf38ade2b30409cabdc6082`) that the second retained table carries among its images without displaying it. Independent readers read inserts, slots, cut-outs and holes on it without table data; `tools/seeds/gottlieb/frank-thomas-big-hurt-1995-board-scan.json` holds every read, and `board-scan-reads.md` its fitted offset.
- One homography maps the scan onto the table. Each part is checked with every control within 0.02 of it left out. A position is `validated` only when the part lies inside the remaining controls' hull, its read lands within 0.025 of the table object, and the second table's own bound object is as close. 58 of 71 read parts pass; the largest enclosed offset is 0.0238.
- The second table never moves a coordinate. For switches 107 and 116 its script's handlers name no object in the table, so it takes no side there; the scan's slot and the factory switch card settle them.
- A light without a bulb mesh marks an insert, dome or sign, not a socket. Its placement stays `observed` even where the scan confirms the insert.
- Coordinates always stay the geometry table's; the scan only confirms them.
- Primitives whose stored position is not the part's centre (the glove and the two lifting ramps) are placed at the centre of their world-space mesh from `vpxtool export obj --units vpu`.
- Backbox and cabinet devices take controlled `not_applicable` records.

## Read parts not confirmed

- DropPost (the round hole at the top right): offset 0.0033; the second table's object is 0.0560 away
- Light50 (the insert printed LOAD BASES): offset 0.0023; the second table's object is 0.0709 away
- Light51 (the insert printed SPELL BIG HURT): offset 0.0045; the second table's object is 0.0727 away
- Light85 (baseball insert #1 before the drop targets): offset 0.0238; the second table's object is 0.0279 away
- Light86 (baseball insert #2 before the drop targets): offset 0.0231; the second table's object is 0.0264 away
- Light87 (baseball insert #3 before the drop targets): offset 0.0221; the second table's object is 0.0261 away
- sw105 (the upper standup target cut-out): offset 0.0036; the second table's object is 0.0339 away
- sw106 (the slot in the top right lane): offset 0.0022; the second table's object is 0.0421 away
- sw11 (the right pop bumper opening): offset 0.0079; the second table's object is 0.0892 away
- sw115 (the lower standup target cut-out): offset 0.0012; the second table's object is 0.0484 away
- sw21 (the grooved ball hole at the right side): offset 0.0005; the second table's object is 0.0380 away
- sw85 (the left outlane slot): offset 0.0012; outside the other controls
- sw86 (the right outlane slot): offset 0.0034; outside the other controls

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
- Solenoid 5: Coil placed at the ball's rest position in the shooter lane (Trigger sw20).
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
- Solenoid 29: Coil placed at the outhole (Kicker Drain).
- Solenoid 20: Projected onto the "HOME RUN" insert's Light Light82, because the ROM's quoted name is that insert's printed legend. The table lights its F20 for this output instead, which sits under the GRAND SLAM insert, while its F21 for output 21 sits under HOME RUN: its two flashers are crossed against the board's legends.
- Solenoid 21: Projected onto the "GRAND SLAM" insert's Light Light83, because the ROM's quoted name is that insert's printed legend. The table lights its F21 for this output instead, which sits under the HOME RUN insert, while its F20 for output 20 sits under GRAND SLAM: its two flashers are crossed against the board's legends.
- Solenoid 18: Projected onto the lit part at Light F18a under its left apron dome, which the script lights from it; the table draws no bulb.
- Solenoid 19: Projected onto the lit part at Light F19a under its right apron dome, which the script lights from it; the table draws no bulb.
- Solenoid 22: Projected onto the lit part at Light F22, at the round insert between the two pop bumpers, which the script lights from it; the table draws no bulb.
- Lamp 0: Projected onto the lit part at Light Light0; the table draws no bulb.
- Lamp 2: Projected onto the lit part at Light Light2; the table draws no bulb.
- Lamp 3: Projected onto the lit part at Light Light3; the table draws no bulb.
- Lamp 4: Projected onto the lit part at Light Light4; the table draws no bulb.
- Lamp 5: Projected onto the lit part at Light Light5; the table draws no bulb.
- Lamp 6: Projected onto the lit part at Light Light6; the table draws no bulb.
- Lamp 7: Projected onto the lit part at Light Light7; the table draws no bulb.
- Lamp 10: Projected onto the lit part at Light Light10; the table draws no bulb.
- Lamp 20: Projected onto the lit part at Light Light20; the table draws no bulb.
- Lamp 21: Projected onto the lit part at Light Light21; the table draws no bulb.
- Lamp 22: Projected onto the lit part at Light Light22; the table draws no bulb.
- Lamp 23: Projected onto the lit part at Light Light23; the table draws no bulb.
- Lamp 24: Projected onto the lit part at Light Light24; the table draws no bulb.
- Lamp 25: Projected onto the lit part at Light Light25; the table draws no bulb.
- Lamp 26: Projected onto the lit part at Light Light26; the table draws no bulb.
- Lamp 27: Projected onto the lit part at Light Light27; the table draws no bulb.
- Lamp 30: Projected onto the lit part at Light Light30; the table draws no bulb.
- Lamp 31: Projected onto the lit part at Light Light31; the table draws no bulb.
- Lamp 32: Projected onto the lit part at Light Light32; the table draws no bulb.
- Lamp 33: Projected onto the lit part at Light Light33; the table draws no bulb.
- Lamp 34: Projected onto the lit part at Light Light34; the table draws no bulb.
- Lamp 35: Projected onto the lit part at Light Light35; the table draws no bulb.
- Lamp 36: Projected onto the lit part at Light Light36; the table draws no bulb.
- Lamp 37: Projected onto the lit part at Light Light37; the table draws no bulb.
- Lamp 40: Projected onto the lit part at Light Light40; the table draws no bulb.
- Lamp 41: Projected onto the lit part at Light Light41; the table draws no bulb.
- Lamp 50: Projected onto the lit part at Light Light50; the table draws no bulb.
- Lamp 51: Projected onto the lit part at Light Light51; the table draws no bulb.
- Lamp 52: Projected onto the lit part at Light Light52; the table draws no bulb.
- Lamp 53: Projected onto the lit part at Light Light53; the table draws no bulb.
- Lamp 54: Projected onto the lit part at Light Light54; the table draws no bulb.
- Lamp 55: Projected onto the lit part at Light Light55; the table draws no bulb.
- Lamp 56: Projected onto the lit part at Light Light56; the table draws no bulb.
- Lamp 57: Projected onto the lit part at Light Light57; the table draws no bulb.
- Lamp 60: Projected onto the lit part at Light Light60; the table draws no bulb.
- Lamp 61: Projected onto the lit part at Light Light61; the table draws no bulb.
- Lamp 65: Projected onto the lit part at Light Light65; the table draws no bulb.
- Lamp 66: Projected onto the lit part at Light Light66; the table draws no bulb.
- Lamp 67: Projected onto the lit part at Light Light67; the table draws no bulb.
- Lamp 70: Projected onto the lit part at Light Light70; the table draws no bulb.
- Lamp 71: Projected onto the lit part at Light Light71; the table draws no bulb.
- Lamp 75: Projected onto the lit part at Light Light75; the table draws no bulb.
- Lamp 76: Projected onto the lit part at Light Light76; the table draws no bulb.
- Lamp 77: Projected onto the lit part at Light Light77; the table draws no bulb.
- Lamp 80: Projected onto the lit part at Light Light80; the table draws no bulb.
- Lamp 81: Projected onto the lit part at Light Light81; the table draws no bulb.
- Lamp 82: Projected onto the lit part at Light Light82; the table draws no bulb.
- Lamp 83: Projected onto the lit part at Light Light83; the table draws no bulb.
- Lamp 84: Projected onto the lit part at Light Light84; the table draws no bulb.
- Lamp 85: Projected onto the lit part at Light Light85; the table draws no bulb.
- Lamp 86: Projected onto the lit part at Light Light86; the table draws no bulb.
- Lamp 87: Projected onto the lit part at Light Light87; the table draws no bulb.
- Lamp 91: Projected onto the lit part at Light Light91; the table draws no bulb.
- Lamp 92: Projected onto the lit part at Light Light92; the table draws no bulb.
- Lamp 93: Projected onto the lit part at Light Light93; the table draws no bulb.
- Lamp 122: Projected onto the lit part at Light F3; the table draws no bulb.
- Lamp 125: Projected onto the lit part at Light F6; the table draws no bulb.
- Lamp 126: Projected onto the lit part at Light F7; the table draws no bulb.
- Lamp 127: Projected onto the lit part at Light F8b; the table draws no bulb.

## Counts

- Placements: 141 (observed 124, validated 17)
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
- The two retained tables disagree by more than 0.025 on the right pop bumper (switch 11, coil 2), the right upkicker (21, 6), the Trade and Card targets (105, 115), the Load Bases rollover (106), the loop, ramp, home run and scoop optos (80, 81, 90, 91, 100, 101), the scoreboard targets (87, 97), the plunger gate post (16), the flashers 18-21 (0.07-0.13 apart) and the lamps 10, 30, 50, 51 and 85-87. On 11, 21, 105, 106, 115, 50 and 51 the bare board's own holes, slots and legends support the placed object, but the disagreement stands.
- The optos, the scoreboard and dome lamps, the raised signs, the gates, the glove and the trough are not on the bare board, and nothing else retained can check them; the shooter lane rollover (20) has no opening a reader found on the scan. The outlane slots (85, 86) match the scan within 0.004, but no control lies beyond them, so that check is extrapolated.
- No source shows where the contacts of the slingshots (12, 13), the upkickers (21, 110) and the hole kicker (22) sit; they are projected onto the opening.
- No insert or dome lamp has a measured socket: apart from flashers 120 and 123, both tables light them with lights that draw no bulb, and the bare board is scanned from above. Those placements are projections onto the lit part.
- Lamps 94-97 (ramp lamps) are bound by no table; lamps 42-47 (roof lamps) and auxiliary flashers 121 and 124 are drawn only as sprites, so none is placed.
- Flashers 20 and 21 are projected onto the inserts whose legends the ROM's names quote; the table crosses them, and nothing shows whether the flasher bulbs sit under those inserts.
- Solenoid 31 (Tilt Relay, playfield G.I.): the 24 placements are the bulb lights the table's TiltRelay switches. 22 of them lie on lamp-socket holes of the bare board, but the board has further holes of that size, so the bulb count and which bulbs the relay feeds are unknown; they stay observed without a quantity.

## Promotion decision

Every controller address is enumerated with a semantic disposition taken from the ROM's own service tests, the mechanisms are covered, and polarity is settled for every switch by the read path and, for the front door, by a ROM probe. Promotion to `author_ready` is refused because of the blockers above, so `coverage.missing` is `["spatial_placement"]`. The instruction manual's switch, lamp and coil location drawings would close most of them.
