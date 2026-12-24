# Paragon (Bally 1979) spatial audit

Coverage: **author_ready**.

The coordinate source is the retained `Paragon (Bally 1979).vpx` (bord v2.37) at SHA-256 `3c83b8787112f82880ae7c3ff2f6fbddb846029562359300db13691ea8dcb094`, bounds `left=0 top=0 right=1257 bottom=1974`, so a coordinate taken from the table is x/1257 and y/1974 rounded to six places. One measured on a photograph or on the table's playfield scan is rounded to three. The lower flipper pivots land at y 0.832 and the drain at 0.952.

Placements by status: 129 validated. Cabinet, backglass, option-switch and unused devices carry controlled `not_applicable` records (22 cabinet_or_service, 32 dip_switch, 22 unused).

## Evidence decisions

- Switch and coil placements are the objects the script binds, checked against the manual's Figure V with `tools/drawing_callouts.py`: 34 of 36 checked placements land within 0.07 normalized of their own callout under both the control fit and the leave-one-out callout fit. Figure V prints solenoid self-test numbers in squares and switch numbers in circles, so the two are checked as separate pages of one image. The numbers of the rest are printed too far from their part to confirm it (`switch.500-point-rebound.upper-rebound`, 0.075; `switch.right-slingshot.sensor`, 0.082); the photographs below decide those.
- Lamp placements are the table lights L<address>. Every one but 59 sits on an insert whose art names it (bonus values, the two PARAGON rows, golden-cliff, drop-target and waterlane values, the 2x/3x/5x multipliers, SHOOT AGAIN, the saucer special and the 5X treasure insert); the two uncaptioned Treasure Chamber inserts take the captions printed on the plastic beside them (SPECIAL above EXTRA BALL); the four uncaptioned spinner inserts follow the factory sheet's numbering, 1 at the bottom to 4 at the top, and a fifth insert below them is general illumination. Lamp 59, the credit indicator, has no insert: its socket stands in a hole under the apron's credit window.
- Each slingshot has two leaf switches on one address, placed at the two holes behind the rubber. The panel tilt is placed; the plumb bob and ball tilt on the same address are in the cabinet.
- The spinner is the table's object. It lies 0.0009 from the line between the two posts that carry it on the photographs and 0.0131 from that line's middle.
- The rebound switches 27 and 34 have parallel contacts; each contact has its own placement, the rubbers being connected pieces of the baked collidable primitives sw27a (two pieces) and sw34b, whose OBJ vertices scaled by the primitive size give world coordinates (checked on the visible baked primitive rubbers_visible against a vpxtool OBJ export).
- Switch 8 and the outhole kicker take the table's Drain kicker, the outhole Figure V marks; the BallRelease kicker in the shooter lane is a table helper.
- The in-line drop-target reset is projected onto the centre of its four targets and the waterfall reset onto its middle target; both coils are hidden assemblies under their banks.
- Backbox lamps 11, 13, 27, 29, 45 and 61, the knocker, the coin lockout, the K1 relay, all cabinet and service switches, the DIPs and the displays take controlled `not_applicable` records.

## Positions measured on photographs

The frame is the table's own playfield scan, `Paragon_PF.webp`, which the table draws edge to edge. Most positions are read on it, because it shows every hole and insert flat and sharp; the spinner posts and the panel tilt, which it cannot show, are read on photographs. A read on the scan alone proves nothing about the machine, so each must be confirmed on a photograph. 10 photographs are fitted to it through the inserts, cut-outs and holes they share with it, and independent readers took the pixels without seeing any table or definition data.

| Page | Photograph | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `table-playfield` | Paragon_PF.webp of the retained table: a flat scan of the bare playfield, which the table draws edge to edge | the frame itself | - | - |
| `bare-playfield` | Pinside Paragon gallery: a bare playfield board from above, slightly tilted, no parts fitted | 114 | 0.0082 | 0.009 |
| `stripped-playfield` | Pinside Paragon gallery: a whole playfield from above with its plastics, posts and bumper caps off and empty lamp sockets in some holes | 114 | 0.004 | 0.0041 |
| `rear-half` | Pinside Paragon gallery: the rear half of a playfield from above, plastics off, bulbs fitted | 47 | 0.0068 | 0.0086 |
| `middle` | Pinside Paragon gallery: the middle of a playfield from above, some plastics on, spinner and drop targets fitted | 46 | 0.0052 | 0.0059 |
| `front-half` | Pinside Paragon gallery: the front half of a playfield from above, plastics off, bulbs fitted | 42 | 0.0025 | 0.0026 |
| `wired-underside` | Pinside Paragon gallery: a whole wired underside, player's end at the left, the player's right at the top | 69 | 0.0107 | 0.0111 |
| `wired-front` | IPDB 1755 image 35: the front of a wired underside of a three-flipper machine, player's end at the top | 18 | 0.0042 | 0.0082 |
| `wired-whole` | IPDB 1755 image 18: a whole wired underside, 480x640, player's end at the top | 11 | 0.0173 | 0.0214 |
| `lit-rear-left` | Pinside Paragon gallery: the rear left of an assembled, lit machine, from the front right | 11 | 0.0015 | 0.003 |
| `lit-right` | Pinside Paragon gallery: the right side of an assembled, lit machine | 10 | 0.0012 | 0.0016 |

The largest offset between a measured position and any of its checks is 0.0138, against a limit of 0.02 normalized; generation fails beyond it. Controls enclose every position, both where it is measured and in a photograph that checks it.

| Position | x | y | Check offsets |
| --- | ---: | ---: | --- |
| `flipper.left-lower` | 0.334 | 0.832 | 0.0015, 0.0003, 0.0053, 0.0002 |
| `flipper.left-upper` | 0.18 | 0.526 | 0.0049, 0.0006, 0.0017 |
| `flipper.right-lower` | 0.595 | 0.832 | 0.0036, 0.0023, 0.0088, 0.0006 |
| `flipper.right-upper` | 0.67 | 0.765 | 0.0016, 0.0014, 0.002 |
| `left-slingshot.front` | 0.312 | 0.714 | 0.0027, 0.0009, 0.0007 |
| `left-slingshot.rear` | 0.287 | 0.667 | 0.004, 0.0014, 0.0013 |
| `rebound.lower` | 0.16 | 0.468 | 0.0043, 0.0007, 0.0039, 0.0009, 0.0011, 0.0112 |
| `rebound.upper` | 0.279 | 0.164 | 0.0022, 0.0022, 0.0037, 0.0041, 0.0073 |
| `right-slingshot.front` | 0.709 | 0.658 | 0.0011, 0.0009, 0.0013, 0.0003 |
| `right-slingshot.rear` | 0.75 | 0.616 | 0.0006, 0.0011, 0.0001, 0.0018 |
| `spinner.actuator-hole` | 0.281 | 0.3 | 0.0016, 0.0014, 0.0035 |
| `spinner.left-post` | 0.171 | 0.323 | 0.0081 |
| `spinner.right-post` | 0.296 | 0.296 | 0.0067 |
| `tilt.panel` | 0.411 | 0.851 | 0.0095, 0.0119 |

The 54 lamp positions check the table's lights, whose own coordinates the definition keeps; their offsets are in the JSON report. The rebound rows are the switch holes behind the two rubbers, and the flipper rows the shaft holes. The panel tilt stands clear of the wood, so its two checks are compared with the two lower flipper shafts, which stand out in the same way.

## General illumination

The playfield string `gi.general-illumination` has 27 bulbs. The back box and coin door strings have their own devices and no playfield position.

| Socket | x | y | Check offsets | What shows a socket there |
| --- | ---: | ---: | --- | --- |
| `gi.bottom-thumper-bumper` | 0.141 | 0.658 | 0.0041, 0.0119, 0.0012 | an empty socket (`stripped-playfield`) |
| `gi.center-thumper-bumper` | 0.525 | 0.379 | 0.0024, 0.0039, 0.0094, 0.0012 | an empty socket (`stripped-playfield`); a bulb in the open bumper (`rear-half`) |
| `gi.in-line-targets-front` | 0.093 | 0.452 | 0.0043, 0.0011, 0.0013, 0.0008, 0.0012, 0.0012 | a bulb (`middle`); a bulb (`front-half`) |
| `gi.in-line-targets-rear` | 0.065 | 0.395 | 0.0038, 0.0013, 0.0027, 0.0024, 0.0042, 0.0024 | the socket from below (`wired-underside`) |
| `gi.left-slingshot-front` | 0.299 | 0.734 | 0.0028, 0.0009, 0.0012, 0.0038, 0.0081, 0.0028 | a bulb (`front-half`); the socket from below (`wired-underside`) |
| `gi.left-slingshot-rear` | 0.267 | 0.653 | 0.0044, 0.0021, 0.0012, 0.0016, 0.0014 | a bulb (`front-half`); the socket from below (`wired-underside`) |
| `gi.left-thumper-bumper` | 0.439 | 0.285 | 0.0034, 0.0066, 0.0002, 0.0008 | an empty socket (`stripped-playfield`); a bulb in the open bumper (`rear-half`) |
| `gi.left-wall-front` | 0.057 | 0.534 | 0.0041, 0.001, 0.0014, 0.001, 0.0091, 0.0023 | a bulb (`middle`); a bulb (`front-half`); the socket from below (`wired-underside`) |
| `gi.left-wall-rear` | 0.054 | 0.143 | 0.0074, 0.0003, 0.0086, 0.0013, 0.0029, 0.0017 | an empty socket (`stripped-playfield`); a bulb (`rear-half`); the socket from below (`wired-underside`); a glow on the lane floor (`lit-rear-left`) |
| `gi.rear-centre-left` | 0.273 | 0.023 | 0.0082, 0.0016, 0.0035, 0.0021 | an empty socket (`stripped-playfield`); a bulb (`rear-half`) |
| `gi.rear-centre-right` | 0.727 | 0.024 | 0.0051, 0.001, 0.0025, 0.0023 | an empty socket (`stripped-playfield`); a bulb (`rear-half`) |
| `gi.rear-left` | 0.133 | 0.064 | 0.009, 0.001, 0.001, 0.0062, 0.001 | an empty socket (`stripped-playfield`); a bulb (`rear-half`); the socket from below (`wired-underside`) |
| `gi.rear-right` | 0.865 | 0.065 | 0.0069, 0.0009, 0.0013, 0.0006 | an empty socket (`stripped-playfield`); a bulb (`rear-half`) |
| `gi.rear-right-corner` | 0.923 | 0.072 | 0.0078, 0.0006, 0.0023, 0.004, 0.0012 | a bulb in its socket, down in the large hole (`rear-half`) |
| `gi.right-slingshot-front` | 0.707 | 0.68 | 0.0019, 0.0011, 0.0019, 0.0033, 0.0082, 0.0014 | a bulb (`front-half`); the socket from below (`wired-underside`) |
| `gi.right-slingshot-rear` | 0.788 | 0.609 | 0.0013, 0.0013, 0.0005, 0.0007, 0.0053, 0.001 | a bulb (`middle`); a bulb (`front-half`); a lit bulb (`lit-right`) |
| `gi.right-thumper-bumper` | 0.615 | 0.285 | 0.0036, 0.0084, 0.0138, 0.0004 | an empty socket (`stripped-playfield`); a bulb in the open bumper (`rear-half`) |
| `gi.right-wall-rear` | 0.945 | 0.144 | 0.0058, 0.001, 0.0056, 0.0009 | an empty socket (`stripped-playfield`); a bulb (`rear-half`) |
| `gi.spinner-column` | 0.342 | 0.432 | 0.0045, 0.0007, 0.0004, 0.001, 0.0003, 0.0111, 0.0034 | the socket from below (`wired-underside`) |
| `gi.top-triangle-left` | 0.492 | 0.177 | 0.0033, 0.0006, 0.0024, 0.0025, 0.0084, 0.0024 | the socket from below (`wired-underside`); a lit bulb (`lit-rear-left`) |
| `gi.top-triangle-right` | 0.557 | 0.175 | 0.002, 0.0013, 0.0015, 0.0046, 0.0036 | a lit bulb, partly hidden by the target (`lit-right`) |
| `gi.treasure-chamber-front` | 0.177 | 0.257 | 0.0012, 0.0012, 0.0016, 0.0054, 0.0081, 0.001 | the socket from below (`wired-underside`); a strong glare on the lane guide, from a source the guide hides (`lit-rear-left`) |
| `gi.treasure-chamber-rear` | 0.238 | 0.212 | 0.0038, 0.0024, 0.0056, 0.0023 | a lit bulb (`lit-rear-left`) |
| `gi.waterfall-lane-front` | 0.898 | 0.483 | 0.0009, 0.0003, 0.0059, 0.0024, 0.0059, 0.0013 | the socket from below (`wired-underside`); a lit bulb with its socket beside it (`lit-right`) |
| `gi.waterfall-lane-rear` | 0.915 | 0.326 | 0.0005, 0.0011, 0.0045, 0.0023 | the socket from below (`wired-underside`) |
| `gi.waterfall-targets-front` | 0.844 | 0.422 | 0.0025, 0.0005, 0.0021, 0.0012 | a lit bulb behind the drop targets (`lit-right`) |
| `gi.waterfall-targets-rear` | 0.845 | 0.383 | 0.0029, 0.0003, 0.0058, 0.0022 | a lit bulb behind the drop targets (`lit-right`) |

The two lit photographs are fitted by the inserts they show. Most bulbs on them stand outside those inserts, so a light there says that the socket at the nearest hole is fitted, and its offset, taken at a glow above the wood and mostly extrapolated, places nothing: the holes themselves are measured on the scan and checked on the bare board. No other lamp hole lies as near to any of these lights. The glare at the front of the Treasure Chamber lane is weaker evidence than the rest: its reader left open whether it reflects the bulb behind it. The underside shows the socket there.

The inventory is closed from the wood's side. A reader listed the bare board's round holes of lamp size or larger that are not inserts, and the openings of its apron, 39 in all; the cut-outs for the saucers, targets and other mechanisms are not in the list. 22 are illumination sockets and 12 are other positions of the register. The rest:

- the apron's short slot, in which one wired underside shows a fitting and neither shows a lamp socket.
- the apron's long slot, through which the terminals of the outhole kicker's coil show from below: its grey and yellow wires are the playfield sheet's OUTHOLE KICKER wires 95 and 30.
- the apron's large hole at the front left, which the wired undersides show empty.
- the apron's round hole beside the outhole, under the terminals of the outhole switch.
- the outhole's own cut-out in the apron, where the ball rests on the kicker and switch assembly.

## Excluded objects

- Lights L11, L16, L27 and L29, which the table puts in the four star rollover buttons: the wired underside shows no socket there, only switch blades. Two of the clear caps glow on a photograph of a lit machine; with no socket beneath them, that light can only come from the bulbs around them.
- Lights GI_1, GI_23 to GI_43 and GIxx: general illumination. They serve as checks of the sockets measured on the photographs.
- The sw1a-sw4a and sw17a-sw19a secondary drop-target walls and the psw primitives: animation parts of the drop-target system.
- TriggerLF, TriggerRF and TriggerRF1: flipper physics helpers with no switch.
