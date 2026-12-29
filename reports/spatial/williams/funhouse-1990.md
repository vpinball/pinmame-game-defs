# FunHouse (Williams, 1990) spatial review

Status: author_ready. The physical machine record lives at `machines/author-ready/williams/funhouse-1990.json`.

The matching source is the retained known-working `Funhouse (Williams 1990)_1.3.vpx` at SHA-256 `69c37fa9a84e669a2934d6da0e5ee0277c4a0ef01e71eaa19e7271ba3396873e`. Its embedded script at SHA-256 `322fba2dec939b50e0730da8caca177545aa8f8bc055ba136360ae55deb4e863` is the runtime and causality authority. Exact playfield bounds are `left=0 top=0 right=964 bottom=2162`, and every canonical coordinate is x/964 and y/2162 rounded to at most six fractional places.

## Evidence decisions

- The embedded script is the runtime address and causality authority; the Williams manuals are the physical inventory, quantity, polarity, and wiring authority; pinned PinMAME owns controller topology; the retained table supplies geometry, checked against the factory location drawings.
- Each placement is the table object the script binds for the device: the trigger, target, kicker, bumper or slingshot wall for a switch, the object a solenoid callback moves, and for a lamp or flasher the Light the script fades, or the bulb the table models where the script flashes only a glow sprite (lamps 57 and 58 on their overhead BulbFil filaments). A primitive is placed at the centre of its world-space mesh bounds, never at its stored position: the Magic Mirror lamp glasses L71 and L74-L78 and the back-panel flasher domes.
- Drawing check: A placement is validated when its own callout on the factory location drawing (each callout paired with at most one placement of its label, nearest first) lands within 0.07 normalized of it under two least-squares fits of that page: one on independently read controls (jet-bumper caps and flipper pivots, or another crisp mechanism feature where balloons hide a pivot), and one, measured leave-one-out, on the page's other callout reads, from which any read beyond the limit is dropped. Placements without such a read keep their table status. Placements measured on a drawing are never checked against it. Pages: hb-5 (Solenoid Locations drawing; 8 controls, control leave-one-out at most 0.0483, 17 callout pairs), hb-7 (Lamp Locations drawing; 8 controls, control leave-one-out at most 0.047, 60 callout pairs), hb-9 (Switch Locations drawing; 8 controls, control leave-one-out at most 0.0451, 23 callout pairs). 100 of 102 checked placements agree; the others are second bulbs under an insert the drawing marks once.
- The November 1990 handbook prints the factory drawings at 600 dpi; they are the same artwork as the operations manual's 2-36, 2-38 and 2-40 drawings. Each page is fitted on its three jet-bumper caps, its three flipper pivots and its outer frame's top corners, which match the table bounds.
- A number the drawing prints with no leader in open space or along an edge marks no part, so it checks nothing; the placements whose only read is such a number are listed as excluded checks. The flashers 17, 23 and 24 each have a back-panel dome, which the drawing labels only in a leader-less row along the top rail.
- The three Steps switches (15, 26, 36) and the three Steps lamps (54, 55, 56) are drawing measurements: the drawing puts the switches on three wire slots across the Steps track and the lamps on small sockets on its left rail, while the table's invisible star triggers lie 0.06-0.07 from the slots, outside the drawn track and twice as far apart, and its raised `_finger_1` sign hotspots 0.05-0.08 from the sockets.
- Solenoid 8 (Multi-ball Release) is the lock-release gate primitive the script's MBRelease swings, where the drawing prints 8; the coils of Rudy's eyes and eyelids (25-28) project onto the eyelid assembly inside his head.
- Lamp 12 is `Gangway 100,000`: two Williams lamp-matrix pages and the physical playfield photograph agree, resolving the older lamp-location page's isolated `10,000` as a typo.
- Switch 63 is placed on the retained `ballrelease` kicker because the handbook locates it at the right trough and the script asserts and clears that exact switch as the kicker receives and releases the ball.
- FunHouse is pre-Fliptronics WPC-Alpha hardware. It has lower-right, lower-left, and upper-left direct-wired physical flippers. PinMAME publishes two button-driven synthetic sides at 45-48 for digital animation; the left callback drives both fitted left bats, and those virtual states have no playfield coordinates of their own.

## General illumination

Public G.I. names, wires, pins, fuses and triacs come from the L-9 ROM's T.6 test. Public 1 has three bulbs: the spotlight, the RudyShade Light under the table's lamp-shade primitives (Case 1), and two behind the rear sign panel, which no table models. For public 2 and 4 the retained 1.3 table draws a bulb at only some of the Lights its script drives (Case 2 GI_Upper, Case 4 GI_Lower), so the bulbs come from version 2.0c of the same table, which models a bulb (pBulb glass, pFiliment filament, pFBase base) under each Light its script assigns to the same public string (GI_UpperBulbs, GI_LowerBulbs). A table socket is a 2.0c bulb with a driven 1.3 Light within 0.01 normalized; of the co-located 1.3 render doubles the placement is the one that shows its own bulb mesh, else the one on a BulbFil filament primitive, else the one with the smallest falloff radius. Photographs of a playfield swap then decide which bulbs are fitted, and the photo register measures the holes, the apron bulbs and the sign bulbs. Both tables split the strings as the ROM's names do (Rudy's spotlight, rear playfield, front playfield) and as the owners traced the orange and violet strings, no retained table contradicts the split, and public 0 and 3 light only the backbox (docs/SPATIAL.md, G.I. string membership). The manuals draw no G.I. socket, and the coin-door and backbox bulbs are not counted, so no quantity is asserted.

- Public 1: 3 playfield bulbs.
- Public 2: 14 playfield bulbs, of which the tables model Light18 (pBulb21), Light24 (pBulb23), Light17 (pBulb22), Light25 (pBulb24), Light20 (pBulb20), Light19 (pBulb19), Light23 (pBulb18), Light21 (pBulb17), Light39 (pBulb16), Light12 (pBulb14), Light8 (pBulb15), Light13 (pBulb13), Light14 (pBulb12).
- Public 4: 13 playfield bulbs, of which the tables model LowerGI_B19 (pBulb8), Light38 (pBulb11), Light34 (pBulb9), Light35 (pBulb10), Light37 (pBulb7), Light33 (pBulb1), Light30 (pBulb6), Light29 (pBulb5), Light31 (pBulb2), Light27 (pBulb4), Light32 (pBulb3).
- Public 0 and 3: backbox only, controlled `cabinet_or_service` records.
- Not placed, RudySign1, RudySign2: f_refl glow sprites Case 1 drives on the rear sign panel; the two bulbs behind it are measured from photographs.
- Not placed, Light26: public 2 light and 2.0c bulb over an empty drilled hole; the factory and the rebuilt playfield have no socket in it.
- Not placed, Bottom_GI_32, Bottom_GI_39: public 4 render lights under the apron instruction cards; the two bulbs under the apron are measured from photographs.
- Not placed, LowerGI_B14: halo partner of LowerGI_B4 at Light33's socket, 0.014 normalized from it and on no bulb.
- Not placed, public 1 backbox branch, public 4 coin-door lamps: cabinet parts of playfield strings, not placed.

## Photo register

`tools/seeds/williams/funhouse-1990-photo-register.json` holds the pixel reads and `tools/playfield_register.py` fits them. Pixel reads by two separate readers who saw only gridded crops of the images and never table coordinates or definition data. One read the flat playfield picture and three of the apron photographs, the other the bare playfield, the two apron close-ups, the right side and both sign photographs. The curator matched each hole and screw to its part. Left out as controls: the front left notch and the shallow recess of bare-top, whose edges a clamp hides or lie below the printed surface, two artwork tips the readers marked as ambiguous, and on apron-lit one glare-covered clock insert and a lane slot under a wire guide, both marked low or landing far from every other control. Every check must land within 0.0125 of the playfield, controls within 0.02 of a position take no part in measuring or checking it, and all positions are inside their controls both where they are measured and on a photograph that checks them.

| Image | Controls | Largest residual | Largest leave-one-out |
| --- | ---: | ---: | ---: |
| apron-left | 8 | 0.0023 | 0.0129 |
| apron-lit | 26 | 0.003 | 0.0037 |
| apron-off-factory | 21 | 0.006 | 0.0078 |
| apron-off-new | 25 | 0.0028 | 0.0031 |
| apron-right | 8 | 0.0023 | 0.0058 |
| bare-top | 35 | 0.0092 | 0.0132 |
| right-side | 8 | 0.0013 | 0.0022 |
| scan | the frame itself | - | - |

| Position | x | y | Checks |
| --- | ---: | ---: | --- |
| `apron-left-socket-screw` | 0.136 | 0.949 | apron-off-new 0.0011, apron-left 0.001 |
| `apron-right-socket-screw` | 0.836 | 0.922 | apron-off-factory 0.0008, apron-off-new 0.0012, apron-right 0.0014 |
| `gi.string-2.emitter.1` | 0.157 | 0.027 | bare-top 0.0042, Light18 0.0029 |
| `gi.string-2.emitter.10` | 0.048 | 0.331 | bare-top 0.0028, Light12 0.0016 |
| `gi.string-2.emitter.11` | 0.187 | 0.334 | bare-top 0.0016, Light8 0.0044 |
| `gi.string-2.emitter.13` | 0.062 | 0.372 | bare-top 0.0023, Light13 0.002 |
| `gi.string-2.emitter.14` | 0.076 | 0.403 | bare-top 0.0023, Light14 0.002 |
| `gi.string-2.emitter.15` | 0.522 | 0.112 | bare-top 0.0011, Light22 0.002 |
| `gi.string-2.emitter.2` | 0.893 | 0.028 | bare-top 0.0044, Light24 0.001 |
| `gi.string-2.emitter.3` | 0.055 | 0.062 | bare-top 0.0052, Light17 0.0016 |
| `gi.string-2.emitter.4` | 0.951 | 0.065 | bare-top 0.0061, Light25 0.0015 |
| `gi.string-2.emitter.5` | 0.297 | 0.083 | bare-top 0.001, Light20 0.0026 |
| `gi.string-2.emitter.6` | 0.174 | 0.118 | bare-top 0.0023, Light19 0.0022 |
| `gi.string-2.emitter.7` | 0.538 | 0.131 | bare-top 0.0015, Light23 0.0029 |
| `gi.string-2.emitter.8` | 0.359 | 0.189 | bare-top 0.0008, Light21 0.0005 |
| `gi.string-2.emitter.9` | 0.164 | 0.275 | bare-top 0.0016, Light39 0.0028 |
| `gi.string-4.emitter.1` | 0.562 | 0.473 | bare-top 0.0025, LowerGI_B19 0.0013 |
| `gi.string-4.emitter.10` | 0.687 | 0.818 | bare-top 0.0012, Light27 0.0009 |
| `gi.string-4.emitter.11` | 0.199 | 0.823 | bare-top 0.0006, Light32 0.0019 |
| `gi.string-4.emitter.12` | 0.1 | 0.92 | apron-off-factory 0.0107, apron-lit 0.0052, apron-left 0.0116 |
| `gi.string-4.emitter.13` | 0.897 | 0.904 | apron-off-new 0.0111, apron-lit 0.0034, apron-right 0.0119 |
| `gi.string-4.emitter.2` | 0.06 | 0.507 | bare-top 0.0026, Light38 0.001 |
| `gi.string-4.emitter.3` | 0.119 | 0.57 | bare-top 0.0015, Light34 0.0027 |
| `gi.string-4.emitter.4` | 0.119 | 0.583 | bare-top 0.0022, Light35 0.0019 |
| `gi.string-4.emitter.6` | 0.214 | 0.767 | bare-top 0.0006, Light33 0.0021 |
| `gi.string-4.emitter.7` | 0.659 | 0.768 | bare-top 0.0017, Light30 0.0024 |
| `gi.string-4.emitter.8` | 0.767 | 0.793 | bare-top 0.0011, Light29 0.0007 |
| `gi.string-4.emitter.9` | 0.148 | 0.808 | bare-top 0.0008, Light31 0.0029 |

The two bulbs under the apron are read at the glass, which stands above the wood, so the photographs shift them against each other by up to 0.012; the screws of their sockets, on the wood, agree within 0.002.

The flat playfield picture has 51 drilled holes large enough for a socket. 24 hold a bulb. The others:

- (0.077, 0.033): rear left corner, large open hole; no socket at it above or below.
- (0.188, 0.087): the foot of a metal bracket stands over it; no socket.
- (0.945, 0.031): rear right corner, large open hole that passes a wiring harness.
- (0.412, 0.163): large open hole; no socket at it above or below.
- (0.896, 0.336): empty hole under the plate of the coil bracket below the playfield; no socket on the factory or the rebuilt playfield.
- (0.883, 0.392): wiring hole; no socket.
- (0.617, 0.428): left jet bumper footprint.
- (0.617, 0.458): left jet bumper footprint.
- (0.844, 0.416): right jet bumper footprint.
- (0.843, 0.446): right jet bumper footprint.
- (0.765, 0.502): front jet bumper footprint.
- (0.765, 0.532): front jet bumper footprint.
- (0.572, 0.496): wiring hole; no socket.
- (0.106, 0.554): wiring hole; no socket.
- (0.819, 0.578): the ball hole of the switch 67 kicker.
- (0.195, 0.715): slingshot plate, rear hole; one of the slingshot's switch holes.
- (0.228, 0.756): left slingshot plate, beside the bulb; a slingshot switch hole.
- (0.672, 0.717): slingshot plate, rear hole; one of the slingshot's switch holes.
- (0.638, 0.758): right slingshot plate, beside the bulb; a slingshot switch hole.
- (0.098, 0.844): the shaft of the step gate.
- (0.263, 0.844): the lower left flipper shaft.
- (0.604, 0.844): the lower right flipper shaft.
- (0.803, 0.957): passes the leads of the right apron lamp and the outhole coil.
- (0.722, 0.977): front wood under the apron, no part in the photographs.
- (0.537, 0.987): front wood under the apron, no part in the photographs.
- (0.1, 1.0): front edge of the board, cut by it; no socket.
- (0.876, 1.0): front edge of the board, cut by it; no socket.

The bulb of `gi.string-4.emitter.5` stands in a socket on top of the wood, not in a hole; one photograph puts it 0.0122 from its table Light.

- Sign panel, left bulb: x 0.677, measured from behind at 0.6734 (flanges), 0.6815 (screws); its glow from the front, a cross-check, is at 0.6813 (flanges), 0.6881 (screws); y 0.074 on the panel's line.
- Sign panel, right bulb: x 0.846, measured from behind at 0.8481 (flanges), 0.8443 (screws); its glow from the front, a cross-check, is at 0.8416 (flanges), 0.8398 (screws); y 0.097 on the panel's line.

## Drawing measurements

- `lamp.matrix-54.emitter.hb-7-socket` on hb-7 at pixel [439.5, 1492.0]: (0.188, 0.326). Steps Lights Frenzy lamp: centre of the small round socket printed just right of the number 54, the lowest of the three.
- `lamp.matrix-55.emitter.hb-7-socket` on hb-7 at pixel [398.0, 1381.0]: (0.167, 0.296). Steps Lights Ex. Ball lamp: centre of the small round socket printed just right of the number 55 below 56.
- `lamp.matrix-56.emitter.hb-7-socket` on hb-7 at pixel [375.0, 1221.5]: (0.157, 0.254). Steps 500,000 lamp: centre of the small round socket printed just right of the number 56 on the Steps track's left rail.
- `switch.matrix-15.sensor.hb-9-slot` on hb-9 at pixel [457.0, 1224.0]: (0.096, 0.27). Bottom step switch (Steps Lights Frenzy): centre of the lowest wire slot across the Steps track, where leader 15 ends on the slot's left end.
- `switch.matrix-26.sensor.hb-9-slot` on hb-9 at pixel [439.0, 1144.0]: (0.087, 0.249). Middle step switch (Steps Lights Ex. Ball): centre of the middle wire slot across the Steps track, where leader 26 ends on the slot's left end.
- `switch.matrix-36.sensor.hb-9-slot` on hb-9 at pixel [421.0, 1062.0]: (0.078, 0.227). Top step switch (Steps 500,000): centre of the uppermost of the three wire slots across the Steps track, midway between its rounded ends, where leader 36 ends on the slot's left end.

## Excluded checks

- `device.3-blue-flashers.emitter.1`: the drawing prints 17 only in the row of leader-less back-panel labels along the top rail, which does not draw the part, so it checks nothing; the placement is the table's Flupper dome primitive on the back panel.
- `device.3-clear-flashers.emitter.1`: the drawing prints 24 only in the row of leader-less back-panel labels along the top rail, which does not draw the part, so it checks nothing; the placement is the table's Flupper dome primitive on the back panel.
- `device.3-red-flashers.emitter.1`: the drawing prints 23 only in the row of leader-less back-panel labels along the top rail, which does not draw the part, so it checks nothing; the placement is the table's Flupper dome primitive on the back panel.
- `device.dummy-eject-hole.effect`: the drawing prints 16 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `device.eyelids-close.effect`: the drawing prints 27 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `device.eyelids-open.effect`: the drawing prints 26 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `device.eyes-left.effect`: the drawing prints 28 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `device.eyes-right.effect`: the drawing prints 25 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `device.kickbig.effect`: the drawing prints 3 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `device.mouth-motor.effect`: the drawing prints 21 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `device.outhole.effect`: the drawing prints 1 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `device.ramp-diverter.effect`: the drawing prints 2 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `device.trap-door-closed.effect`: the drawing prints 6 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `device.trap-door-open.effect`: the drawing prints 5 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `device.trough.effect`: the drawing prints 15 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `device.up-down-driver.effect`: the drawing prints 22 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `switch.matrix-16.sensor`: the drawing prints 16 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `switch.matrix-25.sensor`: the drawing prints 25 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `switch.matrix-27.sensor`: the drawing prints 27 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `switch.matrix-28.sensor`: the drawing prints 28 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `switch.matrix-32.sensor`: the drawing prints 32 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `switch.matrix-34.sensor`: the drawing prints 34 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `switch.matrix-35.sensor`: the drawing prints 35 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `switch.matrix-37.sensor`: the drawing prints 37 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `switch.matrix-38.sensor`: the drawing prints 38 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `switch.matrix-45.sensor`: the drawing prints 45 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `switch.matrix-46.sensor`: the drawing prints 46 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `switch.matrix-48.sensor`: the drawing prints 48 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `switch.matrix-51.sensor`: the drawing prints 51 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `switch.matrix-55.sensor`: the drawing prints 55 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `switch.matrix-56.sensor`: the drawing prints 56 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `switch.matrix-63.sensor`: the drawing prints 63 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `switch.matrix-65.sensor`: the drawing prints 65 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `switch.matrix-72.sensor`: the drawing prints 72 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `switch.matrix-73.sensor`: the drawing prints 73 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.
- `switch.matrix-74.sensor`: the drawing prints 74 with no leader where it names no single part (in open space, along an edge or inside a larger outline), so it checks nothing; the placement keeps its table status.

## Explicit projections

- pinmame.input.switch 73: Projected onto the retained table's Drain kicker object, shared with the outhole solenoid (1).
- pinmame.input.switch 76: Projected onto the trap door primitive's own rotation state (PrTrap.RotX); the retained script sets this switch programmatically rather than reading a separate contact-switch object.
- pinmame.output.solenoid 3: Projected onto switch 46's position; the retained script's bsHideout saucer helper shares switch 46's own kicker object.
- pinmame.output.solenoid 5: Projected onto the trap door primitive; open/close solenoids share the mechanism's own position with switch 76.
- pinmame.output.solenoid 6: Projected onto the trap door primitive; see solenoid 5.
- pinmame.output.solenoid 16: Projected onto switch 65's position; the retained script's bsRudy saucer helper shares switch 65's own kicker object.
- pinmame.output.solenoid 21: Projected onto switch 51 (Dummy Jaw) at Rudy's mouth; no dedicated jaw-motor VPX object exists apart from the head figure.
- pinmame.output.solenoid 22: Projected onto switch 51 (Dummy Jaw); see solenoid 21.
- pinmame.output.solenoid 25: Projected onto Rudy's eyelid assembly, the centre of the PrLids primitive's world-space mesh bounds, which spans both eyes.
- pinmame.output.solenoid 26: Projected onto Rudy's eyelid assembly; see solenoid 25.
- pinmame.output.solenoid 27: Projected onto Rudy's eyelid assembly; see solenoid 25.
- pinmame.output.solenoid 28: Projected onto Rudy's eyelid assembly; see solenoid 25.
- pinmame.output.gi 1: Emitters 2 and 3, the two bulbs behind the rear sign panel, are measured along the panel and projected onto it; they stand just behind it.

## Counts

- Placements: 177
- Located input addresses: 47
- Located output bindings: 93
- Inputs with a controlled `cabinet_or_service` record: 16
- Inputs with a controlled `constant` record: 1
- Inputs with a controlled `dip_switch` record: 8
- Inputs with a controlled `unused` record: 16
- Outputs with a controlled `cabinet_or_service` record: 5
- Outputs with a controlled `virtual` record: 21

## The lamp that can be turned

- `gi.string-1.emitter`: Rudy's spotlight: a lamp shade that can be turned on the screw that holds it. It was measured on 2 machines, up to 0.004 apart; the limit is 0.025. The machines stand 0.008 (machine 224940), 0.011 (machine 225284) from the place (0.76868, 0.317499). Six machines hold the shade on a post of its own: these two, that of Pinside ad 223381, that of the playfield swap, and those of pictures 8819 and 21285 at the Internet Pinball Database. That post is therefore taken for the factory's. Machine 204858 alone hangs the shade on the post of the clear plastic, so it is no evidence for the lamp's place. No factory source shows the mounting: the parts pages of the operations manual (printed pages 2-17 to 2-35) show neither the shade nor its post, and the playfield on the maker's flyer has no shade. So its own place counts. Over every lens that the photographs' controls allow it lies up to 0.013 from the placement with the two readers' own points, which decides, and up to 0.015 with all reads moved the worst way at once. The screw in its tab is at (0.831, 0.32), up to 0.005 apart on 2 machines. The shade of machine 204858, which is left out, is at (0.749, 0.34) on the one machine that shows it.

## Promotion decision

author_ready: every used switch, coil, motor, flasher, lamp and G.I. string has a validated placement or a controlled not-applicable record, every placement the factory drawings mark agrees with its callout, and the definition carries no conflict.

## Retained evidence

- Extraction manifest `external:pinmame-vpx-sources/williams/funhouse-1990/extracted-vpxtool.manifest.json`, SHA-256 `85620e05458bd72bc57c2e203001a0f35db9806431e66e07ee08f05e90346ba9`, 2212 files, 219908807 bytes.
- Version 2.0c table SHA-256 `45ee7c7bb500749feecabd96eef6b5ffe1d4a9ff4b611176bf1155a60ca2b413`, extraction manifest `external:pinmame-vpx-sources/williams/funhouse-1990/v2-0c/extracted-vpxtool.manifest.json`, SHA-256 `f05e57012e5f7290f74bd50e986e6668b5721c066cf9d1c0612c18747f5b7595`, 2695 files, 216969293 bytes.
- World-space OBJ export SHA-256 `ac1ab343fa91d845ae2deaed128a808499212e518c77cc2bac90a44f47453046`, retained at `external:pinmame-review-artifacts/funhouse-1990/vpx-world-obj`.
- Drawing-callout reads, tiles, overlays and generators: `external:pinmame-review-artifacts/funhouse-1990/callout-check`, manifest SHA-256 `8b177d15dccaa7c58c32061b1bdd5ec3fe0b52694c594b78e7c375b6d8f9948b`.
- Playfield-swap photographs and their pixel reads: `external:pinmame-review-artifacts/funhouse-1990/apron-photos`, manifest SHA-256 `d6fabe4d7fb94b13aa44f79a710ecf4c9e096966ce506c7c3e95887a243c59b0`.
- Human transcription of every printed table read from the rendered original manual pages: `external:pinmame-review-artifacts/funhouse/manual-transcription.md`.
- Maintainer-supplied November 1990 operator handbook SHA-256 `bb30eacaac0ee7001f59339102da5a1bfe528c2a4dbd63d2247e00fba89f1b13` and lower-playfield photograph SHA-256 `b56821de487adc55f128e4a94d8d55a4ef2c2e23cd1c0291f1118363c6ecaa81`.
