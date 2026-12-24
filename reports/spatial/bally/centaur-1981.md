# Centaur (Bally, 1981) spatial review

Status: validated and promoted to `machines/author-ready/bally/centaur-1981.json`.

The matching source is the retained known-working `Centaur (Bally 1981) v2.0.0.vpx` at SHA-256 `2689607de4e6c9b267c56aa0d090ff340bf3a9220277dc8730a51dca5172a5bc`. Its retained extraction holds 2780 files totalling 255939052 bytes, manifest SHA-256 `389bab09c790c432b350972a1cf8acde0b94dd7b137f14e42d510377995d15b4`, and a fresh `vpxtool git:v0.33.3` extraction reproduces it file for file. Playfield bounds are `left=0 top=0 right=952.941 bottom=1976.471`, and every canonical coordinate is x/952.941 and y/1976.471 rounded to at most six fractional places. 148 placements are recorded.

## Evidence decisions

- The Bally game #1239 manual and its schematic set are the physical inventory, wiring and connector authority; the ROM's own solenoid self test and a gameplay run of the pinned LibPinMAME harness own the printed-to-public solenoid mapping and which lamp each auxiliary circuit is in play; pinned PinMAME owns controller topology; the retained table supplies geometry, taken from the objects its script binds; and photographs of real boards confirm that geometry or replace it.
- Every placement names one physical object: a bulb, a trigger, a target, a contact, a bumper, a kicker or a wall. None is a centroid of several devices. The one split is switch 34, whose two faces per side triangle the table models as one wall.
- The top lanes follow the ROM over the A9 sheet's labels. The sheet prints TOP LEFT LANE at A9J2-7 (public 65) and TOP RIGHT LANE at A9J2-18 (public 97), but in play the ROM lights 97 for the top left rollover (switch 5) and 65 for the top right (switch 3); the switch table and Figure V put switch 5 at the left lane. So 97 is placed at the left-lane insert above switch 5 and 65 at the right, which is how the table binds them. Left, middle and right run in ascending x.
- Only the four chamber circuits drive two bulbs (67, 83, 99, 115): the schematic prints (2) against them and nothing else, and each is placed at both of its bulbs. Every other auxiliary circuit drives one.
- Public lamp 113 is an unwired circuit: the A9 sheet's harness list and a photograph of a Centaur's A9 board both show no wire at A9J2-11. It carries a controlled `unused` record, and its runtime state is the top-lane register's carry bit.
- Public 68, 84, 100 and 116 are bare matrix positions with no SCR behind them (`unused`); the table's star inserts on three of them stand for the general illumination that lights those stars on a machine. The addresses 69-79, 85-95, 101-111 and 117-127 repeat the first four selectors on the board and are never strobed, so they are `unused` too.
- The playfield's general illumination string has 22 bulbs, counted on a stripped underside. It is switched as a whole by lamp 1.
- Both flipper buttons are on public 82 and 84 and take `cabinet_or_service`; 45 and 47 double 46 and 48 and are `virtual`.
- Backbox lamps, the displays, the knocker, the coin lockout, the K1 flipper relay and the cabinet switches take controlled `cabinet_or_service` records; the G.I. flasher feed (lamp 1), the trough switches and the sixth switch-column strobe (solenoid 17) are `internal_nonvisual`.

## Derived placements

- `pinmame.output.lamp:66, pinmame.output.lamp:82`: Slingshot lamps: the bulb meshes Bulb_Prim_029 (right) and Bulb_Prim_028 (left) that the table's l66 and l82 handlers light under each slingshot plastic. Their world-space mesh-bound centres from `vpxtool export obj --units vpu` (OBJ SHA-256 1724f7a309a34180828566dd50361ea44e09b7149016391f2e78329031007205) equal their stored primitive positions to six decimal places. The Light objects l66 and l82 are invisible placeholders in a row along the bottom edge, with l1, l68, l84, l98, l100 and l114, and are not positions.
- `pinmame.output.lamp:98, pinmame.output.lamp:114`: Thumper-bumper lamps: the centres of the bumper objects Bumper2 (right) and Bumper1 (left), the bumpers the l98 and l114 handlers light. The lamp sits inside the bumper body.
- `pinmame.output.lamp:67, 83, 99, 115`: Chamber lamp pairs: each address drives two bulbs, one either side of the Queen's Chamber lane; the placements are the two Light objects l<n> and l<n>a whose bulb meshes Bulb_Prim_<n> and Bulb_Prim_<n>a the same handler lights. The schematic prints (2) against each of these four circuits and against no other auxiliary circuit.
- `pinmame.input.switch:34`: 10 point rebound, five contacts: the table models each side triangle's two rubber faces as one chevron-shaped wall (Phys_Sensor_34 left, Phys_Sensor_34a right) and the upper-right rebound as a third (Phys_Sensor_34b). Each chevron is split at its apex, along the line from the inner apex point to the midpoint of the two outer apex points, and each face's contact is the area centroid of its arm; the upper-right contact is the area centroid of its wall. Figure V draws two 34 contacts on each triangle and one at the upper right.
- `pinmame.input.switch:37, 38; pinmame.output.solenoid:12, 13`: Slingshots, measured on photographs of the boards: each switch at the two holes behind the rubber where its two leaf switches stand, and each coil at the opening between them through which the kicker arm works. The table models a slingshot as one wall.
- `pinmame.output.solenoid:1, 2, 3, 4, 5, 8, 9`: Drop-target coils, unchanged from the earlier validated pass: each individual drop coil of the right four-bank at its target's drop-target primitive, and each bank reset (1 ORBS, 8 in-line, 9 right four) at the middle of its bank's four targets. Each lies within 0.001 of the corresponding primitive positions or their mean, which this report checks.
- `pinmame.input.switch:8; pinmame.output.solenoid:7`: Outhole: the middle of its ball cut-out, measured on photographs of two boards. The table's Drain object lies in front of the hole.
- `pinmame.input.switch:15`: Tilt: the panel tilt, the one of its three contacts that is on the playfield, measured on photographs of two undersides.
- `pinmame.output.solenoid:14, 15, 20`: The ball kick at SubBallRelease and the ball release at Slot1, the places from which the table's script takes the ball for each, and the magnet at RMagTrig. Figure V prints the kick coil's test number 15 at the right edge and the release coil's 14 left of it, and a photograph of a Centaur II shows the kick coil on the side plate at the right front corner.
- `physical.output.gi:1`: The 22 playfield sockets of the general illumination, measured on the boards; the table draws its illumination with light helpers that are not sockets.

## Photographs of the boards

`tools/seeds/bally/centaur-1981-photo-register.json` registers photographs of real boards to the openings of the table's own playfield picture, and `tools/bally_board_register.py` checks every position against them with a limit of 0.02. The photographs are c-repro (118 controls, leave-one-out error at most 0.0054), c-top (117 controls, leave-one-out error at most 0.0141), c-under (112 controls, leave-one-out error at most 0.0116), c-wired-a (28 controls, leave-one-out error at most 0.0115). They confirm 99 of the table's positions and give 31 that the table does not have or has wrong. A measured position is rounded to three decimals.

These positions lie outside the controls of a photograph and are accepted by the extrapolation rule of `docs/SPATIAL.md`:

- `device.outhole-kicker.emitter`: c-top: 0.0208 beyond its controls, 2 controls held out over 0.1139, worst error 0.0047; c-repro: 0.0208 beyond its controls, 2 controls held out over 0.1139, worst error 0.0029; the two boards agree within 0.0021.
- `gi.general-illumination.left-side-1`: c-top: 0.0078 beyond its controls, 2 controls held out over 0.0225, worst error 0.0069; c-repro: 0.0098 beyond its controls, 3 controls held out over 0.0225, worst error 0.0043; the two boards agree within 0.0022.
- `gi.general-illumination.rear-right`: c-top: 0.084 beyond its controls, 19 controls held out over 0.2045, worst error 0.0135; c-repro: 0.0701 beyond its controls, 12 controls held out over 0.1551, worst error 0.0049; the two boards agree within 0.0061.
- `lamp.unnamed-115.emitter-1`: c-top: 0.0375 beyond its controls, 10 controls held out over 0.1231, worst error 0.0047; c-repro: 0.0365 beyond its controls, 9 controls held out over 0.0737, worst error 0.002; the two boards agree within 0.0017.
- `lamp.unnamed-83.emitter-1`: c-top: 0.0062 beyond its controls, 2 controls held out over 0.0362, worst error 0.0015; c-repro: 0.0032 beyond its controls, 2 controls held out over 0.0362, worst error 0.0027; the two boards agree within 0.003.
- `switch.inline-back-target.sensor`: c-top: 0.0295 beyond its controls, 5 controls held out over 0.0728, worst error 0.0036; c-repro: 0.0295 beyond its controls, 5 controls held out over 0.0728, worst error 0.0036; the two boards agree within 0.0015.
- `switch.left-outlane.sensor`: c-top: 0.0187 beyond its controls, 2 controls held out over 0.0795, worst error 0.0052; c-repro: 0.0118 beyond its controls, 2 controls held out over 0.0795, worst error 0.0054; the two boards agree within 0.003.
- `switch.orbs-right-lane-target.sensor`: c-top: 0.0208 beyond its controls, 2 controls held out over 0.1329, worst error 0.0074; c-repro: 0.0183 beyond its controls, 2 controls held out over 0.1329, worst error 0.0031; the two boards agree within 0.0041.
- `switch.outhole.sensor`: c-top: 0.0208 beyond its controls, 2 controls held out over 0.1139, worst error 0.0047; c-repro: 0.0208 beyond its controls, 2 controls held out over 0.1139, worst error 0.0029; the two boards agree within 0.0021.
- `switch.right-outlane.sensor`: c-top: 0.053 beyond its controls, 5 controls held out over 0.1134, worst error 0.0046; c-repro: 0.0275 beyond its controls, 2 controls held out over 0.1134, worst error 0.002; the two boards agree within 0.0052.
- `switch.tilt.panel`: c-under: 0 beyond its controls, largest leave-one-out error 0.0116; c-wired-a: 0.1621 beyond its controls, 20 controls held out over 0.3715, worst error 0.0168; the two boards agree within 0.0084.

## Excluded table objects

- Light objects parked in a row along the bottom edge (l1, l66, l68, l82, l84, l98, l100, l114), which are invisible placeholders for addresses the table lights through other objects or not at all
- l68a, l84a and l100a, playfield star inserts the table drives from the bare matrix positions 68, 84 and 100, which the AS-2518-43 cannot light; on a machine they are general illumination
- render doubles stacked on a placed object: l<n>a beside each main-board l<n>, l<n>mid and l<n>top beside each chamber bulb, and the sw<n>p, sw<n>a and sw<n>o primitives on each target
- bumperbiglight and bumpersmalllight helpers, whose timer_interval values are not lamp bindings, and the cabinet UndercabLight
- LEDnnn objects, which are the seven-segment display digits rendered as lights

## Unresolved

None.
