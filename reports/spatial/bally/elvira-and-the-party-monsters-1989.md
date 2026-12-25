# Elvira and the Party Monsters (Bally, 1989) spatial review

Status: observed. The machine record stays `partial` at `machines/partial/bally/elvira-and-the-party-monsters-1989.json`; see the promotion decision.

The geometry source is the retained `Elvira and the Party Monsters (Bally 1989) nude.vpx` at SHA-256 `b9f54017274ccb4f3bddb08f6a999723502745527cdd8e237d639c1222552330`, an artwork variant of the 32assassin table. Its embedded script, SHA-256 `aaa5bc0f1893d27dc4e49c2d3829a03ad79769f6328e6e4a8138fc4308d0bc4b`, is the runtime binding authority. Playfield bounds are `left=0 top=0 right=952 bottom=1974`; every coordinate is x/952 and y/1974 rounded to six places.

## Evidence decisions

- Table positions come only from objects the retained script binds to an address. Each was compared with the manual's switch, lamp and solenoid location drawings (printed 2-37, 2-39, 2-15). Where the table has no object at the part, the place is measured on boards and machines instead, as described below.
- The manual owns physical construction and location; the known-working script owns runtime binding; pinned PinMAME owns the System 11B address space. The table's objects agree with the manual's drawings on every bumper, slingshot, lane, target, saucer and lock callout checked.
- Trough, lock, slingshot, drop-bank, popper, eject and flip-up addresses without an object of their own are documented projections onto the object of their own mechanism.
- Cabinet and backbox devices get controlled `not_applicable` records: the cabinet switches, the two flipper-button optos, the diagnostic inputs, the Country jumper, the knocker, the ELVIRA insert flashers, the insert GI relay, the A/C relay, the backglass Barbeque lamps 60-64 and both displays.

## Boards

`tools/seeds/bally/elvira-and-the-party-monsters-1989-photo-register.json` holds pixel readings by independent readers from crops that name no part. The frame is the flat scan of a stripped factory board that the retained table uses as its playfield picture, so its holes stand on the table's coordinates. The other pictures are fitted to holes, inserts and fasteners read on the scan: lock-lane (14 controls, leave-one-out error at most 0.0055), switch-drawing (34 controls, leave-one-out error at most 0.0066), underside-bare (106 controls, leave-one-out error at most 0.0185), underside-js (41 controls, leave-one-out error at most 0.0147), underside-rw (37 controls, leave-one-out error at most 0.0119). `tools/elvira_register.py` checks every position on a second board with a limit of 0.02; no two boards differ by more than 0.0077. 46 positions are measured this way.

The manual's location drawings, the wired undersides and the script say which device a hole belongs to.

## Lock switches on the drawing

The switch location drawing (manual PDF page 89) is fitted by 34 holes and parts, the largest residual 0.0053. It draws the bent wires of the two switches on the lock guide inside its controls, and their places are read there. One photograph of a machine shows both wires above the board; its camera puts them, at the height of the ball's centre, as far away as stated here. The drawing's leaders of the two lock switches that a photograph does measure, 50 and 51, end within 0.007 of them.

- `switch.matrix-49.sensor`: (0.191, 0.222), photograph 0.0059 away.
- `switch.matrix-52.sensor`: (0.259, 0.216), photograph 0.0115 away.

## Raised parts

Cameras fitted to the photographs of two machines locate the parts above the board: rd-1 (20 controls, rms 3.0 px, largest 6.8 px), rd-2 (52 controls, rms 4.3 px, largest 9.4 px), rd-3 (54 controls, rms 4.0 px, largest 7.4 px), rw-1 (21 controls, rms 4.2 px, largest 10.5 px), rw-2 (13 controls, rms 6.9 px, largest 10.9 px). The rd pictures show one machine and the rw pictures another. Single photographs of two more machines have cameras of their own: sk (44 controls, rms 5.6 px, largest 11.9 px), mo (66 controls, rms 6.4 px, largest 13.0 px), sk-lock (29 controls, rms 6.4 px, largest 11.7 px); a single one checks a part at a given height. `sk-lock` shows the same machine as `sk`.

| Placement | x | y | Height | Largest offset in the pictures | Other machine apart |
| --- | ---: | ---: | ---: | ---: | ---: |
| `device.skull-house-flashers.emitter` | 0.077 | 0.365 | 94 | 4.4 px | 0.0062 |
| `lamp.matrix-17.emitter` | 0.075 | 0.403 | 118 | 4.5 px | 0.0082 |
| `lamp.matrix-18.emitter` | 0.133 | 0.392 | 117 | 4.5 px | 0.005 |
| `switch.matrix-31.sensor` | 0.572 | 0.154 | 153 | 16.8 px | - |
| `switch.matrix-55.sensor` | 0.311 | 0.252 | 100 | 2.6 px | - |
| `switch.matrix-56.sensor` | 0.362 | 0.249 | 99 | 3.6 px | - |

With other reads and every lens that the controls allow the raised parts move by at most 0.011 and the panel's bulb by 0.006 along the panel (`python tools/elvira_register.py --stability`).

## Back panel

y is the rear edge of the board, 0.04, measured on the scan.

| Placement | x | Other machine x | Apart | Status |
| --- | ---: | ---: | ---: | --- |
| `device.playfield-gi-relay.emitter.29` | 0.321 | 0.317 | 0.004 | validated |
| `lamp.matrix-57.emitter` | 0.744 | 0.742 | 0.0026 | observed |
| `lamp.matrix-58.emitter` | 0.825 | 0.827 | 0.0013 | observed |
| `lamp.matrix-59.emitter` | 0.906 | 0.916 | 0.0093 | observed |

The general-illumination bulb is on two photographs of one machine and one of a second. The three lamps are on one photograph of one machine, and the other figure is that of a loose panel, fitted by 10 of the panel's points that the cameras located (largest residual 0.0058). All pictures in the galleries of the topics were looked through for a second view without the plate; its windows are mirror film, so no picture with the plate shows the bulbs.

## Explicit projections

- Switch 9: Projected onto the Drain kicker (Kicker.Drain, object centre): the retained script manages the outhole inside its bsTrough cvpmBallStack and has no object of the switch's own. The manual draws callout 9 at the outhole end of the trough.
- Switch 11: Projected onto the BallRelease kicker (Kicker.BallRelease, object centre): the three trough positions have no individual objects, bsTrough.InitSw 9, 11, 12, 13 managing them against the single exit kicker. The manual draws 11 nearest the shooter lane, then 12, then 13.
- Switch 12: Projected onto the BallRelease kicker; see switch 11.
- Switch 13: Projected onto the BallRelease kicker; see switch 11.
- Switch 33: Projected onto the drag-point centroid of Wall.LeftSlingShot, whose _Slingshot event the script uses to pulse this address; the switch is part of the slingshot assembly (manual note ***, paired kicker actuating switch B-12459/B-12715).
- Switch 34: Projected onto the drag-point centroid of Wall.RightSlingShot; see switch 33.
- Switch 55: Placed at the middle of the first coffin's raised top target, whose open position the switch reports. Its body sits below, on the bracket.
- Switch 56: Placed at the middle of the second coffin's raised top target, whose open position the switch reports. Its body sits below, on the bracket.
- Solenoid 1: Projected onto the Drain kicker (Kicker.Drain), the object bsTrough.SolIn kicks from; the manual draws 01A at the outhole.
- Solenoid 2: Projected onto the BallRelease kicker (Kicker.BallRelease), the object bsTrough.SolOut ejects from; the manual draws 02A at the shooter-lane feed.
- Solenoid 3: Projected onto the centre target of the bank (HitTarget.sw42): one reset coil lifts all three targets, and the manual draws 03A at the bank.
- Solenoid 5: Projected onto the eject-hole saucer (Kicker.sw48) that bsTP.SolOut ejects; the manual draws 05A there.
- Solenoid 6: Projected onto the popper's saucer (Kicker.sw32). SolPopper lifts the ball from sw32 to the raised kicker sw32a before bsBP ejects it; the manual draws 06A at the popper.
- Solenoid 8: Projected onto the lock kicker (Kicker.BallLock) that bsLock.SolOut ejects; the manual draws 08A at the lock release.
- Solenoid 14: Two effect placements at the holes of the shafts that carry the two rubber boogie men. The Boogie Monsters Assembly C-12920 has one coil driving a rocker link between two shafts, so the placements mark where the one coil's effect is seen, not two coils.
- Solenoid 17: Projected onto the upper-left bumper (Bumper.Bumper1) whose hit pulses switch 35; the manual draws 17 inside the upper-left bumper.
- Solenoid 18: Projected onto the drag-point centroid of Wall.LeftSlingShot; the manual draws 18 inside the left slingshot.
- Solenoid 19: Projected onto the upper-right bumper (Bumper.Bumper2) whose hit pulses switch 36; the manual draws 19 inside the upper-right bumper.
- Solenoid 20: Projected onto the drag-point centroid of Wall.RightSlingShot; the manual draws 20 inside the right slingshot.
- Solenoid 21: Projected onto the lower bumper (Bumper.Bumper3) whose hit pulses switch 37; the manual draws 21 at the lower bumper.
- Solenoid 22: Two effect placements at the two flip-up targets (HitTarget.sw53 and sw54) that SolFlipReset resets. One reset coil (B-12916) serves the Flip Up Targets Assembly; the manual draws 22 at the flip-up targets.

## Counts

- Placements: 160 (4 observed, 156 validated)
- Located input addresses: 42
- Located output bindings: 84
- Observed (not validated) bindings: 4
- Outputs with an intentionally omitted spatial key: 0
- Inputs with a controlled `cabinet_or_service` record: 15
- Inputs with a controlled `dip_switch` record: 1
- Inputs with a controlled `internal_nonvisual` record: 1
- Inputs with a controlled `unused` record: 18
- Outputs with a controlled `cabinet_or_service` record: 8
- Outputs with a controlled `internal_nonvisual` record: 1
- Outputs with a controlled `unused` record: 1
- Outputs with a controlled `virtual` record: 20

## Blockers

- Lamps 57-59 (Dead Head 1-3): the three bulbs stand behind the plate "The Deadheads" on the back panel. One photograph of one machine without its plate, with a camera of its own, and the loose panel of another machine put each at the same place, but a back-panel part needs photographs from two directions of one machine, and no source names the lamp behind each window. A second photograph, from another direction, of one machine with the plate off, or a photograph through the lit windows, settles the places; a Single Lamps test filmed on a machine settles the order.
- Solenoid 29 (Moon / Wolfman), the right one of its two bulbs: the sockets hang on bent brackets and the undersides of two machines show this bulb 0.0179 apart, too far for one to confirm the other. An underside picture of a third machine settles its usual place.

## Promotion decision

Every controller address is enumerated with a semantic disposition and its printed wiring, and polarity is settled: `eatpmGameData` leaves `wpc.invSw` all zero, the drop-target optos reach the matrix through the C-12559 comparator board as ordinary closures, and the flipper-button optos carry button state. Every used device has a placement or a controlled `not_applicable` record. Promotion is refused because of the placements that are `observed`: `device.moon-wolfman-flashers.emitter.2`, `lamp.matrix-57.emitter`, `lamp.matrix-58.emitter`, `lamp.matrix-59.emitter`. Every other dimension is complete, so `coverage.missing` is `["spatial_placement"]`.

## Retained evidence

- Retained vpxtool extraction, 1263 files, 58249735 bytes, manifest SHA-256 `fa3ddac51285909c3763a87c017e2bfddac9ec422082bfae1fcedce4b3623fa5`.
- Object-by-object geometry dump `external:pinmame-review-artifacts/elvira-and-the-party-monsters/vpx-geometry-raw.tsv`.
- Eleven transcribed manual excerpts and one of the photographs with rendered crops under `evidence/excerpts/bally.elvira-and-the-party-monsters.1989/`.
- Photographs `external:pinmame-review-artifacts/elvira-and-the-party-monsters-1989/playfield-photographs-2026-12-25`, manifest SHA-256 `6f041f484e44b7962e494c4b7aaf6e269e5ad51dadd48bae03382e13329fa60e`.
