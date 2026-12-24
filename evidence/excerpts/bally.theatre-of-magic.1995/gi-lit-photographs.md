# Theatre of Magic — photographs of the playfield G.I. strings 03-05

Owners' photographs from Pinside, read on 2026-12-24. The post texts (`posts.json`), the photographs
and the camera fit are retained outside the repository at
`external:pinmame-review-artifacts/theatre-of-magic-1995/gi-wiring-photos/` (external evidence manifest
SHA-256 `614a2a24dae74761666eec11a23e16d001089e83712bfa8ecc1c1fe2ec12d05c`) and are not redistributed
here. Quotations are verbatim. Below, "string 3" is the printed string 03 (public G.I. 2, yellow),
"string 4" is 04 (public 3, green) and "string 5" is 05 (public 4, violet).

## Which strings are lit in each photograph

| Photograph | Post | What the picture shows | What is known about the strings |
| --- | --- | --- | --- |
| `444fe0f4…` | 3918502, club topic page 39 | Jets, top lanes, trunk's right side and right loop lit, both sides dark | String 3 alone, named by its owner: "my lights on string 4 and 5 are completely out, and not getting any GI lights. Slingshot and under all plastics on the sides are out." |
| `7e150aef…` | 3560601, club topic page 31 | Right side lit, all else dark | The post does not name the live string. The poster: "J121 has been burnt and it looks like someone used electrical taps to get power for the GI from the other pins". |
| `f276587d…` | 3560601, same machine | Left side, middle and right side lit | No string is named; every region of the playfield is lit. |
| `5615e5b8…`, `44450855…` | 7599433 and 7600220, club topic page 82 | Left curtain dark; right curtain and lane guides lit | The poster: "I keep blowing the fuse for GI string 4", "I’ve followed the green/white green pair to every bulb socket". The fuse fails again and again; whether it was in at the moment of the photographs is not said. |
| `f35ef326…` | 829165, club topic page 2 | Upper playfield only: lane guides and both curtains lit | No string is named. Another machine, whose owner writes of a "gold mirror with the lights", so its back panel is modified. It is used for a dome's place only, not for strings. |

## What is lit

| Bulbs (retained table's Light objects) | `444fe0f4` (3) | `7e150aef` (right side) | `f276587d` (every region) | String |
| --- | --- | --- | --- | --- |
| Three amber top-lane guides: light28, light30, light31 | lit | dark | lit | 3 |
| Three jet bumpers: l1, l2, l3 | lit | dark | lit | 3 |
| Right of the trunk: light32; right loop: light001 | lit | dark | lit | 3 |
| Left slingshot and left inlane: light002, light003, light010, light011 | dark | dark | lit | 4 |
| Left side under the ramp: light9, light14 | dark | dark | lit | 4 |
| Right slingshot and right inlane: light004, light005, light012, light013 | dark | lit | lit | 5 (light004, light005 open) |
| Right side: light13, light16 and the row under the wire ramp light12, light15, light17 | dark | lit | lit | 5 |
| Rear right corner: light015, light36 | dark | lit | lit | 5 |
| Back panel, three red bulbs behind the left curtain | dark | dark | lit | 4 |
| Back panel, two red bulbs behind the right curtain | dark | lit | lit | 5 |

`7e150aef` is an observation, not a string test. The connector of that machine was burnt and tapped. What it
shows is one group of bulbs lit and all others dark. All five sockets that both readings give a violet
feed (next section) are in the lit group, and none of those with an agreed yellow or green feed is, so the group
is read as string 5. That is a lighting pattern, not a trace of the wires.

In `5615e5b8` the left curtain is dark, and the two right curtain bulbs and the three lane guides are lit. That
agrees with the table above if the fuse of string 4 was out when the picture was taken, which the post does not say.
It is supporting evidence only.

Only `444fe0f4` has its live string from its owner. For strings 4 and 5 the last column is therefore proven
only for the sockets with an agreed feed colour in the next section. For light002, light003, light010,
light011 and the left curtain (4), and light004, light005, light012, light013, light13, light16 and the right
curtain (5), it follows from the group they light with.

The photographs do not show the four sockets at the rear left (light8, light18, light24, light25)
well enough to tell. The trunk, the ring magnet and the left ramp stand in front of them, and no lit
bulb is visible at light24 or light25 even in `f276587d`, where every region is lit.

## Wires at the sockets

Two photographs of the underside of one stripped machine: `af4a2484…` (post 4788042) and `bbff3562…`
(post 4979864), topic "Theatre of Tragic...rebuilding a classic". The thick two-wire harness feeds
carry the strings' own colours: yellow with white-yellow, green with white-green, violet with
white-violet. Thin yellow pairs join neighbouring sockets on every string and say nothing about the
string. A second reader, who was given numbered positions without the table's objects or the expected
strings, read the same photographs.

| Bulb | What was read at the socket | Feed | Second reader's confidence |
| --- | --- | --- | --- |
| light019 | thick yellow and thick white-yellow soldered on | yellow (3) | high |
| light001 | thin pair from light019 | yellow (3) | high |
| light016 | thin pair from light001 | yellow (3) | medium |
| light37 | thick yellow and white-yellow soldered on | yellow (3) | high |
| light34 | thick yellow and white-yellow soldered on | yellow (3) | medium |
| light32 | thin pair from light34 | yellow (3) | medium |
| light26 | thin pair from light32 | yellow (3) | medium |
| light10 | two thick green and white-green soldered on | green (4) | high |
| light11 | thin pair from light10 | green (4) | high |
| light14 | two thick green and white-green soldered on | green (4) | high |
| light9 | thin pair from light14 | green (4) | medium |
| light12 | thick violet and white-violet soldered on | violet (5) | high |
| light15 | thin pair from light12 | violet (5) | high |
| light17 | thin pair from light15 | violet (5) | high |
| light015 | thick violet and white-violet soldered on | violet (5) | high |
| light36 | thin pair from light015 | violet (5) | high |

Both readings agree on the feed of every row. What the wires at the socket look like is given as the second
reader wrote it.

Readings that stay open:

- light31: the second reader saw green and white-green wires at this socket. The top-lane switches'
  matrix wires use the same colours and run past it, and the guide it lights is lit in `444fe0f4`
  with string 4 dead, so the photograph of the lit machine decides.
- light27: a green wire crosses it (second reader, low confidence).
- light004, light005: green wires seen near the socket (second reader, medium and low confidence); the
  slingshot switches sit beside them. Both are lit in `7e150aef` with the violet group, which disagrees with
  the green reading, so their string is not settled by direct evidence.
- light18: green (second reader, low confidence). light8, light24: no colour could be read.
- light25: only a thin yellow pair can be seen at the socket. It leaves towards light24, away from
  light26, whose own pair runs to light32.
- Left lightning slot, about x 0.1285, y 0.4184: a lay-down part with two thick green and two thick
  white-green wires. The first reading is a lamp socket on string 4. The second reader could not see a
  bulb seat and called it a switch or opto, with low confidence, and the retained table lights the slot
  with `Light.f26b` for solenoid 26. It is not placed.
- light018, light020, light2, light20: sockets seen, no feed colour readable.

The owner whose string 4 blows its fuse also wrote (post 7609972, topic 337855): "the GI4 string will
consistently blow when the center loop post fires". light25 is the G.I. socket next to the center loop
post coil (table x 0.317, y 0.272); light26, the next nearest, is on string 3. Together with another
owner's single fuse for "the entire left side GI from flippers to back" (`gi-playfield-field-reports`)
this points to string 4 for light25, and through the shared pair for light24. It is an inference from a
fault, not a reading of either bulb.

light009 has no socket and no hole. The bare board of the same machine (`513170bd…`, post 4989141) is
undrilled there, and the second reader saw nothing at that position. The same photograph shows
lamp-size holes exactly at light24, light25, light26 and light27.

## Flashlamp sockets of solenoids 25-28

The arrows of the Solenoid/Flashlamp Locations drawing pick the places; the coordinates are those of the
retained table's object at each arrow. The second reader was asked what is at each place in the two
photographs of the underside, without being told what to expect. Positions are pixels in the retained files.

| Object | `bbff3562` | `af4a2484` | Second reader |
| --- | --- | --- | --- |
| `Light.f25f`, solenoid 25 | 2326, 635 | 442, 680 | socket, medium confidence, both photographs |
| `Light.f26`, solenoid 26 | 1031, 717 | 593, 1709 | tubular socket holding a bulb, medium confidence, `af4a2484` only |
| `Light.F27`, solenoid 27 | 621, 1846 | 1443, 1878 | tubular socket with bulb, medium confidence, both photographs |
| `Light.f28d`, solenoid 28 | 872, 1368 | 1112, 1762 | lay-down socket, medium confidence, both photographs |
| `Light.f26d`, solenoid 26 | 531, 862 | 733, 2033 | no socket seen, a coil bracket and harness cover the place |
| `Light.F27d`, solenoid 27 | 1044, 2025 | 1570, 1603 | no socket seen, only a slot |

The two domes on the playfield, `Primitive.Flasherbase3` (solenoid 25) and `Primitive.Flasherbase1` (solenoid
28), were not read on the underside.

## Bulbs on the back panel

Post 6940767 (club topic page 72): "my ToM had 3 nonfunctioning flashers in the back board (behind the
curtains: 2 on the left, 1 on the right)". Post 7185601 (page 76): "I also did not do anything yet with
the GI bulbs along the backboard. They are the ones behind the \"red curtains\"." "I think there are less
than 6".

The bulbs' positions were measured in two photographs. A pinhole camera was fitted to playfield inserts
with known positions, and each bulb's line of sight was cut with the back panel plane, y 0.1666 (the
retained table's mirror seam, `Primitive.PFmirror` at y 432.1 of 2594.1)
(`back-panel-camera-fit.json`, `back_panel_camera_fit.py`).

| Point | `f276587d` (24 inserts, 1.6 px rms) x, height | `7e150aef` (24 inserts, 1.2 px rms) x, height |
| --- | --- | --- |
| Left, low | 0.0281, 156 | dark |
| Left, upper outer | 0.1075, 257 | dark |
| Left, upper inner | 0.2635, 272 | dark |
| Right, upper | 0.9102, 239 | 0.9230, 246 |
| Right, low | 0.9884, 140 | 0.9916, 144 |
| Check: panel's left edge (expected 0) | -0.0001 | |
| Check: panel's right edge (expected 1) | 1.0157 | 1.0023 |
| Check: mirror's left edge | 0.5359 | 0.5318 |
| Check: mirror's right edge | 0.8723 | 0.8708 |

Heights are in the table's units above the playfield. The checks were not used in the fit. The two right bulbs
were measured in two photographs, the three left bulbs in one.

The three red flasher domes sit on the same panel: two behind the left curtain, one behind the right.
In `f35ef326` the inner left dome lies at x 0.186, between the two upper bulbs. The outer left dome is
near x 0.081 (`5615e5b8`, give or take 0.03) and the right dome near x 0.97 (`5615e5b8`). These three are
visual estimates against the panel's edges and bulbs, not part of the camera fit.
