# Dungeons & Dragons spatial report

Machine `bally.dungeons-dragons.1987`, coverage `partial`, missing `output_semantics`, `spatial_placement`.

Coordinates come from the v2.4 table (SHA-256 `ab66d26a385e9d35a8d0c835bdb9918e42c2973c5486042c5bf8805e7f1289c7`), whose objects are listed in `evidence/excerpts/bally.dungeons-dragons.1987/vpx-table.md`. Two sources check them: the manual's location drawings (`tools/seeds/bally/dungeons-dragons-1987-callouts.json`) and a photograph of a bare reproduction playfield (`tools/seeds/bally/dungeons-dragons-1987-photo.json`).

Placements: 47 observed, 114 validated. Not applicable: 19 cabinet_or_service, 3 internal_nonvisual, 13 no_physical_device, 7 unused, 3 virtual.

## Drawings

A placement is validated when its own callout on the factory location drawing (each callout paired with at most one placement of its label, nearest first) lands within 0.07 normalized of it under two least-squares fits of that page: one on independently read controls (jet-bumper caps and flipper pivots, or another crisp mechanism feature where balloons hide a pivot), and one, measured leave-one-out, on the page's other callout reads, from which any read beyond the limit is dropped. Placements without such a read keep their table status. Placements measured on a drawing are never checked against it. The limit is 0.07. 110 of 114 checked placements agree.

| Page | Controls | Largest control error | Pairs |
|---|---:|---:|---:|
| preliminary operating manual PDF p. 25, Figure IIa, playfield switches and solenoids: numbered squares | 7 | 0.0135 | 10 |
| preliminary operating manual PDF p. 25, Figure IIa, playfield switches and solenoids: numbered circles | 7 | 0.0135 | 32 |
| operating manual PDF p. 17, printed 1-11, Figure IIb, playfield lamps | 7 | 0.0167 | 66 |
| preliminary operating manual PDF p. 26, Figure IIb, playfield lamps | 7 | 0.0107 | 6 |

Checked and not confirmed: `placement.solenoid.5.1` (0.0239 by the controls, 0.1773 by the other callouts), `placement.solenoid.7.1` (0.0437 by the controls, 0.0863 by the other callouts), `placement.solenoid.8.1` (0.0847 by the controls, 0.067 by the other callouts), `placement.switch.24.1` (0.0741 by the controls, 0.0822 by the other callouts).

A square stands beside its coil rather than on it, so the numbers of 5, 7 and 8 leave those coils unconfirmed; the photograph confirms 5 and 6.

The number 38 stands over the upper rollover slot of the inclined lane. That slot lies 0.0005 from the table's 37, and the rules put 38 beyond both rollovers, so the read confirms neither and both stay open.

Figure IIa's squares 16 to 19 do not follow the solenoid table's numbers, so they check nothing.

## Photograph

26 controls fit the photograph to the table; the largest leave-one-out error is 0.0063. A placement agrees within 0.035. A feature outside the outline of the controls is extrapolated: its offset is printed, but it validates nothing.

| Placement | Feature | Offset | Agrees | Inside the controls |
|---|---|---:|---|---|
| `placement.solenoid.10.1` | left teleport opening | 0.0056 | yes | no |
| `placement.solenoid.11.1` | right teleport opening | 0.0134 | yes | no |
| `placement.solenoid.14.1` | outhole opening | 0.0387 | no | no |
| `placement.solenoid.46.1` | right flipper shaft hole | 0.0038 | yes | no |
| `placement.solenoid.46.2` | upper right flipper shaft hole | 0.0145 | yes | no |
| `placement.solenoid.48.1` | left flipper shaft hole | 0.0109 | yes | no |
| `placement.solenoid.5.1` | left slingshot slot | 0.0095 | yes | yes |
| `placement.solenoid.6.1` | right slingshot slot | 0.0154 | yes | yes |
| `placement.switch.23.1` | left lair slot | 0.0278 | yes | no |
| `placement.switch.24.1` | right lair slot | 0.0424 | no | no |
| `placement.switch.31.1` | left teleport opening | 0.0056 | yes | no |
| `placement.switch.32.1` | left teleport opening | 0.0056 | yes | no |
| `placement.switch.39.1` | right teleport opening | 0.0134 | yes | no |
| `placement.switch.40.1` | right teleport opening | 0.0134 | yes | no |
| `placement.switch.44.1` | restore weapons slot | 0.0096 | yes | no |
| `placement.switch.8.1` | outhole opening | 0.0387 | no | no |

## General illumination

The manual counts 27 shaded circles on Figure IIb. 26 are placed. A socket is validated only when two positions agree and the controls of every page used enclose it. The edges have no control beyond them, so most sockets stay observed although both sources agree.

| Socket | x | y | Position from | Checked by | Offset | Inside the controls | Status |
|---|---:|---:|---|---|---:|---|---|
| between the inclined lane and the left bumper | 0.272 | 0.174 | routed hole on the photograph | drawing | 0.0049 | no | observed |
| between the top and right bumpers | 0.683 | 0.169 | routed hole on the photograph | drawing | 0.0074 | no | observed |
| beside the Bell Tower ramp, rear | 0.828 | 0.302 | routed hole on the photograph | drawing | 0.0124 | no | observed |
| beside the Bell Tower ramp, front | 0.826 | 0.333 | routed hole on the photograph | drawing | 0.0084 | no | observed |
| behind the Dust targets, in the post area | 0.702 | 0.354 | routed hole on the photograph | drawing | 0.0071 | no | observed |
| left edge, rear | 0.096 | 0.391 | routed hole on the photograph | drawing | 0.0111 | no | observed |
| left edge, middle | 0.062 | 0.456 | routed hole on the photograph | drawing | 0.0152 | no | observed |
| left edge, front | 0.059 | 0.503 | routed hole on the photograph | drawing | 0.0107 | no | observed |
| right edge, first from the rear | 0.941 | 0.431 | routed hole on the photograph | drawing | 0.0164 | no | observed |
| right edge, second | 0.948 | 0.523 | routed hole on the photograph | drawing | 0.015 | no | observed |
| right edge, third | 0.948 | 0.558 | routed hole on the photograph | drawing | 0.014 | no | observed |
| right edge, fourth | 0.948 | 0.602 | routed hole on the photograph | drawing | 0.0133 | no | observed |
| behind the rebound rubber, rear | 0.118 | 0.593 | routed hole on the photograph | drawing | 0.0166 | no | observed |
| behind the rebound rubber, front | 0.11 | 0.614 | routed hole on the photograph | drawing | 0.0096 | no | observed |
| left edge at the return lane | 0.078 | 0.656 | routed hole on the photograph | drawing | 0.0093 | no | observed |
| left slingshot | 0.232 | 0.753 | routed hole on the photograph | drawing | 0.0184 | no | observed |
| right slingshot | 0.684 | 0.751 | routed hole on the photograph | drawing | 0.0107 | no | observed |
| Bell Tower, right rear corner | 0.943 | 0.125 | drawn socket | Light.GI26 | 0.0345 | no | observed |
| Bell Tower, left of the drop targets | 0.833 | 0.176 | drawn socket | Light.GI23 | 0.0054 | no | observed |
| Dust targets, left | 0.647 | 0.38 | drawn socket | Light.GI20 | 0.0098 | yes | validated |
| Dust targets, middle | 0.721 | 0.413 | drawn socket | Light.GI24 | 0.0065 | yes | validated |
| Dust targets, right | 0.755 | 0.431 | drawn socket | Light.GI19 | 0.0071 | yes | validated |
| Shield targets, rear | 0.203 | 0.456 | drawn socket | Light.GI12 | 0.0108 | no | observed |
| Shield targets, front | 0.173 | 0.473 | drawn socket | Light.GI11 | 0.0168 | no | observed |
| Sword targets, rear | 0.25 | 0.278 | drawn socket | none |  | no | observed |
| Sword targets, front | 0.23 | 0.295 | drawn socket | none |  | no | observed |

## Projections

- slingshot wall centre: the kicker arm works through it: `solenoid.left-slingshot`, `solenoid.right-slingshot`
- table kicker or teleport opening at the ball the coil moves; the coil sits below or beside it: `solenoid.left-lair-kicker`, `solenoid.left-teleport`, `solenoid.outhole-kicker`, `solenoid.right-lair-kicker`, `solenoid.right-teleport`, `solenoid.trough-eject`
- middle target of the bank its coil resets: `solenoid.drop-target-reset`
- pivot of the table's saver gate: `solenoid.left-ball-saver`, `solenoid.right-ball-saver`
- flipper pivot; the coil sits beside it: `solenoid.left-flipper`, `solenoid.right-flippers`
- number on Figure IIa beside the part, measured: `solenoid.knocker`, `switch.left-slingshot`, `switch.right-slingshot`
- bulb circle on Figure IIb, measured: `lamp.shield-flash`
- insert, dome or bulb light of the table; the drawing confirms the numbered insert or bulb: `lamp.advance-level-bottom`, `lamp.advance-level-top`, `lamp.back-panel-100k`, `lamp.back-panel-extra-life`, `lamp.back-panel-summon-help`, `lamp.bottom-bumper`, `lamp.drop-target-flash`, `lamp.dust-1`, `lamp.dust-2`, `lamp.dust-3`, `lamp.dust-4`, `lamp.dust-flash`, `lamp.extra-life`, `lamp.flame-10k`, `lamp.flame-11k`, `lamp.flame-12k`, `lamp.flame-13k`, `lamp.flame-14k`, `lamp.flame-15k`, `lamp.flame-16k`, `lamp.flame-17k`, `lamp.flame-18k`, `lamp.flame-19k`, `lamp.flame-1k`, `lamp.flame-20k`, `lamp.flame-2k`, `lamp.flame-2x`, `lamp.flame-3k`, `lamp.flame-3x`, `lamp.flame-4k`, `lamp.flame-5k`, `lamp.flame-6k`, `lamp.flame-7k`, `lamp.flame-8k`, `lamp.flame-9k`, `lamp.left-bumper`, `lamp.left-dragons-lair`, `lamp.left-return-lane`, `lamp.left-slingshot-flash`, `lamp.left-teleport-bottom`, `lamp.left-teleport-top`, `lamp.level-2x`, `lamp.level-3x`, `lamp.level-4x`, `lamp.level-5x`, `lamp.million-flash`, `lamp.restore-dust-bottom`, `lamp.restore-dust-top`, `lamp.restore-shield-bottom`, `lamp.restore-shield-top`, `lamp.restore-sword-bottom`, `lamp.restore-sword-top`, `lamp.restore-weapons`, `lamp.right-bumper`, `lamp.right-dragons-lair`, `lamp.right-return-lane`, `lamp.right-slingshot-flash`, `lamp.right-teleport-bottom`, `lamp.right-teleport-top`, `lamp.shield-1`, `lamp.shield-2`, `lamp.shield-3`, `lamp.skill-lane-bottom-flash`, `lamp.skill-lane-middle-flash`, `lamp.skill-lane-top-flash`, `lamp.sword-1`, `lamp.sword-2`, `lamp.sword-3`, `lamp.sword-flash`, `lamp.top-bumper`

## Open placements

`placement.gi.playfield.behind-dust-bank`, `placement.gi.playfield.left-edge-1`, `placement.gi.playfield.left-edge-2`, `placement.gi.playfield.left-edge-3`, `placement.gi.playfield.left-return-lower`, `placement.gi.playfield.left-return-outer`, `placement.gi.playfield.left-return-upper`, `placement.gi.playfield.left-slingshot`, `placement.gi.playfield.million-lane-rear`, `placement.gi.playfield.million-lane-side`, `placement.gi.playfield.right-edge-1`, `placement.gi.playfield.right-edge-2`, `placement.gi.playfield.right-edge-3`, `placement.gi.playfield.right-edge-4`, `placement.gi.playfield.right-ramp-lower`, `placement.gi.playfield.right-ramp-upper`, `placement.gi.playfield.right-slingshot`, `placement.gi.playfield.shield-bank-1`, `placement.gi.playfield.shield-bank-2`, `placement.gi.playfield.sword-bank-1`, `placement.gi.playfield.sword-bank-2`, `placement.gi.playfield.upper-left-lane-slot`, `placement.gi.playfield.upper-right`, `placement.lamp.29.1`, `placement.solenoid.10.1`, `placement.solenoid.11.1`, `placement.solenoid.14.1`, `placement.solenoid.15.1`, `placement.solenoid.18.1`, `placement.solenoid.20.1`, `placement.solenoid.46.1`, `placement.solenoid.46.2`, `placement.solenoid.48.1`, `placement.solenoid.7.1`, `placement.solenoid.8.1`, `placement.switch.21.1`, `placement.switch.21.2`, `placement.switch.22.1`, `placement.switch.22.2`, `placement.switch.23.1`, `placement.switch.24.1`, `placement.switch.31.1`, `placement.switch.37.1`, `placement.switch.38.1`, `placement.switch.41.1`, `placement.switch.42.1`, `placement.switch.43.1`.

## Decision

Not promotable. Figure IIb is said to mark 27 general illumination sockets and 26 are identified; the last needs a photograph of a wired playfield's underside or its bare board. The placements listed as open rest on one source, or on two of which one is extrapolated. Outside the spatial evidence, the load of public lamps 47 and 95 is unknown.
