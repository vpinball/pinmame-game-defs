# Dungeons & Dragons spatial report

Machine `bally.dungeons-dragons.1987`, coverage `partial`, missing `spatial_placement`.

Most coordinates come from the v2.4 table (SHA-256 `ab66d26a385e9d35a8d0c835bdb9918e42c2973c5486042c5bf8805e7f1289c7`), whose objects are listed in `evidence/excerpts/bally.dungeons-dragons.1987/vpx-table.md`. 37 positions are measured on bare boards, undersides and Figure IIa instead (`tools/seeds/bally/dungeons-dragons-1987-photo-register.json`), where the table has no object, a wrong one or one no other source shows. Two sources check the table's: the manual's location drawings (`tools/seeds/bally/dungeons-dragons-1987-callouts.json`) and a photograph of a bare reproduction playfield (`tools/seeds/bally/dungeons-dragons-1987-photo.json`).

Placements: 5 observed, 158 validated. Not applicable: 19 cabinet_or_service, 1 internal_nonvisual, 15 no_physical_device, 7 unused, 3 virtual.

## Drawings

A placement is validated when its own callout on the factory location drawing (each callout paired with at most one placement of its label, nearest first) lands within 0.07 normalized of it under two least-squares fits of that page: one on independently read controls (jet-bumper caps and flipper pivots, or another crisp mechanism feature where balloons hide a pivot), and one, measured leave-one-out, on the page's other callout reads, from which any read beyond the limit is dropped. Placements without such a read keep their table status. Placements measured on a drawing are never checked against it. The limit is 0.07. 110 of 114 checked placements agree.

| Page | Controls | Largest control error | Pairs |
|---|---:|---:|---:|
| preliminary operating manual PDF p. 25, Figure IIa, playfield switches and solenoids: numbered squares | 7 | 0.0135 | 10 |
| preliminary operating manual PDF p. 25, Figure IIa, playfield switches and solenoids: numbered circles | 7 | 0.0135 | 32 |
| operating manual PDF p. 17, printed 1-11, Figure IIb, playfield lamps | 7 | 0.0167 | 66 |
| preliminary operating manual PDF p. 26, Figure IIb, playfield lamps | 7 | 0.0107 | 6 |

Checked and not confirmed: `placement.solenoid.5.1` (0.0239 by the controls, 0.1773 by the other callouts), `placement.solenoid.7.1` (0.0437 by the controls, 0.0863 by the other callouts), `placement.solenoid.8.1` (0.0847 by the controls, 0.067 by the other callouts), `placement.switch.24.1` (0.0741 by the controls, 0.0822 by the other callouts).

A square stands beside its coil rather than on it, so the numbers of 5, 7 and 8 confirm nothing. The reproduction playfield confirms 5 and 6, the drawn target slots 7 and the kicker's slot 8.

The number 38 stands over the upper rollover slot of the inclined lane. That slot lies 0.0005 from the table's 37, and the rules put 38 beyond both rollovers, so the number confirms neither. The drawn slot confirms 37; 38 stays open.

Figure IIa's squares 16 to 19 do not follow the solenoid table's numbers, so they check nothing.

## Reproduction playfield against the table

26 controls fit the photograph to the table; the largest leave-one-out error is 0.0063. A placement agrees within 0.035. A feature outside the outline of the controls is extrapolated: its offset is printed, but it validates nothing. The openings that it cannot settle are measured in the next section.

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

## Boards, undersides and Figure IIa

`tools/seeds/bally/dungeons-dragons-1987-photo-register.json` holds pixel readings of three bare boards, two undersides, two photographs of the Bell Tower playfield and Figure IIa, and `tools/dungeons_dragons_register.py` checks every position against them with a limit of 0.02. The table's playfield picture is the frame: points of the printed artwork fit the boards to it, and the undersides, the drawing and the Bell Tower are fitted by parts that the boards and the table place. The pages are bell-tower-machine (8 controls, leave-one-out error at most 0.021), bell-tower-reproduction (9 controls, leave-one-out error at most 0.0198), figure-iia (45 controls, leave-one-out error at most 0.0151), reproduction (44 controls, leave-one-out error at most 0.0027), stripped-board (44 controls, leave-one-out error at most 0.0023), under-d (36 controls, leave-one-out error at most 0.0085), under-e (36 controls, leave-one-out error at most 0.0097), used-board (44 controls, leave-one-out error at most 0.003). No two pages differ by more than 0.0149 on any position. 37 positions are measured and 5 confirm the table's coordinate.

These lie outside the controls of a photograph and are accepted by the extrapolation rule of `docs/SPATIAL.md`:

- `placement.gi.playfield.behind-dust-bank`: reproduction: 0.0491 beyond its controls, 3 controls held out over 0.0986, worst error 0.0025; stripped-board: 0.0615 beyond its controls, 2 controls held out over 0.1267, worst error 0.0024; the two boards agree within 0.0017.
- `placement.gi.playfield.left-edge-1`: reproduction: 0.1643 beyond its controls, 23 controls held out over 0.3437, worst error 0.0043; stripped-board: 0.1432 beyond its controls, 20 controls held out over 0.3021, worst error 0.0058; the two boards agree within 0.0057.
- `placement.gi.playfield.left-edge-2`: reproduction: 0.1522 beyond its controls, 21 controls held out over 0.3096, worst error 0.0041; stripped-board: 0.1188 beyond its controls, 14 controls held out over 0.2466, worst error 0.0049; the two boards agree within 0.0046.
- `placement.gi.playfield.left-edge-3`: reproduction: 0.1368 beyond its controls, 20 controls held out over 0.2912, worst error 0.0031; stripped-board: 0.0857 beyond its controls, 9 controls held out over 0.1761, worst error 0.0022; the two boards agree within 0.0032.
- `placement.gi.playfield.left-lane`: reproduction: 0.1633 beyond its controls, 23 controls held out over 0.3437, worst error 0.0043; stripped-board: 0.1459 beyond its controls, 20 controls held out over 0.3021, worst error 0.0058; the two boards agree within 0.0029.
- `placement.gi.playfield.left-return-lower`: reproduction: 0.0552 beyond its controls, 4 controls held out over 0.127, worst error 0.0021; stripped-board: 0.0214 beyond its controls, 2 controls held out over 0.0623, worst error 0.0022; the two boards agree within 0.0001.
- `placement.gi.playfield.left-return-outer`: reproduction: 0.0799 beyond its controls, 9 controls held out over 0.1721, worst error 0.0027; stripped-board: 0.055 beyond its controls, 4 controls held out over 0.1551, worst error 0.0031; the two boards agree within 0.0011.
- `placement.gi.playfield.left-return-upper`: reproduction: 0.0498 beyond its controls, 4 controls held out over 0.127, worst error 0.0021; stripped-board: 0.0121 beyond its controls, 2 controls held out over 0.0623, worst error 0.0022; the two boards agree within 0.0005.
- `placement.gi.playfield.right-edge-1`: reproduction: 0.1496 beyond its controls, 20 controls held out over 0.3135, worst error 0.0058; stripped-board: 0.1747 beyond its controls, 23 controls held out over 0.3756, worst error 0.0046; the two boards agree within 0.0054.
- `placement.gi.playfield.right-edge-2`: reproduction: 0.096 beyond its controls, 9 controls held out over 0.234, worst error 0.0025; stripped-board: 0.1135 beyond its controls, 13 controls held out over 0.2274, worst error 0.0037; the two boards agree within 0.0034.
- `placement.gi.playfield.right-edge-3`: reproduction: 0.0724 beyond its controls, 4 controls held out over 0.1541, worst error 0.0015; stripped-board: 0.0873 beyond its controls, 8 controls held out over 0.2136, worst error 0.0026; the two boards agree within 0.0025.
- `placement.gi.playfield.right-edge-4`: reproduction: 0.0431 beyond its controls, 2 controls held out over 0.0986, worst error 0.0014; stripped-board: 0.0611 beyond its controls, 2 controls held out over 0.1267, worst error 0.0017; the two boards agree within 0.0018.
- `placement.gi.playfield.right-ramp-lower`: reproduction: 0.1394 beyond its controls, 19 controls held out over 0.2909, worst error 0.0047; stripped-board: 0.1665 beyond its controls, 23 controls held out over 0.3756, worst error 0.0046; the two boards agree within 0.0077.
- `placement.gi.playfield.right-ramp-upper`: reproduction: 0.1653 beyond its controls, 22 controls held out over 0.3312, worst error 0.0066; stripped-board: 0.1873 beyond its controls, 23 controls held out over 0.3756, worst error 0.0046; the two boards agree within 0.004.
- `placement.gi.playfield.right-return`: reproduction: 0 beyond its controls, largest leave-one-out error 0.0027; stripped-board: 0.0082 beyond its controls, 2 controls held out over 0.1268, worst error 0.0023; the two boards agree within 0.0018.
- `placement.gi.playfield.upper-left-lane-slot`: reproduction: 0.175 beyond its controls, 23 controls held out over 0.3507, worst error 0.0042; stripped-board: 0.1852 beyond its controls, 27 controls held out over 0.3761, worst error 0.0051; the two boards agree within 0.003.
- `placement.gi.playfield.upper-right`: reproduction: 0.1807 beyond its controls, 24 controls held out over 0.366, worst error 0.0073; stripped-board: 0.1812 beyond its controls, 24 controls held out over 0.3765, worst error 0.0076; the two boards agree within 0.0041.
- `placement.solenoid.10.1`: reproduction: 0.0801 beyond its controls, 11 controls held out over 0.1708, worst error 0.0039; stripped-board: 0.0628 beyond its controls, 5 controls held out over 0.1321, worst error 0.0019; the two boards agree within 0.0043.
- `placement.solenoid.11.1`: reproduction: 0.1849 beyond its controls, 23 controls held out over 0.377, worst error 0.0056; stripped-board: 0.2111 beyond its controls, 27 controls held out over 0.4311, worst error 0.0098; the two boards agree within 0.0048.
- `placement.solenoid.14.1`: reproduction: 0.0484 beyond its controls, 9 controls held out over 0.1123, worst error 0.003; stripped-board: 0.055 beyond its controls, 8 controls held out over 0.131, worst error 0.0022; the two boards agree within 0.0014.
- `placement.solenoid.15.1`: under-d: 0.0595 beyond its controls, 2 controls held out over 0.1952, worst error 0.0031; under-e: 0.0595 beyond its controls, 2 controls held out over 0.1952, worst error 0.0027; the two boards agree within 0.0087.
- `placement.solenoid.18.1`: reproduction: 0.0329 beyond its controls, 2 controls held out over 0.0986, worst error 0.0017; stripped-board: 0.0526 beyond its controls, 2 controls held out over 0.1268, worst error 0.0023; the two boards agree within 0.0004.
- `placement.solenoid.20.1`: reproduction: 0.0459 beyond its controls, 4 controls held out over 0.127, worst error 0.0021; stripped-board: 0.0441 beyond its controls, 4 controls held out over 0.1551, worst error 0.0031; the two boards agree within 0.0004.
- `placement.solenoid.46.2`: reproduction: 0.0785 beyond its controls, 9 controls held out over 0.234, worst error 0.0025; stripped-board: 0.0995 beyond its controls, 8 controls held out over 0.2136, worst error 0.0026; the two boards agree within 0.0021.
- `placement.solenoid.8.1`: reproduction: 0.2073 beyond its controls, 31 controls held out over 0.4159, worst error 0.0093; stripped-board: 0.2074 beyond its controls, 31 controls held out over 0.4173, worst error 0.0114; the two boards agree within 0.0032.
- `placement.switch.23.1`: reproduction: 0.2073 beyond its controls, 31 controls held out over 0.4159, worst error 0.0093; stripped-board: 0.2075 beyond its controls, 31 controls held out over 0.4173, worst error 0.0114; the two boards agree within 0.0032.
- `placement.switch.24.1`: reproduction: 0.2024 beyond its controls, 27 controls held out over 0.4096, worst error 0.0084; stripped-board: 0.2107 beyond its controls, 27 controls held out over 0.4311, worst error 0.0098; the two boards agree within 0.0052.
- `placement.switch.31.1`: reproduction: 0.0801 beyond its controls, 11 controls held out over 0.1708, worst error 0.0039; stripped-board: 0.0628 beyond its controls, 5 controls held out over 0.1321, worst error 0.0019; the two boards agree within 0.0043.
- `placement.switch.8.1`: reproduction: 0.0484 beyond its controls, 9 controls held out over 0.1123, worst error 0.003; stripped-board: 0.055 beyond its controls, 8 controls held out over 0.131, worst error 0.0022; the two boards agree within 0.0014.

Two holes near the front corners, measured by the same rule, are controls of the undersides:

- `landmark.front-left-hole` (0.121, 0.939): reproduction: 0.0938 beyond its controls, 10 controls held out over 0.2169, worst error 0.0024; stripped-board: 0.1019 beyond its controls, 12 controls held out over 0.2173, worst error 0.0024; the two boards agree within 0.0012.
- `landmark.front-right-hole` (0.84, 0.972): reproduction: 0.163 beyond its controls, 19 controls held out over 0.3564, worst error 0.0038; stripped-board: 0.1763 beyond its controls, 22 controls held out over 0.3636, worst error 0.0051; the two boards agree within 0.0006.

These parts are drawn on Figure IIa inside its controls, and a table object agrees:

| Placement | Drawn at x | y | Table object | Offset |
|---|---:|---:|---|---:|
| `placement.solenoid.7.1` | 0.908 | 0.171 | its own | 0.0038 |
| `placement.switch.37.1` | 0.079 | 0.154 | its own | 0.0151 |
| `placement.switch.43.1` | 0.829 | 0.124 | Gate.Gate5 | 0.0095 |

## General illumination

28 sockets are placed. The manual shades 27 circles on Figure IIb; it draws the sockets of the left lane and beside the upper right flipper without shading, and one shaded circle is not identified. A socket is validated when at least two sources agree and either their controls enclose it or the extrapolation rule accepts it.

| Socket | x | y | Position from | Checked by | Offset | Inside the controls | Status |
|---|---:|---:|---|---|---:|---|---|
| between the inclined lane and the left bumper | 0.277 | 0.181 | reproduction | stripped board, used board | 0.0088 | no | validated |
| between the top and right bumpers | 0.679 | 0.171 | reproduction | stripped board, used board | 0.0056 | no | validated |
| beside the Bell Tower ramp, rear | 0.824 | 0.299 | reproduction | stripped board, used board | 0.004 | no | validated |
| beside the Bell Tower ramp, front | 0.822 | 0.33 | reproduction | stripped board, used board | 0.0077 | no | validated |
| behind the Dust targets, in the post area | 0.701 | 0.352 | reproduction | stripped board, used board | 0.0017 | no | validated |
| left edge, rear | 0.102 | 0.394 | reproduction | stripped board, used board | 0.0057 | no | validated |
| left edge, middle | 0.07 | 0.453 | reproduction | stripped board, used board | 0.0046 | no | validated |
| left edge, front | 0.063 | 0.504 | reproduction | stripped board, used board | 0.0032 | no | validated |
| right edge, first from the rear | 0.938 | 0.427 | reproduction | stripped board, used board | 0.0054 | no | validated |
| right edge, second | 0.949 | 0.519 | reproduction | stripped board, used board | 0.0034 | no | validated |
| right edge, third | 0.949 | 0.554 | reproduction | stripped board, used board | 0.0025 | no | validated |
| right edge, fourth | 0.95 | 0.599 | reproduction | stripped board, used board | 0.0018 | no | validated |
| behind the rebound rubber, rear | 0.119 | 0.595 | reproduction | stripped board, used board | 0.0005 | no | validated |
| behind the rebound rubber, front | 0.11 | 0.615 | reproduction | stripped board, used board | 0.0004 | no | validated |
| left edge at the return lane | 0.078 | 0.656 | reproduction | stripped board, used board | 0.0011 | no | validated |
| left slingshot | 0.231 | 0.754 | reproduction | stripped board, used board | 0.0024 | yes | validated |
| right slingshot | 0.686 | 0.752 | reproduction | stripped board, used board | 0.0017 | yes | validated |
| Bell Tower, right rear corner | 0.943 | 0.125 | drawn socket | Light.GI26 | 0.0345 | no | observed |
| Bell Tower, left of the drop targets | 0.84 | 0.168 | bell tower reproduction | bell tower machine, figure iia | 0.0042 | yes | validated |
| Dust targets, left | 0.647 | 0.38 | drawn socket | Light.GI20 | 0.0098 | yes | validated |
| Dust targets, middle | 0.721 | 0.413 | drawn socket | Light.GI24 | 0.0065 | yes | validated |
| Dust targets, right | 0.755 | 0.431 | drawn socket | Light.GI19 | 0.0071 | yes | validated |
| Shield targets, rear | 0.208 | 0.462 | figure iia | under d, under e | 0.0026 | yes | validated |
| Shield targets, front | 0.179 | 0.479 | figure iia | under d, under e | 0.0025 | yes | validated |
| Sword targets, rear | 0.253 | 0.284 | figure iia | under d, under e | 0.0141 | yes | validated |
| Sword targets, front | 0.23 | 0.295 | drawn socket | none |  | no | observed |
| left lane, rear | 0.133 | 0.36 | reproduction | stripped board, used board | 0.0049 | no | validated |
| between the upper right flipper and the right return lane | 0.864 | 0.672 | reproduction | stripped board, used board | 0.0018 | no | validated |

## Projections

- slingshot wall centre: the kicker arm works through it: `solenoid.left-slingshot`, `solenoid.right-slingshot`
- opening of the board or table kicker at the ball the coil moves; the coil sits below or beside it: `solenoid.left-lair-kicker`, `solenoid.left-teleport`, `solenoid.outhole-kicker`, `solenoid.right-lair-kicker`, `solenoid.right-teleport`, `solenoid.trough-eject`
- inner end of the oval opening through which the contact reaches the rubber: `switch.left-slingshot`, `switch.right-slingshot`
- middle target of the bank its coil resets: `solenoid.drop-target-reset`
- pivot hole of the saver gate; the coil sits beside it: `solenoid.left-ball-saver`, `solenoid.right-ball-saver`
- flipper pivot; the coil sits beside it: `solenoid.left-flipper`, `solenoid.right-flippers`
- middle of the coil on the undersides, below the board: `solenoid.knocker`
- middle of the gate's bracket: `switch.million-gate`
- bulb circle on Figure IIa, measured: `lamp.shield-flash`
- insert, dome or bulb light of the table; the drawing confirms the numbered insert or bulb: `lamp.advance-level-bottom`, `lamp.advance-level-top`, `lamp.back-panel-100k`, `lamp.back-panel-extra-life`, `lamp.back-panel-summon-help`, `lamp.bottom-bumper`, `lamp.drop-target-flash`, `lamp.dust-1`, `lamp.dust-2`, `lamp.dust-3`, `lamp.dust-4`, `lamp.dust-flash`, `lamp.extra-life`, `lamp.flame-10k`, `lamp.flame-11k`, `lamp.flame-12k`, `lamp.flame-13k`, `lamp.flame-14k`, `lamp.flame-15k`, `lamp.flame-16k`, `lamp.flame-17k`, `lamp.flame-18k`, `lamp.flame-19k`, `lamp.flame-1k`, `lamp.flame-20k`, `lamp.flame-2k`, `lamp.flame-2x`, `lamp.flame-3k`, `lamp.flame-3x`, `lamp.flame-4k`, `lamp.flame-5k`, `lamp.flame-6k`, `lamp.flame-7k`, `lamp.flame-8k`, `lamp.flame-9k`, `lamp.left-bumper`, `lamp.left-dragons-lair`, `lamp.left-return-lane`, `lamp.left-slingshot-flash`, `lamp.left-teleport-bottom`, `lamp.left-teleport-top`, `lamp.level-2x`, `lamp.level-3x`, `lamp.level-4x`, `lamp.level-5x`, `lamp.million-flash`, `lamp.restore-dust-bottom`, `lamp.restore-dust-top`, `lamp.restore-shield-bottom`, `lamp.restore-shield-top`, `lamp.restore-sword-bottom`, `lamp.restore-sword-top`, `lamp.restore-weapons`, `lamp.right-bumper`, `lamp.right-dragons-lair`, `lamp.right-return-lane`, `lamp.right-slingshot-flash`, `lamp.right-teleport-bottom`, `lamp.right-teleport-top`, `lamp.shield-1`, `lamp.shield-2`, `lamp.shield-3`, `lamp.skill-lane-bottom-flash`, `lamp.skill-lane-middle-flash`, `lamp.skill-lane-top-flash`, `lamp.sword-1`, `lamp.sword-2`, `lamp.sword-3`, `lamp.sword-flash`, `lamp.top-bumper`

## Open placements

`placement.gi.playfield.million-lane-rear`, `placement.gi.playfield.sword-bank-2`, `placement.switch.38.1`, `placement.switch.41.1`, `placement.switch.42.1`.

## Decision

Not promotable: spatial placement is open. The gates 38 and 42 hang behind the upright back panel and 41 hangs at the left teleport; the table alone places them. Two photographs of one machine from different directions, taken from above or behind the panel, that show each gate's wire and at least twelve identifiable points of the playfield would settle 38 and 42, and one plan view of a machine with its left gate fitted would settle 41. The front lamp of the Sword bank is shaded on Figure IIb, but no photograph found shows its socket; an unobstructed view of that bank from above would settle it. The rear lamp of the Bell Tower is measured on the drawing and the table alone: the controls of the two photographs that show its hole predict one another within 0.021, more than the limit of 0.02, so a sharper plan view of a Bell Tower playfield would settle it.
