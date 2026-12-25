# Pirates of the Caribbean (Stern, 2006) spatial review

Partial: four of the 55 G.I. lamps stay observed, the ship's two spot lights (emitters 12 and 13), the chest's spot light (26) and the LED of the ramp's island (39). Every other used or optional device has a placement that a second source confirms, or a disclosed projection onto such a part, or a controlled not-applicable record. The ROM's service tests name every switch, coil and lamp and settle the bumpers' order; the drilled board and the coil location drawing settle where the bulbs of flash lamps 22 and 30 sit. No conflict is open.

- Placed devices: 154, placements: 216, validated: 212
- Devices with a controlled not-applicable record: 93
- Coordinates: x/952.0 and y/2155.0 of the retained table (SHA-256 `d69fea24ad8d1dd4fc49c84214e71b448d6a602b6ef768a329a55a94f15aad59`)
- Table objects confirmed by the manual's location drawings: 115 of 115 (`tools/seeds/stern/pirates-of-the-caribbean-2006-callouts.json`)
- Measured places: `tools/seeds/stern/pirates-of-the-caribbean-2006-register.json` and `tools/seeds/stern/pirates-of-the-caribbean-2006-cameras.json`, checked by `tools/pirates_of_the_caribbean_register.py`

## What the places stand for

- trough switches (18-20) and up-kicker (coil 1, switches 21 and 22): The centre of the ball that rests at the switch, on the line of the trough's slot in the board. Both opto beams of the up-kicker watch the same ball's place, one above the other.
- autoplunger (coil 2): Shooter-lane switch 23, where the ball it strikes rests.
- flipper end-of-stroke switches (81, 83): The flipper's shaft; the contacts sit on the flipper assembly below the board.
- ship motor and limit switches (coil 21, switches 62 and 63): The middle of the motor frame below the ship; no single point on the frame is claimed for any of the three.
- sails (coils 5 and 28): The ship's outline, whose middle stands for the two coils in the hull.
- chest lid (coil 4): The lid's hinge edge, which the coil moves from below.
- slingshots (25, 26), bumpers (9-11), flippers (15, 16), eject hole (18): The part the coil moves or clears, not the coil body.
- back panel (lamps 33-39 and 78-80, G.I. emitters 27-36, one bulb each of flash lamps 22 and 30): The position along the panel, at the rear edge (y = 0).
- raised G.I. lamps (emitters 12, 13, 26, 37, 38 and 39): The lamp above the playfield, seen from straight above.

## Disclosures

- The drawings are pages of one manual and count as one source, so none of them checks another.
- Six G.I. lamps stand above the playfield, where no drawing or bare board shows their place. Photographs of two machines, each with its own cameras, place the part that holds each of them: a hood's front screw, the rear screw of the ramp's island, or the plate at a reflector's neck. register.lamp_offsets gives the way from there to the lamp and how far the lamp can stand from that place, with its basis.
- Two measures of the cameras' uncertainty are given, and a place counts as validated only on the stricter one. On the less strict one, mixed, all six agree between the two machines within the limit. On the stricter one, worst, the rear island screw behind the ramp's third lamp (emitter 39) and the plate of the chest's spot light (emitter 26) differ by 0.026, just beyond the limit of 0.025, and for the chest's spot light the cameras' uncertainty on one machine and the lamp's play add up to 0.0251. These two placements therefore stay observed.
- The ramp's third lamp (emitter 39) lies under an opaque decal and shows on no photograph. Its place comes from the screw that holds its socket and from the manual's drawing of the socket.
- The three reflectors can be turned on their brackets. Their plates stand 0.005 to 0.008 apart on the two photographed machines. Two independent readers read the rim of the chest's reflector (26) on both machines, but could not make out the rims of the ship's two (12 and 13), except for one uncertain read. Their direction is a single reading made with the plates' places known, so these two placements stay observed.
- The back panel stands upright at the rear edge, so its lamps differ in height rather than in y. Their x is measured on the G.I. page's drawing, and photographs of one machine put every one of them within 0.02 along the panel; register.panel gives both positions and the difference for each.
- The three upper trough switches rest on the size of a ball, the slot in the board and the manual's side view of the trough; no photograph shows them.
- The relay board of the ship motor (27) is measured on the drawing of the underside; one photograph of an underside confirms it.
- The coin door's G.I. bulbs are counted, not placed.

## Unresolved geometry

- `gi.0.emitter.12`, `gi.0.emitter.13`: the lamp can be turned on its bracket, and no second reader could make out which way its reflector points. Resolution path: Find photographs of two machines without the right ramp over the ship's spot lights, or taken from their open side, on which two readers can read the reflectors' rims, and place the lamps from them.
- `gi.0.emitter.26`, `gi.0.emitter.39`: the place passes only the less strict of the two tests of the cameras' uncertainty. Resolution path: Add photographs of a third machine that show the chest's reflector and the rear screw of the ramp's island among enough printed features, or measure both parts on a machine.

The holders of these lamps on the two machines, and both tests:

| Emitter | Holder | First machine | Second machine | Apart | Stricter test, one machine / between machines | Less strict test |
| --- | --- | --- | --- | --- | --- | --- |
| 12 | the plate at the reflector's neck | x 0.265, y 0.293 (3 photographs) | x 0.260, y 0.294 (2 photographs) | 0.005 | 0.0214 / 0.013 | 0.0164 / 0.008 |
| 13 | the plate at the reflector's neck | x 0.551, y 0.241 (3 photographs) | x 0.544, y 0.238 (2 photographs) | 0.007 | 0.0164 / 0.013 | 0.0154 / 0.010 |
| 26 | the plate at the reflector's neck | x 0.851, y 0.460 (2 photographs) | x 0.857, y 0.456 (3 photographs) | 0.008 | 0.0251 / 0.026 | 0.0171 / 0.016 |
| 39 | the rear screw of the narrow island at the ramp's right | x 0.877, y 0.170 (3 photographs) | x 0.871, y 0.184 (3 photographs) | 0.015 | 0.0195 / 0.026 | 0.0175 / 0.020 |

## Lamps above the playfield

Distances are in shares of the playfield's width and length. The limit is 0.025. "Apart" compares the holding part's place on the two machines; "own" is the cameras' uncertainty on one machine plus the lamp's play around its place.

| Emitter | Lamp | Way from the holder | Lamp's play | Own, strict / less strict | Apart, strict / less strict |
| --- | --- | --- | --- | --- | --- |
| 12 | spot-ship-left | +0.013, -0.007 | 0.014 | 0.021 / 0.016 | 0.013 / 0.008 |
| 13 | spot-ship-right | -0.010, -0.007 | 0.012 | 0.016 / 0.015 | 0.013 / 0.010 |
| 26 | spot-chest | -0.008, -0.006 | 0.010 | 0.025 / 0.017 | 0.026 / 0.016 |
| 37 | hood-left | +0.000, -0.015 | 0.006 | 0.011 / 0.010 | 0.020 / 0.017 |
| 38 | hood-right | +0.000, -0.015 | 0.006 | 0.011 / 0.010 | 0.023 / 0.019 |
| 39 | ramp-screw | -0.001, +0.013 | 0.011 | 0.019 / 0.018 | 0.026 / 0.020 |

- hood-left: the LED stands in the ramp's light hole, .4 of the way from the front screw of the hood to its rear one, on a photograph of the bare ramp and on the manual's drawing (PDF 113) alike; the two screws are 1.65 inches apart on the photographs of both machines.
- hood-right: the LED stands in the ramp's light hole, .4 of the way from the front screw of the hood to its rear one, on a photograph of the bare ramp and on the manual's drawing (PDF 113) alike; the two screws are 1.65 inches apart on the photographs of both machines.
- ramp-screw: the lay-down socket hangs from the other screw of the island, whose square tab shows on photographs of six machines, 2.2 inches nearer the player on the machine whose three photographs give this place; the manual's drawing (PDF 113) points the bulb to the rear and puts its middle about 1.6 inches from that screw, which is under the rear end of the island's opaque decal. The allowance covers the length of the bulb and the reading of that drawing.
- spot-chest: the bulb stands somewhere between the plate and the reflector's rim, which two readers put .8 inches further along the reflector's axis on both machines; the place is the middle of that way.
- spot-ship-left: the bulb stands somewhere between the plate and the reflector's rim, .8 inches along its axis as on the chest's reflector of the same kind; the place is the middle of that way; the reflector's direction is one reading made with the plate's place known, because two readers who did not know it could not make out the rim behind the ramp's plastic.
- spot-ship-right: the bulb stands somewhere between the plate and the reflector's rim, .8 inches along its axis as on the chest's reflector of the same kind; the place is the middle of that way; the reflector's direction is one reading made with the plate's place known, because two readers who did not know it could not make out the rim behind the ramp's plastic.

## Back panel

| Part | x on the drawing | x on photographs | Difference |
| --- | --- | --- | --- |
| flash-22-panel | 0.383 | 0.387 | 0.004 |
| flash-30-panel | 0.921 | 0.920 | 0.001 |
| lamp-33 | 0.064 | 0.072 | 0.008 |
| lamp-34 | 0.113 | 0.121 | 0.008 |
| lamp-35 | 0.163 | 0.166 | 0.003 |
| lamp-36 | 0.212 | 0.216 | 0.004 |
| lamp-37 | 0.261 | 0.267 | 0.006 |
| lamp-38 | 0.311 | 0.316 | 0.005 |
| lamp-39 | 0.360 | 0.364 | 0.004 |
| lamp-78 | 0.645 | 0.645 | 0.000 |
| lamp-79 | 0.734 | 0.730 | 0.004 |
| lamp-80 | 0.824 | 0.818 | 0.006 |
| panel-gi-1 | 0.094 | 0.092 | 0.002 |
| panel-gi-10 | 0.896 | 0.890 | 0.006 |
| panel-gi-2 | 0.183 | 0.182 | 0.001 |
| panel-gi-3 | 0.272 | 0.270 | 0.002 |
| panel-gi-4 | 0.361 | 0.360 | 0.001 |
| panel-gi-5 | 0.450 | 0.450 | 0.000 |
| panel-gi-6 | 0.539 | 0.536 | 0.003 |
| panel-gi-7 | 0.628 | 0.628 | 0.001 |
| panel-gi-8 | 0.718 | 0.718 | 0.000 |
| panel-gi-9 | 0.807 | 0.804 | 0.003 |

## Table objects that were left out

- l27D, l27e, l27f -- second Light object at each of the three pop-bumper positions already placed from l27c, l27b and l27a; the manual prints POP BUMPER (X3), so three placements, not six.
- l24B, l32b, l40b, l48b, l56b -- Flasher objects the retained script drives from the matching Light's own state (MiscTimer_Timer sets l24B.visible = L24.state and so on). Render doubles of the 520-5258-00 HEART LED PCB, not additional bulbs.
- GISpot1b, GISpot2b, GISpot3b -- Flasher render doubles the same timer drives from GISpot1-3's own state; general-illumination effects, not matrix lamps.
- GISpot1b3 -- a fourth spot-flasher parked at raw (-1295.169, 3806.534), far outside the playfield bounds; a table modelling leftover, excluded rather than clamped.
