# Harley-Davidson (Sega, 1999) spatial review

Sega's model 67 is the production run Stern continued as its 1st edition (IPDB 4453 and 4455), one playfield and one wiring, so every placement and every check comes over unchanged from the Stern record. The retained table's title calls it the Sega 1999 machine, and board 1 of the photographs is a 1st-edition playfield. tools/curate_harley_davidson_sega.py derives this record from tools/curate_harley_davidson.py.

Status: validated. The machine record is `author_ready` at `machines/author-ready/sega/harley-davidson-1999.json`.

The coordinates start from the retained table, SHA-256 `349bc4e4d68173138928baed0a0fbfdb0d04ef78ca07dfbcfdf8d2583255cf37`, whose embedded script (SHA-256 `eb0960bc9670cd367f7f2ce838e2969d4546b98abe5c8fc4d4df3fd53d32bc50`) binds its objects to addresses. Bounds are `left=0 top=0 right=1000 bottom=2000`; a table coordinate is x/1000 and y/2000, rounded to at most six places. Every placement is then checked against the machine.

## Evidence decisions

- A table coordinate stays when a measurement lies within 0.02 of it or its printed number confirms it; otherwise the measured position is recorded.
- A measured position holds when pictures of two playfields, with controls around the part on both, agree on it, or when the part's printed number on a location drawing confirms it.
- All drawings come from one manual and count as one source. Two of them never confirm each other.
- The four switches 41 to 44 inside the motorcycle trough rest on that one source alone; see below.
- Photographs taken at an angle count for a part above the playfield only if its place holds when their lenses and reads change; see below.
- The table's objects for 26 placements stand more than the limit away, and the measurement replaces them: `device.q26-ramp-left-flashers-x2.emitter.2` (0.033), `device.q28-ramp-top-flashers-x2.emitter.2` (0.0226), `device.q3-super-vuk.effect` (0.0272), `device.q5-motorcycle-ball-launch.effect` (0.1828), `gi.relay.emitter.1` (0.0305), `gi.relay.emitter.10` (0.0489), `gi.relay.emitter.11` (0.0383), `gi.relay.emitter.12` (0.0239), `gi.relay.emitter.14` (0.024), `gi.relay.emitter.15` (0.0235), `gi.relay.emitter.16` (0.0265), `gi.relay.emitter.17` (0.036), `gi.relay.emitter.19` (0.0237), `gi.relay.emitter.3` (0.0496), `gi.relay.emitter.4` (0.0263), `gi.relay.emitter.5` (0.0203), `gi.relay.emitter.6` (0.0422), `gi.relay.emitter.7` (0.0573), `gi.relay.emitter.8` (0.0383), `gi.relay.emitter.9` (0.0251), `lamp.32-speedometer-x2.emitter` (0.0282), `switch.16-shooter-lane.sensor` (0.068), `switch.26-right-ramp-exit.sensor` (0.0488), `switch.27-right-ramp-mid.sensor` (0.0377), `switch.37-motorcycle-enter-opto.sensor` (0.0212), `switch.46-ball-eject-scoop.sensor` (0.0542).
- The table has no object of its own for 18 placements, which the earlier record put on a neighbouring object: `device.q19-motor-relay.effect`, `device.q21-left-outlane-ball-deflector-uk-only.effect`, `device.q22-right-outlane-ball-deflector-uk-only.effect`, `device.q6-left-4-bank-drop-target-reset.effect`, `device.q7-right-4-bank-drop-target-reset.effect`, `switch.11-4-ball-trough-1-left.sensor`, `switch.12-4-ball-trough-2.sensor`, `switch.13-4-ball-trough-3.sensor`, `switch.14-4-ball-trough-vuk-opto.sensor`, `switch.15-4-ball-stacking-opto.sensor`, `switch.35-motor-up.sensor`, `switch.36-motor-down.sensor`, `switch.41-motorcycle-trough-4-top.sensor`, `switch.42-motorcycle-trough-3.sensor`, `switch.43-motorcycle-trough-2.sensor`, `switch.44-motorcycle-trough-1-bottom.sensor`, `switch.81-right-flipper-end-of-stroke.sensor`, `switch.83-left-flipper-end-of-stroke.sensor`.
- The table models 20 of the 38 G.I. sockets of the playfield. The other 18, the flashers Q20, Q25, Q27 and Q29 to Q32, the stop light 57 to 59, the Next City lamp 72 and the second socket of lamp 32 are measured.

## Photo register

| Page | Picture | Controls | Largest residual | Largest leave-one-out error |
| --- | --- | --- | --- | --- |
| board | the retained table's playfield picture: the artwork and holes of a bare board, seen square on | 0 | frame | frame |
| under-a | the underside of the playfield of a 1st-edition Sega/Stern machine (board 1) | 63 | 0.0221 | 0.0247 |
| under-a-2 | the front of the same underside, another photograph (board 1) | 30 | 0.0126 | 0.0159 |
| under-b | the underside of another machine's playfield (board 2) | 56 | 0.0121 | 0.0157 |
| under-c-rear | the rear of the underside of a 3rd-edition machine's playfield (board 3) | 41 | 0.0122 | 0.0132 |
| under-c-front | the front of the same underside (board 3) | 24 | 0.0136 | 0.0198 |
| under-d | the underside of a fourth machine's playfield (board 4) | 47 | 0.0127 | 0.0132 |
| under-e | the underside of a 3rd-edition machine's playfield (board 5) | 15 | 0.02 | 0.0257 |
| top-f | the rear of the fourth machine's playfield from above, with the ramps and plastics off (board 4) | 28 | 0.0071 | 0.0079 |
| top-f-2 | the rear right of the same playfield from above (board 4) | 11 | 0.0021 | 0.0059 |
| top-g | the front of a 2nd-edition machine's playfield from above, lit (board 6) | 21 | 0.0114 | 0.0149 |
| top-h | the front of the same playfield from above (board 4) | 24 | 0.0201 | 0.026 |
| gi-drawing | manual PDF page 101: the bottom of the playfield on the General Illumination Circuit page | 57 | 0.0282 | 0.0299 |
| mech-drawing | manual PDF page 103: the bottom of the playfield on the Playfield Terminal Strips, Diodes, Fuses page | 21 | 0.0114 | 0.016 |

Two pictures must agree within 0.035.

## Location drawings

| Drawing | Controls | Largest leave-one-out control error | Marks that agree |
| --- | --- | --- | --- |
| manual PDF page 7: the lamp location drawing (DR. 5, right half) | 10 | 0.0129 | 63 |
| manual PDF page 7: the switch location drawing (DR. 5, left half) | 10 | 0.0144 | 33 |
| manual PDF page 9: the coil location drawing (DR. 7, left half) | 8 | 0.0137 | 13 |
| manual PDF page 9: the flash lamp location drawing (DR. 7, right half) | 11 | 0.0146 | 15 |
| manual PDF page 101: the bottom of the playfield on the General Illumination Circuit page | 47 | 0.0317 | 38 |

A number or letter must stand within 0.07 of its placement. Placements that no mark checks:

- `switch.81-right-flipper-end-of-stroke.sensor`, `switch.83-left-flipper-end-of-stroke.sensor`: DR. 5 draws no number for the end-of-stroke switches; the flipper's pivot is measured instead.
- `device.q15-left-flipper.effect`, `device.q16-right-flipper.effect`: The printed number stands on the coil, away from the pivot at which a flipper is recorded; the pivot is measured instead.
- `device.q4-power-scoop-kick-big.effect`: The printed number stands on the coil's body, 0.10 from the opening through which the scoop kicks; the opening is measured instead.
- `device.q6-left-4-bank-drop-target-reset.effect`: The printed number stands on the reset coil below the bank, 0.07 from the bank's middle; the bank is measured instead.
- `device.q7-right-4-bank-drop-target-reset.effect`: The printed number stands on the reset coil below the bank, 0.10 from the bank's middle; the bank is measured instead.
- `switch.49-left-turbo-bumper.sensor`, `switch.50-right-turbo-bumper.sensor`, `switch.51-bottom-turbo-bumper.sensor`, `switch.52-top-turbo-bumper.sensor`: The printed number stands on the switch's body beside the bumper, 0.05 to 0.08 away; the bumper itself is measured instead.
- `switch.35-motor-up.sensor`, `switch.36-motor-down.sensor`: 35 and 36 stand on one drawn assembly, on which the number of 36 lies 0.08 from its switch; the wire colours on the underside photograph tell the two switches apart, and the photographs measure them.
- `device.q25-left-drop-target-flashers-x2.emitter.1`, `device.q25-left-drop-target-flashers-x2.emitter.2`: The first printed number stands 0.10 from the flasher holes at the bank; the holes are measured instead.
- `device.q27-turbo-bumper-flashers-x4.emitter.2`, `device.q27-turbo-bumper-flashers-x4.emitter.3`, `device.q27-turbo-bumper-flashers-x4.emitter.4`: The place was read on a drawing of the same manual, so another drawing of it cannot confirm it; the photographs do.
- `device.q29-motorcycle-flashers-x4.emitter.4`: The place was read on a drawing of the same manual, so another drawing of it cannot confirm it; the playfield picture does.
- `switch.41-motorcycle-trough-4-top.sensor`, `switch.42-motorcycle-trough-3.sensor`, `switch.43-motorcycle-trough-2.sensor`, `switch.44-motorcycle-trough-1-bottom.sensor`: The place was read on the plan of the trough and the drawing of the wired playfield, pages of the same manual, so DR. 5 cannot confirm it.
- `switch.27-right-ramp-mid.sensor`: It is measured on the drawn gate itself; the table's object checks it.
- `device.q21-left-outlane-ball-deflector-uk-only.effect`, `device.q22-right-outlane-ball-deflector-uk-only.effect`: DR. 7 draws the deflector's hole as a dashed circle without a number; the circle checks the holes of the bracket instead.

## Parts above the playfield

The stop light, the Next City lamp, the red domes and the ramp gates stand above the playfield, so a flat fit would misplace them. They are located on photographs of two machines taken at an angle, whose cameras are solved from lamp inserts. The playfield picture is 2.285 times as long as wide, and the manual's drawings of the playfield, fitted to it, 2.21 to 2.30 times. A part must lie within 0.055 of its placement and within 25 pixels of its image on every photograph.

| Photograph | Machine | Controls | RMS error (pixels) | Largest error (pixels) |
| --- | --- | --- | --- | --- |
| the whole playfield of a seventh machine from the front, ramps and plastics on (board 7) | board 7 | 36 | 4.7 | 11.8 |
| the rear of the playfield of the machine of board 4 from the front, ramps and plastics on (same topic as its other pictures) | board 4 | 15 | 3.1 | 5.5 |
| the whole playfield of the machine of board 4 from the front, lit | board 4 | 39 | 3.3 | 9.9 |

Two readers read every part without seeing each other's reads or any position. A read that the second reader found hidden is not used.

| Part | x | y | Height (units) | Photographs | Largest error (pixels) | Table object |
| --- | --- | --- | --- | --- | --- | --- |
| stop-light-red | 0.602 | 0.254 | 243 | 3 | 6.3 | none |
| stop-light-yellow | 0.602 | 0.258 | 175 | 3 | 4.5 | none |
| stop-light-green | 0.602 | 0.261 | 110 | 3 | 2.8 | none |
| next-city-bulb | 0.33 | 0.458 | 97 | 2 | 6.9 | none |
| dome-lower-left | 0.034 | 0.548 | 161 | 2 | 7.5 | L102, 0.017 away |
| dome-upper-left | 0.166 | 0.089 | 222 | 3 | 8.3 | L102a, 0.033 away |
| dome-rear-right | 0.843 | 0.031 | 254 | 2 | 2.1 | L104, 0.013 away |
| dome-rear-left | 0.384 | 0.028 | 242 | 2 | 5.8 | L104a, 0.022 away |
| gate-ramp-enter | 0.809 | 0.2 | 242 | 2 | 5.5 | sw25, 0.034 away |
| gate-ramp-exit | 0.052 | 0.131 | 251 | 3 | 16.7 | Trigger26, 0.049 away |
| gate-ramp-mid | 0.507 | 0.071 | 312 | 2 | 4.8 | Trigger27q, 0.047 away |

Every part was located again with its lenses and its reads changed together. The lenses are the fitted focal length and 3 and 5 percent more or less, each with and without distortion, the same change for all photographs; then every combination of the fitted lens, the fitted focal length without distortion, and 5 percent more or less with it, photograph by photograph. Every read moves by the read error, the largest distance between the two readers on one photograph and at least 1 pixel, all at once and in the worst directions. The photographs count as evidence for a part only if it stays, in all of these trials, within 0.055 of the same part on the manual's location drawing.

| Part | Read error (pixels) | Largest move, one change for all | Largest move, own changes | From the drawn part | Farthest from the drawn part | Heights | Holds |
| --- | --- | --- | --- | --- | --- | --- | --- |
| stop-light-red | 3.0 | 0.006 | 0.007 | 0.017 | 0.021 | 231 to 257 | yes |
| stop-light-yellow | 3.6 | 0.006 | 0.006 | 0.018 | 0.022 | 168 to 187 | yes |
| stop-light-green | 5.8 | 0.006 | 0.007 | 0.019 | 0.024 | 106 to 120 | yes |
| next-city-bulb | 1.4 | 0.002 | 0.002 | 0.03 | 0.031 | 94 to 99 | yes |
| dome-lower-left | 5.4 | 0.005 | 0.005 | 0.007 | 0.011 | 153 to 170 | yes |
| dome-upper-left | 9.1 | 0.028 | 0.028 | 0.01 | 0.037 | 201 to 260 | yes |
| dome-rear-right | 7.2 | 0.047 | 0.063 | 0.011 | 0.066 | 205 to 302 | no |
| dome-rear-left | 4.1 | 0.032 | 0.042 | 0.008 | 0.041 | 188 to 298 | yes |
| gate-ramp-enter | 10.0 | 0.026 | 0.031 | 0.038 | 0.064 | 229 to 261 | no |
| gate-ramp-exit | 12.1 | 0.033 | 0.033 | 0.009 | 0.042 | 227 to 289 | yes |
| gate-ramp-mid | 16.1 | 0.044 | 0.057 | 0.024 | 0.068 | 277 to 354 | no |

Three parts do not hold, so their placements do not rest on the photographs. The rear right dome and the gate of switch 25 stay at the table's objects, which the location drawings confirm: the drawn part of `device.q28-ramp-top-flashers-x2.emitter.1` stands 0.0022 away; the drawn part of `switch.25-right-ramp-enter.sensor` stands 0.0125 away. The gate of switch 27 is measured on the drawn gate, and the table's object confirms it: `switch.27-right-ramp-mid.sensor` (0.511, 0.047), 0.0377 from the table's object.

Parts that this method did not place, and controls and reads that were left out:

- Spinner: The bracket of the spinner of switch 28 lies up to 49 pixels away from one common point on the three photographs, more than the limit, and its reader marks the ends as uncertain.
- Mystery-rider on p1188: The reader took another round insert for it, so it is no control there.
- Daytona on p1188: The sign lies 26 pixels from its image in the fit, more than the limit, so it is no control there.
- Dome-rear-left on p1188: The second reader found its base hidden behind the edge of the ramp, so that first read is not used.
- Gate-ramp-enter on p1188: The second reader found both ends hidden behind the wire ramp, so these first reads are not used.
- Outer end of gate-ramp-exit: The second reader put the point on the tip of the axle, up to 21 pixels from the ear that the first reader took, and also gave the ear's column; the ears are compared. With the tips the part still stays within 0.052 of the drawing.

## Switches inside the motorcycle trough

The table does not model switches 41 to 44, no hole shows them and the trough hides them on every photograph. The manual draws the switches themselves on the plan of the Kick-Out Trough Assembly (manual PDF page 89: the plan of the Kick-Out Trough Assembly 500-6397-00). Eight features of the trough lay that plan onto the manual's drawing of the wired playfield (PDF page 103), which is fitted to the playfield picture. Both sets of controls enclose the four switches. Their places rest on the drawings of this one manual alone; nothing disagrees with them, and photographs confirm the coil Q5 at the low end of the same drawn trough.

| Placement | x | y | Largest leave-one-out error of the plan |
| --- | --- | --- | --- |
| `switch.41-motorcycle-trough-4-top.sensor` | 0.372 | 0.196 | 0.0118 |
| `switch.42-motorcycle-trough-3.sensor` | 0.363 | 0.174 | 0.0118 |
| `switch.43-motorcycle-trough-2.sensor` | 0.355 | 0.151 | 0.0118 |
| `switch.44-motorcycle-trough-1-bottom.sensor` | 0.346 | 0.128 | 0.0118 |

## UK outlane ball deflectors

Two different parts stand beside each outlane. The short slot holds the adjustable outlane post of every machine, on the Outlane Adjustable Post Plate 535-5091-02 under the playfield (PDF page 70, item 4). The UK ball deflector (Q21, Q22) is another assembly, 500-5788-02, whose Coil Mounting Bracket 535-6857-02 four screws hold below the playfield (PDF page 94). An earlier version of this record put the deflectors at the slots.

No photograph shows a fitted deflector, but the undersides show the bracket's screw holes. The Top View of the Ball Deflector Assembly 500-5788-02 (PDF page 94) gives their pattern, a rectangle about three times as long as wide. Two or three of the four holes are free at each outlane; the pattern, turned and scaled, is laid onto them and gives the middle of all four. With only one short pair seen, the pattern could lie on either side of it; the side is the one that the third playfield's diagonal pair, whose middle needs no choice, and the drawing show. A fourth check is the coil location drawing (DR. 7), which draws a dashed circle there. All must agree within 0.02, the holes must fit the pattern within 0.001, and its scale may differ by at most 5% between photographs. The last column is the largest move of the middle when one hole is read 3 pixels wrong.

| Deflector | Picture | x | y | Holes seen | Largest hole residual | Scale | From the recorded place | Between the controls | Largest leave-one-out error | Read error moves it |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `device.q21-left-outlane-ball-deflector-uk-only.effect` | the underside of board 1 | 0.0747 | 0.6687 | 2 | 0.0 | 0.973 | 0.0034 | yes | 0.0247 | 0.0038 |
| `device.q21-left-outlane-ball-deflector-uk-only.effect` | the underside of board 2 | 0.0756 | 0.6638 | 2 | 0.0 | 0.984 | 0.0048 | yes | 0.0185 | 0.0036 |
| `device.q21-left-outlane-ball-deflector-uk-only.effect` | the front underside of board 3 | 0.0843 | 0.6729 | 2 | 0.0 | 1.043 | 0.008 | yes | 0.0197 | 0.0012 |
| `device.q21-left-outlane-ball-deflector-uk-only.effect` | the dashed circle on the coil location drawing (DR. 7) | 0.0701 | 0.676 | | | | 0.0112 | yes | | |
| `device.q22-right-outlane-ball-deflector-uk-only.effect` | the underside of board 1 | 0.8414 | 0.663 | 3 | 0.00049 | 1.001 | 0.0047 | yes | 0.0247 | 0.0012 |
| `device.q22-right-outlane-ball-deflector-uk-only.effect` | the underside of board 2 | 0.8469 | 0.6553 | 3 | 0.00034 | 1.014 | 0.0051 | yes | 0.0185 | 0.0011 |
| `device.q22-right-outlane-ball-deflector-uk-only.effect` | the underside of board 4 | 0.8481 | 0.6626 | 3 | 0.0005 | 0.984 | 0.004 | yes | 0.0132 | 0.0006 |
| `device.q22-right-outlane-ball-deflector-uk-only.effect` | the dashed circle on the coil location drawing (DR. 7) | 0.8532 | 0.6653 | | | | 0.0098 | yes | | |

The recorded places are the means of the photographs: `device.q21-left-outlane-ball-deflector-uk-only.effect` (0.078, 0.668), 0.0444 from the slot of the adjustable post; `device.q22-right-outlane-ball-deflector-uk-only.effect` (0.845, 0.66), 0.0423 from the slot of the adjustable post. Three fits have more controls here than above: the underside of board 2: the insert 2 Xtra Balls at the left outlane, at its socket; the front underside of board 3: the middle hole of the left adjustable outlane post's plate; the coil location drawing (DR. 7): the drawn insert 2 Xtra Balls at the left outlane, the drawn insert 2 Xtra Balls at the right outlane.

## Projections

- **Flippers.** The flipper coils and the end-of-stroke contacts are recorded at the pivot of their flipper.
- **Turbo bumpers.** The coil, the switch and the lamp of a bumper are recorded at its middle. DR. 5 prints the switch numbers on the switch bodies beside the bumpers.
- **Slingshots.** The coil and the switch pair of a slingshot are recorded at the opening for its arm.
- **Drop targets.** A target's switch is recorded at the target's place in the bank, the reset coil at the bank's middle.
- **Orbit, lane and shooter switches.** A rollover is recorded at the slot for its wire, or at the switch under the shooter lane.
- **Trough optos.** Switches 14 and 15 are the two beams of one opto board pair at the up-kicker; both are recorded with Q1 at the opening through which the trough serves a ball.
- **Motorcycle-enter opto.** Switch 37 is recorded once, at the middle of its beam between the transmitter and the receiver board.
- **Ramp gates.** Switches 25, 26 and 27 are recorded at the middle of the wire gate that works them, about 230 to 310 units above the playfield.
- **Stop light.** Lamps 57 to 59 are recorded at the lenses on the front of the housing; x and y are those of the lens, not of the point below it on a photograph.
- **Red domes.** The bulbs of Q26 and Q28 are recorded at the base of their domes. The domes lie on flat plastics, two of them at the rear edge, and are seen in plan; none stands on an upright back panel.
- **Inserts.** A lamp or flasher under the playfield is recorded at the insert, plastic or hole it lights.
- **UK equipment.** Q21 and Q22 are recorded at the middle of the four screw holes for the bracket of the outlane ball deflectors, which are drilled in the playfields although only UK machines were fitted with the parts. The plunger stands 0.003 from that middle.

## Counts

- Placements: 188 (validated 188)
- Located input addresses: 46
- Located output bindings: 91
- Outputs with an omitted spatial key: 0
- Inputs with a controlled `cabinet_or_service` record: 18
- Inputs with a controlled `dip_switch` record: 8
- Inputs with a controlled `unused` record: 12
- Outputs with a controlled `cabinet_or_service` record: 4
- Outputs with a controlled `unused` record: 18
- Outputs with a controlled `virtual` record: 18

## Retained evidence

- Table extraction: 691 files, manifest SHA-256 `c92e6bba4c9c6b5400b5e2a24e8bbd7f8d7018b8ef4337404291f1bd96fb17fc`.
- Manual SHA-256 `a10e91542f9c8ab965d18908626114d1d03cba499f36fa47751045e8adae4731`; committed excerpts under `evidence/excerpts/stern.harley-davidson.1999/`.
- `external:pinmame-review-artifacts/harley-davidson-stern-1999/photographs/`, manifest SHA-256 `1e1f389ad9d9420dc93f079a65af83d3b381b9a2b1e704d1c4e248906e8dc549`.
- `external:pinmame-review-artifacts/harley-davidson-stern-1999/placement-reads/`, manifest SHA-256 `5be5d30379ce1d71da0e55501593f06a9781f902c8f69fd87e695efa8f56d93e`.
- `external:pinmame-review-artifacts/harley-davidson-stern-1999/raised-parts-second-reading/`, manifest SHA-256 `529ee187fa24883df29295386edd8db784af38c626ffd62f02506f2d88cc8b86`.
