# Stargate (Gottlieb, 1995) spatial review

Status: validated. The machine record is `author_ready` at `machines/author-ready/gottlieb/stargate-1995.json`.

The coordinates start from the retained known-working `Stargate (Gottlieb 1995) v2.0.vpx` by VPin Workshop, SHA-256 `581ffc6fc4f5f1cb2b835d8e341272215ce41f4c5e25064cdfc30fe61848904b`, whose embedded script (SHA-256 `eda1f035a56672f83411efe228ff98291a2bdaf9b85114d1da7dc4ab337974a1`) binds the objects to addresses. Bounds are `left=0 top=0 right=952.941 bottom=2164.706`; a table coordinate is x/952.941 and y/2164.706, rounded to at most six places. Every placement is then checked against the machine: a scan of a bare playfield, photographs, and the manual's two location drawings.

## Evidence decisions

- A table coordinate stays when a hole, a slot or a drawn part of the machine confirms it; otherwise the measured position is recorded.
- 39 positions are measured on the scan and seen again on the populated board. 103 callouts of the drawings agree with their placement.
- Changed against the table: G.I. lamp 2, both Stargate flashers (122, 123), both glider motors (23, 24) with their switches (30, 21), and the ball release coil (28).
- The glider's forward drive swings with the glider, so its motor (24) and stop switch (21) are recorded where the drawings show them, at the centre of the swing.
- Baked-mesh primitives (the drop targets, the guardians, the pyramid top and the auto-plunger arm) are placed at the centre of their world-space mesh from `vpxtool export obj --units vpu`.
- Switch 20 has no placement: the manual shows that no switch is fitted.
- Backbox and cabinet devices take controlled `not_applicable` records: the nine lightbox lamps and the two lightbox flashers (126, 127), the credit-button lamp, the rope lights, the lightbox and game-over relays, the knocker, the coin meter, the cabinet and flipper-button switches, the test inputs and the DMD.

## Photo register

| Page | Picture | Controls | Largest residual | Largest leave-one-out error |
| --- | --- | --- | --- | --- |
| scan | flat scan of a bare production playfield in the contributor's resource collection | 0 | frame | frame |
| populated board | Pinside post 5491211, picture 1: a populated playfield without ramps and plastics, from above | 52 | 0.0109 | 0.0116 |

Two pictures must agree within 0.035. Not enclosed by controls on both pictures, and therefore settled by the drawing as well: switch.matrix-31.sensor.

## Location drawings

| Drawing | Controls | Largest leave-one-out control error | Callouts that agree |
| --- | --- | --- | --- |
| Operation manual PDF page 59 (printed 66): Lamp Assignments and Solenoid / Driver Assignments | 6 | 0.0044 | 74 |
| Operation manual PDF page 58 (printed 65): Switch Assignments | 6 | 0.0063 | 29 |

Measured on a drawing:

- switch.matrix-21.sensor: centre of the rear-centre box, the glider drive assembly.
- device.glider-motor-forward.effect: centre of the rear-centre box, the glider drive assembly.
- lamp.aux-122.emitter: the round bulb at callout DRV2.
- lamp.aux-123.emitter: the round bulb at callout DRV3.
- part.glider-cover-screw: right screw of the rear-centre box.

Callouts that confirm nothing:

- SW21: the switch is measured on this drawing.
- SW30: the number stands in open space beside the right flasher bulb and points to no part.
- SW14: the number stands on the edge of a plastic, away from the kicking target.
- SOL22: the number names the motor under the board but stands in the box of the assembly above it.
- SOL23: the motor is measured on this drawing.
- SOL4: the number stands on the edge of a plastic, away from the kicking target.
- L67: a bare number beside the right guardian, with no insert drawn.
- DRV2: the bulb is measured on this drawing.
- DRV3: the bulb is measured on this drawing.
- SOL27: the number stands inside the apron outline, where no coil is drawn.

## Photographs taken at an angle

| View | Picture | Controls | RMS error in pixels |
| --- | --- | --- | --- |
| view-a | Pinside machine gallery, 9470821c1f63: the top centre with the ramps on, seen from the right | 24 | 0.6 |
| view-b | Pinside machine gallery, a1a1dc97e52d: the top centre, seen from the front left | 24 | 0.7 |
| lower-a | Pinside machine gallery, 1b16c4059457: the front of the board without its apron | 24 | 0.8 |
| lower-b | Pinside machine gallery, d0e9c141e43c: the front of the board without its apron, nearer | 24 | 0.9 |
| front-c | Pinside machine gallery, 897e445c59e7: the front of the machine without its apron | 24 | 0.5 |
| front-d | Pinside machine gallery, c91ca7654635: the front of another machine without its apron | 24 | 0.6 |

The cover screw of the glider's forward drive lies 121 table units from the swing axis on the photographs and 112 on the drawing; the photographed drive is turned by 14 degrees.

## Explicit projections

- Switch 21: The switch 27667-A sits on the plate of the glider's forward drive, where the stud of the drive's lever reaches it (printed page 77). The VPW script writes it from its GliderTimer when the glider is retracted (lines 1406-1410) and has no object for it.
- Switch 30: The switch 27667-A is screwed to the support of the swing motor under the board (printed page 76). The VPW script writes it from its GliderTimer at the right end of the swing (lines 1412-1416) and has no object for it. It is recorded at the axis of the swing drive, whose turn it senses.
- Switch 101: The leaf switch sits on the gate's coil assembly under the board (printed page 79). It is recorded at the gate's post (the VPW table's Flipper1), whose state the script reports here from SolDiv (lines 782-792).
- Switch 102: The leaf switch sits on the coil assembly under the board, to the right of the pyramid (printed page 76); the drawing prints its number on the pyramid. It is recorded at the pyramid top (Primitive BM_Pyramid1, world mesh centre), whose open state the VPW script reports here from SolPyramid (line 1339).
- Solenoid 5: Recorded at the kicking target; the coil sits behind it.
- Solenoid 6: Recorded at the kicking target; the coil sits behind it.
- Solenoid 7: Recorded at the kicking target; the coil sits behind it.
- Solenoid 8: Recorded at the kicker's hole, where its arm meets the ball.
- Solenoid 10: Recorded at the upkicker's hole.
- Solenoid 11: Recorded at the upkicker's hole.
- Solenoid 12: Recorded at the upkicker's hole.
- Solenoid 13: Recorded at the ball gate's post, which the coil below it turns.
- Solenoid 14: Recorded at the left guardian; the coil sits under the board below it.
- Solenoid 15: Recorded at the right guardian; the coil sits under the board below it.
- Solenoid 16: Recorded at the pyramid top it opens; the coil sits under the board to the right of the pyramid, and its link comes up through the slot at about (0.622, 0.120).
- Solenoid 17: Recorded at the bank's middle drop target; the reset coil sits below the bank.
- Solenoid 18: Recorded at the bank's first drop target; the reset coil sits below the bank.
- Solenoid 19: Recorded at the single drop target it raises.
- Solenoid 20: Recorded at the single drop target it knocks down.
- Solenoid 23: Recorded at the axis of the swing drive; the motor hangs under the board beside it.
- Solenoid 29: Recorded at the outhole switch, where the coil meets the ball.

## Counts

- Placements: 134 (validated 134)
- Located input addresses: 37
- Located output bindings: 82
- Outputs with an omitted spatial key: 0
- Inputs with a controlled `cabinet_or_service` record: 14
- Inputs with a controlled `unused` record: 56
- Inputs with a controlled `virtual` record: 1
- Outputs with a controlled `cabinet_or_service` record: 17
- Outputs with a controlled `unused` record: 37
- Outputs with a controlled `virtual` record: 4

## Retained evidence

- Table extraction: 2354 files, manifest SHA-256 `887813c8c8879ef20647843062dea57884fd17263ac802e66be9998c018a6c73`.
- Manual SHA-256 `8b0d2bdc2bef2bc67c684288cada0b2f846e36d0e8b197df73dd307a8989c9fd`; committed excerpts under `evidence/excerpts/gottlieb.stargate.1995/`.
- `external:pinmame-review-artifacts/gottlieb.stargate.1995/photos/`, manifest SHA-256 `c9cc76d577b9898f81a2a158c52cd7d56a1df2c6a0c5171b835c61d07827f26b`.
- `external:pinmame-review-artifacts/gottlieb.stargate.1995/scan/`, manifest SHA-256 `36f391414730589cb8cca4cee318ba498654c3d6996d073679b52801e7dbc245`.
- `external:pinmame-review-artifacts/gottlieb.stargate.1995/placement-reads/`, manifest SHA-256 `0fdaea0e53e7ca4e1bb38224fb970cd436ff39815fd7a1c6a115d0d780c8f70c`.
