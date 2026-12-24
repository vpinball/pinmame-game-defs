# NBA Fastbreak (Bally, 1997) spatial blockers

Retained VPX SHA-256 `d4d242abc77c106d195310d6d8a66cd2d8c1ffadf9ec8ac8aacc588cc87cb912`; script `69537260b7bc976a136a8ea1a4bd63ce7e0c09f81c766eafcbb765e9cb0b1a31`; 2237-file extraction manifest `37bb4b83816dfdbd700b116035f026d71346292dda861b37bdb6057bab906ac1`; manual `c901d3301766fec9c55dea8d8be22e08cbdf1edfd1dee5c67716fa3f728ad551`.

Bounds: `left=0 top=0 right=964 bottom=2162`. Every canonical coordinate is x/964 and y/2162 rounded to at most six places (factory-drawing measurements to three).

## Placement status

- `validated`: 122 devices
- `observed`: 24 devices
- `candidate`: 0 devices
- controlled `not_applicable` records: 62
- used devices with no placement record: 1 (`gi.string-5`)

## Projection classes

- **switch:** The retained table's collision object for the switch (trigger, target, kicker, bumper or slingshot wall), chosen by what the script binds, observed and validated where the switch drawing's own callout agrees. The trough optos 31-35 are projected onto the trough's BallRelease kicker because the script derives them from a ball count; the five defender optos 51-55, which the table derives from its cvpmMech, are measured on the switch drawing, where each has its own leader.
- **lamp:** The script-driven Light's own centre (render doubles collapsed by the smallest falloff), validated where the lamp drawing marks the same insert; the In The Paint lamps 67, 68, 77 and 78, which the table draws only as Flupper domes, take the dome base. Lamp 61's two bulbs are both placed.
- **solenoid:** The object the solenoid callback moves (wall, gate, saucer kicker, magnet trigger, flipper, bumper, slingshot) or the Flupper dome base it lights, validated where the solenoid drawing's callout agrees. The defender motor lines 37/38 and the shot clock lines 39/40 have no table object and are measured on the drawing; the trophy insert flasher 22 has none either and is measured in the underside photograph.
- **gi:** The table's light at each socket, collapsed where bulbs are stacked; the hole of every one is confirmed on photographs of bare playfields. The strings do not follow the table's grouping: a socket's string comes from the light of two filmed machines and from the wires of a third, and a placement is validated only where the wire is settled too.
- **display:** The shot clock display at the midpoint of the table's two digit sprites on the backboard, observed.

## Drawing callout check

A placement is validated when its own callout on the factory location drawing (each callout paired with at most one placement of its label, nearest first) lands within 0.07 normalized of it under two least-squares fits of that page: one on independently read controls (jet-bumper caps and flipper pivots, or another crisp mechanism feature where balloons hide a pivot), and one, measured leave-one-out, on the page's other callout reads, from which any read beyond the limit is dropped. Placements without such a read keep their table status. Placements measured on a drawing are never checked against it. It validates 107 of the 120 placements it checks ([seed](../../../tools/seeds/bally/nba-fastbreak-1997-callouts.json)); the rest keep their observed status:

- `device.left-ramp-diverter.effect`: callout 03 on 2-41, 0.079 normalized away.
- `device.loop-gate.effect`: callout 06 on 2-41, 0.101 normalized away.
- `device.pass-left-2.effect`: callout 16 on 2-41, 0.076 normalized away.
- `device.pass-left-3.effect`: callout 26 on 2-41, 0.087 normalized away.
- `device.pass-right-3.effect`: callout 27 on 2-41, 0.079 normalized away.
- `lamp.matrix-61.emitter.1`: callout 61 on 2-45, every callout of this label marks a nearer placement.
- `lamp.matrix-67.emitter`: callout 67 on 2-45, 0.108 normalized away.
- `lamp.matrix-77.emitter`: callout 77 on 2-45, 0.079 normalized away.
- `switch.matrix-25.sensor`: callout 25 on 2-43, 0.170 normalized away.
- `switch.matrix-41.sensor`: callout 41 on 2-43, 0.079 normalized away.
- `switch.matrix-42.sensor`: callout 42 on 2-43, 0.243 normalized away.
- `switch.matrix-64.sensor`: callout 64 on 2-43, 0.169 normalized away.
- `switch.matrix-67.sensor`: callout 67 on 2-43, 0.262 normalized away.

## Underside photograph check

Pinside post 8353888, picture 4: 46 lamp-board sockets of inserts the lamp drawing validates are the controls, largest leave-one-out offset 0.0201. Table positions validated by a socket inside their outline:

- `lamp.matrix-28.emitter`: 0.0122
- `lamp.matrix-25.emitter`: 0.0024
- `lamp.matrix-27.emitter`: 0.0008
- `lamp.matrix-23.emitter`: 0.0023
- `lamp.matrix-22.emitter`: 0.0035
- `lamp.matrix-61.emitter.1`: 0.0023

Measured from a socket inside the outline, as the retained table has no object for it. The drawing's own callout confirms it:

- `device.trophy-insert-flasher.emitter`: (0.453, 0.743)

Sockets outside the outline, compared but not validated:

- `gi.string-4.emitter.1`: 0.0068
- `gi.string-4.emitter.2`: 0.0039
- `gi.string-4.emitter.3`: 0.0024
- `gi.string-4.emitter.4`: 0.0022
- `gi.string-4.emitter.5`: 0.0009
- `gi.string-4.emitter.6`: 0.0019
- `gi.string-4.emitter.7`: 0.0074
- `gi.string-4.emitter.8`: 0.0105

## Bare-playfield check

Holes, target slots and flipper shafts read on the retained table's picture of a bare board and on photographs of bare playfields ([seed](../../../tools/seeds/bally/nba-fastbreak-1997-photo-register.json)). The controls of at least one photograph enclose each place, and places and placements agree within 0.012. The table's picture has one more hole, at (0.452, 0.355), that no real board has; the light the table puts there is no socket and has no placement.

- `bare-whole`: 63 controls, largest leave-one-out error 0.0116
- `bare-rear`: 24 controls, largest leave-one-out error 0.0033
- `underside`: 36 controls, largest leave-one-out error 0.0081

| Place | x, y | Largest difference between pictures | Placements and their distance |
| --- | --- | --- | --- |
| gi.string-2.emitter.1 | 0.062, 0.641 | 0.0044 | `gi.string-2.emitter.1` 0.001 |
| gi.string-2.emitter.2 | 0.062, 0.583 | 0.0045 | `gi.string-2.emitter.2` 0.0006 |
| gi.string-3.emitter.10 | 0.896, 0.635 | 0.0047 | `gi.string-3.emitter.10` 0.0008 |
| gi.string-3.emitter.11 | 0.886, 0.512 | 0.0048 | `gi.string-3.emitter.11` 0.001 |
| gi.string-3.emitter.12 | 0.876, 0.471 | 0.0042 | `gi.string-3.emitter.12` 0.0023 |
| gi.string-1.emitter.17 | 0.139, 0.249 | 0.0029 | `gi.string-1.emitter.17` 0.0006 |
| gi.string-2.emitter.7 | 0.167, 0.352 | 0.0038 | `gi.string-2.emitter.7` 0.001 |
| gi.string-1.emitter.18 | 0.236, 0.360 | 0.0036 | `gi.string-1.emitter.18` 0.0012 |
| gi.string-2.emitter.10 | 0.374, 0.282 | 0.0027 | `gi.string-2.emitter.10` 0.0009 |
| gi.string-3.emitter.9 | 0.452, 0.309 | 0.0031 | `gi.string-3.emitter.9` 0.0015 |
| gi.string-3.emitter.13 | 0.710, 0.409 | 0.0044 | `gi.string-3.emitter.13` 0.0019 |
| gi.string-1.emitter.19 | 0.684, 0.239 | 0.0031 | `gi.string-1.emitter.19` 0.0008 |
| gi.string-3.emitter.14 | 0.864, 0.190 | 0.0027 | `gi.string-3.emitter.14` 0.001 |
| gi.string-3.emitter.15 | 0.906, 0.222 | 0.0033 | `gi.string-3.emitter.15` 0.0006 |
| gi.string-1.emitter.9 | 0.921, 0.061 | 0.0049 | `gi.string-1.emitter.9` 0.001 |
| gi.string-1.emitter.10 | 0.832, 0.125 | 0.0025 | `gi.string-1.emitter.10` 0.0011 |
| gi.string-1.emitter.11 | 0.686, 0.097 | 0.0050 | `gi.string-1.emitter.11` 0.0029 |
| gi.string-1.emitter.12 | 0.576, 0.103 | 0.0046 | `gi.string-1.emitter.12` 0.0022 |
| gi.string-1.emitter.13 | 0.282, 0.102 | 0.0026 | `gi.string-1.emitter.13` 0.0034 |
| gi.string-1.emitter.14 | 0.172, 0.095 | 0.0039 | `gi.string-1.emitter.14` 0.0034 |
| gi.string-1.emitter.15 | 0.173, 0.020 | 0.0035 | `gi.string-1.emitter.15` 0.0003 |
| gi.string-1.emitter.16 | 0.076, 0.051 | 0.0060 | `gi.string-1.emitter.16` 0.0008 |
| gi.string-4.emitter.1 | 0.216, 0.842 | 0.0025 | `gi.string-4.emitter.1` 0.0006 |
| gi.string-4.emitter.2 | 0.214, 0.783 | 0.0018 | `gi.string-4.emitter.2` 0.0001 |
| gi.string-4.emitter.3 | 0.185, 0.741 | 0.0020 | `gi.string-4.emitter.3` 0.0012 |
| gi.string-4.emitter.4 | 0.149, 0.822 | 0.0038 | `gi.string-4.emitter.4` 0.0002 |
| gi.string-4.emitter.5 | 0.689, 0.842 | 0.0046 | `gi.string-4.emitter.5` 0.001 |
| gi.string-4.emitter.6 | 0.756, 0.822 | 0.0035 | `gi.string-4.emitter.6` 0.0005 |
| gi.string-4.emitter.7 | 0.692, 0.783 | 0.0022 | `gi.string-4.emitter.7` 0.0008 |
| gi.string-4.emitter.8 | 0.723, 0.741 | 0.0029 | `gi.string-4.emitter.8` 0.0011 |
| hole.eject | 0.050, 0.450 | 0.0048 | `switch.matrix-25.sensor` 0.0005 |
| target.left | 0.372, 0.424 | 0.0005 | `switch.matrix-41.sensor` 0.0015 |
| target.center | 0.531, 0.423 | 0.0045 | `switch.matrix-42.sensor` 0.0023 |
| hole.in-the-paint-2 | 0.306, 0.241 | 0.0032 | `switch.matrix-67.sensor` 0.0017, `device.pass-left-2.effect` 0.0017, `device.pass-right-2.effect` 0.0017, `device.shoot-2.effect` 0.0017 |
| hole.in-the-paint-3 | 0.553, 0.242 | 0.0047 | `switch.matrix-66.sensor` 0.0011, `device.pass-left-3.effect` 0.0011, `device.pass-right-3.effect` 0.0011, `device.shoot-3.effect` 0.0011 |
| hole.in-the-paint-1 | 0.139, 0.193 | 0.0081 | `switch.matrix-68.sensor` 0.0012, `device.pass-right-1.effect` 0.0012, `device.shoot-1.effect` 0.0012 |
| hole.in-the-paint-4 | 0.724, 0.194 | 0.0063 | `switch.matrix-65.sensor` 0.0003, `device.pass-left-4.effect` 0.0003, `device.shoot-4.effect` 0.0003 |
| shaft.lower-right-flipper | 0.619, 0.863 | 0.0046 | `device.lower-right-flipper-power.effect` 0.0012, `device.lower-right-flipper-hold.effect` 0.0012 |
| shaft.lower-left-flipper | 0.287, 0.863 | 0.0034 | `device.lower-left-flipper-power.effect` 0.0009, `device.lower-left-flipper-hold.effect` 0.0009 |

## General-illumination strings

What the light of the filmed machines and the traced wires say about each socket ([seed](../../../tools/seeds/bally/nba-fastbreak-1997-gi-strings.json), `tools/nba_fastbreak_gi.py`):

| Placement | Light follows | Wire | String |
| --- | --- | --- | --- |
| `gi.string-1.emitter.9` | 1 or 2 | open | 1, not settled |
| `gi.string-1.emitter.10` | open | open | 1, not settled |
| `gi.string-1.emitter.11` | 1 or 2 | 1 | 1 |
| `gi.string-1.emitter.12` | 1 or 2 | open | 1, not settled |
| `gi.string-1.emitter.13` | 1 or 2 | open | 1, not settled |
| `gi.string-1.emitter.14` | 1 or 2 | open | 1, not settled |
| `gi.string-1.emitter.15` | 1 or 2 | 1 | 1 |
| `gi.string-1.emitter.16` | 1 or 2 | 1 | 1 |
| `gi.string-1.emitter.17` | 1 or 2 | 1 | 1 |
| `gi.string-1.emitter.18` | 1 or 2 | 1 | 1 |
| `gi.string-1.emitter.19` | 1 or 2 | 1 | 1 |
| `gi.string-2.emitter.1` | 1 or 2 | 2 | 2 |
| `gi.string-2.emitter.2` | 1 or 2 | 2 | 2 |
| `gi.string-2.emitter.7` | 1 or 2 | open | 2, not settled |
| `gi.string-2.emitter.10` | 1 or 2 | open | 2, not settled |
| `gi.string-3.emitter.9` | 3 | open | 3, not settled |
| `gi.string-3.emitter.10` | 3 | open | 3, not settled |
| `gi.string-3.emitter.11` | 3 | open | 3, not settled |
| `gi.string-3.emitter.12` | 3 | open | 3, not settled |
| `gi.string-3.emitter.13` | 3 | open | 3, not settled |
| `gi.string-3.emitter.14` | 3 | open | 3, not settled |
| `gi.string-3.emitter.15` | 3 | open | 3, not settled |
| `gi.string-4.emitter.1` | 4 or 5 | open | 4, not settled |
| `gi.string-4.emitter.2` | 4 or 5 | open | 4, not settled |
| `gi.string-4.emitter.3` | 4 or 5 | open | 4, not settled |
| `gi.string-4.emitter.4` | 4 or 5 | open | 4, not settled |
| `gi.string-4.emitter.5` | 4 or 5 | open | 4, not settled |
| `gi.string-4.emitter.6` | 4 or 5 | open | 4, not settled |
| `gi.string-4.emitter.7` | 4 or 5 | open | 4, not settled |
| `gi.string-4.emitter.8` | 4 or 5 | open | 4, not settled |

## Blockers

- General illumination string 5 (public GI 4) has no placement: every socket photographed under the playfield belongs elsewhere. Resolution path: follow the violet and white-violet pair from J106, the playfield connector, on a machine; one owner's post suggests the lights behind the crowd backboard.
- Strings 1 and 2 always dim together in play, so only their wires tell them apart. The sockets listed as observed on them have a hidden stretch, a hidden joint or an uncertain colour. Resolution path: photograph the playfield while the ROM's T.6 G.I. test steps the brightness of string 1 alone.
- The seven sockets of string 3 rest on the light of two machines alone; no feed wire is readable there. The same T.6 photograph settles them.
- The slingshot and inlane sockets are always on, which fits strings 4 and 5. A green wire runs to the right inlane on two machines, but one photograph of a third leaves open whether it ends on the lamp socket or on the switch beside it. Following the green and the violet pair from J106 settles them.
- Placements the drawings do not confirm keep their observed status; each such device's note says what the drawing showed.

## Promotion decision

partial: every fitted device has an observed or validated placement or a controlled not-applicable record except GI string 5, and the strings of most general-illumination sockets are not settled by a wire.
