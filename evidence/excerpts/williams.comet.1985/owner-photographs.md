# Comet (Williams, 1985) — owners' photographs of the board, its underside, the ONE MILLION sign and the backbox relay

`reviewed: true`; described by the curator from the retained pictures at full size on 2026-12-24
`source: external:pinmame-manuals/by-machine/williams.comet.1985/photos/, folders pinside-threads and pinside-gallery`

`sources.json` in each folder gives the address, topic, time and digest of every picture. A name `pinside_forum_<post>_...`
carries the number of the post; the topic is `comet-any-fans-out-there` ("Comet Club") unless another is named. The gallery
pictures are named `pinside_archive_106_<id>`; only the id is given below.

## The ONE MILLION sign

| Picture | What it shows |
| --- | --- |
| `pinside_forum_7131830_cd475b6aeb78.jpg` | The back of the sign with its harness unsoldered: two bayonet sockets side by side, two rivets between them, no third socket or hole. The harness has two wires, one yellow and one red with an orange tracer. |
| `pinside_forum_7178499_bebb12e5e416.jpg` | The same picture with an owner's wiring plan drawn in: `YEL-GRY` to one lug of both sockets, `RED-ORG` through one `1N4004 DIODE` to the other lug of both. |
| `pinside_forum_7183125_d20f9a2890de.jpg` | The back of a second sign, wired: two bulbs, one diode, one red wire with an orange tracer, and yellow wires from socket to socket. |
| `pinside_forum_6894086_e73f286b963e.jpg` | The back of a third sign, number `31-540-6`, wired the same way. |
| `pinside_forum_6393000_82048df83798.png` | The back of the sign on an assembled machine: two bulbs, the same two wires. |

The lamp matrix gives YEL-GRY to column 8 and RED-ORG to row 3, where it prints `One Million — 59`. Row 1, where it prints
`One Million — 57`, is RED-BRN. No picture shows a red wire with a brown tracer on the sign. Both sockets hang on one diode,
so they are one lamp of the matrix.

## The relay in the backbox (solenoid 13)

| Picture | What it shows |
| --- | --- |
| `pinside_forum_4715879_b962323f1400.jpg` (topic comet-pinball-jet-bumper-lights) | A cube relay with a clear cover, held in front of the edge of the insert board, its wires still on it. |
| `65bc49539f4a` | The same kind of relay in its place on the edge of the insert board, beside a black strip with two power resistors. Wires from the strip go to its coil lugs; a pair of brown and a pair of green wires go to its contact lugs. |
| `pinside_forum_4205594_44dcc1fca655.jpg` | The same place on a third machine without the relay: the strip is there and the push-on connectors hang loose. The owner has written "What was here?" on it. |
| `pinside_forum_4205594_fb118da3ca2b.jpg` | The whole insert board of that machine from behind, with its bulbs on bare wires. |

An owner calls the green and brown wires "for the back box lighting" (owner-reports.md), and the power wiring sheet takes the
insert board's branch from relay K1 on the power supply (backbox-wiring.md).

## Lamp sockets of the general illumination

Each of these holes holds a lamp socket on two bare wires, without a diode. The number is that of the placement
`gi.general-illumination.emitter.<n>`.

| Placements | Seen from below | Seen from above |
| --- | --- | --- |
| 1, 2, 3 (jet bumpers) | | `4a486eff3349`, `49043c7e296a`: a bulb stands in the middle of the bumper bodies |
| 11, 12 | `2daa75759dba` | |
| 13, 14, 15 | `274ee76ea503`, between the four top-lane switches | |
| 16, 17, 18 | `04296d3c984d`, `f54e9d54cedb` | `a7067a9169f7`, `0098989d8f9e` |
| 19 | `f54e9d54cedb` | `a7067a9169f7` |
| 20 | `52f961adb161` | `0098989d8f9e` |
| 22, 23 | | `4a486eff3349`: two bare bulbs in the wooden island beside the drop target |
| 21, 24, 26, 28 | `769d98e34577`, `dbe14a696adf`, along the left edge beside the duck targets | `01e14a703444` |
| 25, 27, 29 | `3da05d298628` | `82a7555f6e43`, `f9c07dc69721`: three bulbs behind the four rabbit targets |
| 4, 5, 6 | `413828bb4eb9` | `0bd863132f31` |
| 7, 8 | `4b7a2673cf7e`, `e001995bf287` | `ae67742eddcc` |
| 9, 10 | `fcd3b0322e36` | `0bd863132f31` (10) |

## Flash lamps

`0659bf81de19` shows the socket in the middle of the Corkscrew (4) beside a strip marked `5Ω 5% 10W` and `330Ω 10% 7W`, and
`2daa75759dba` the one in the rear left corner. `f54e9d54cedb` shows the two of the Cycle Jump (5), large bayonet sockets on
brackets, beside a second such strip. The values are those of the playfield wiring sheet.

## The two switches below the board

- Lane change (30): `8197d12d0bb3` shows a stack of switch blades clamped beside the coil of the right flipper, with white and
  yellow wires. The whole undersides `pinside_forum_5162793_caeb236a3353.jpg` and `pinside_forum_4118538_1077f9a3ef39.jpg`,
  two different machines, show it in the same place. The switch-location drawing puts its dashed circle 0.12 further right;
  no switch is there on any of the three pictures.
- Playfield tilt (49): `3e60f64ecd33` shows a leaf switch with a long blade that carries a weight at its end, screwed to the
  board beside the left flipper, next to a label printed `TILT SWITCH`. Both whole undersides show it.

Uncertainty: the pictures show no wire colours at the sockets of the general illumination that the manual could be compared
with, and nobody counts the bulbs in writing. The count is that of the holes: every hole of the bare board has a part assigned
to it in the photo register's seed.
