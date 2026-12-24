# The Flintstones (Williams, 1994) spatial review

Status: observed. Every switch, coil, motor, lamp and playfield flasher has a placement or a controlled `not_applicable` record; the five G.I. strings have none, so the record stays at `machines/partial/williams/the-flintstones-1994.json`.

The geometry source is the retained known-working `The Flintstones (Williams 1994) v1.25.7.vpx` (SHA-256 `88c7a36ade06cf2df8aa78e2ede85d040b11330e45dff69897cc3402f2105384`); its embedded script (SHA-256 `352efc7660b8257df9f3534c5b01262de8ce10934047907e1a5a8e64e124f94d`) is the runtime binding authority. Exact playfield bounds are `left=0 top=0 right=964 bottom=2162`; every table coordinate is x/964 and y/2162 rounded to six places.

## How the placements were checked

- **Photographs.** 67 places are measured on the table's flat picture of the playfield and found again on photographs of undersides within 0.02 (`tools/seeds/williams/the-flintstones-1994-photo-register.json`). They show two bare boards, one of them again with its lamp boards fitted and finished, and a second machine.
- **Factory drawings.** 105 of 105 compared placements lie within 0.04 of their own callout on the lamp, switch and coil/flasher drawings (`tools/seeds/williams/the-flintstones-1994-callouts.json`). The drawings disagree with the table on switches 28 and 76, the numbers of targets 41-44, lamp 68, the top diverter's coil (8), the left gate (36) and flashers 19 and 21; these are left out of that comparison and treated one by one in the device notes.
- A lamp is validated only where a photograph shows its socket below the window, because the table's insert lights show no bulb.
- The drawing numbers the 4-bank's targets 44 to 41 from the rear; the ROM's names, the lamps beside them, the script and a photograph of the letters give 41 to 44, which is recorded. By place, the targets lie within 0.0048 of the drawn ones.
- One of the two bare boards lacks the bulb holes of flashers 17, 18 and 28; the other board and the second machine have them.

| Photograph | Board | Controls | Largest leave-one-out error |
| --- | --- | ---: | ---: |
| A1: underside with the lamp boards fitted, no harness | board of post 2000400 | 37 | 0.0135 |
| A3: finished underside of the same board | board of post 2000400 | 10 | 0.0231 |
| E1: underside with the lamp boards removed, front end up | machine of post 4654762 | 17 | 0.0041 |
| E2: the same underside, rear end up | machine of post 4654762 | 14 | 0.0076 |
| M6: undersides of two bare boards side by side, read on the left one | left board of post 1915996 | 68 | 0.0142 |
| M8: bare underside before anything was fitted | board of post 2000400 | 64 | 0.0159 |

Three slots at the front lie outside the controls of both bare boards' photographs and are settled by the extrapolation rule in docs/SPATIAL.md:

- `switch.matrix-71.sensor`: M6: 0.0425 beyond its controls, 7 controls held out over 0.0894, worst error 0.0109; M8: 0.0481 beyond its controls, 9 controls held out over 0.1002, worst error 0.0077.
- `switch.matrix-74.sensor`: M6: 0.0456 beyond its controls, 8 controls held out over 0.0924, worst error 0.0127; M8: 0.0453 beyond its controls, 7 controls held out over 0.0953, worst error 0.0124.
- `switch.matrix-75.sensor`: M6: 0.0607 beyond its controls, 4 controls held out over 0.142, worst error 0.0043; M8: 0.068 beyond its controls, 3 controls held out over 0.142, worst error 0.0111.

## Open places

- General-illumination strings 1-5 have no coordinate. The undersides show sockets, and the retained table's mesh draws bulbs, but no source assigns them to the strings: the manual prints no socket list, and no photograph found resolves the wire colours. *Closes with:* an owner's tracing of the strings, a photograph of the G.I. wiring with readable wire colours, or a film of the ROM's G.I. test (T.6), which lights one string at a time.
- The factory lamp drawing confirms the table's lights within 0.02, but cables, lamp boards or brackets hide the sockets on every photograph found, or the socket's read lies more than 0.02 from the window (the right DRAIN SAVE lamp). `lamp.matrix-14.emitter`, `lamp.matrix-23.emitter`, `lamp.matrix-31.emitter`, `lamp.matrix-38.emitter`, `lamp.matrix-41.emitter.2`, `lamp.matrix-42.emitter`, `lamp.matrix-43.emitter`, `lamp.matrix-45.emitter`, `lamp.matrix-46.emitter`, `lamp.matrix-47.emitter`, `lamp.matrix-48.emitter`, `lamp.matrix-86.emitter.2`. *Closes with:* photographs of the underside with the lamp boards fitted and the cables pulled aside, or of each lamp board together with holes of the wood.
- One photograph of the finished underside shows each socket near its window, but outside the readable holes that fix the photograph, so it does not count as a check. `lamp.matrix-11.emitter`, `lamp.matrix-12.emitter`, `lamp.matrix-13.emitter`, `lamp.matrix-41.emitter.1`, `lamp.matrix-64.emitter.1`, `lamp.matrix-64.emitter.2`, `lamp.matrix-66.emitter`. *Closes with:* a photograph of the underside of another machine with its lamp boards fitted that shows holes on the far side of these sockets.
- Lamps near the bowling targets, placed at the table's lights. The lamp drawing gives 67 no leader and ends the leader of 68 0.084 from the table's light. `lamp.matrix-67.emitter`, `lamp.matrix-68.emitter`. *Closes with:* a photograph of the bowling targets from above or below that shows both bulbs.
- The table models no trough parts; the five optos and the trough coil share the trough exit, and the drawings print their balloons over the trough without leaders. `switch.matrix-31.sensor`, `switch.matrix-32.sensor`, `switch.matrix-33.sensor`, `switch.matrix-34.sensor`, `switch.matrix-35.sensor`, `device.ball-trough.effect`. *Closes with:* a photograph of the trough with its two opto boards in the playfield and at least six recognizable holes around it.
- Exit switches of the Boulder Machine and of the left ramp, placed at the table's triggers; the switch drawing prints no callout for either. `switch.matrix-25.sensor`, `switch.matrix-78.sensor`. *Closes with:* photographs of the machine and of the left ramp in place that show the switches and recognizable points of the board.
- The table has the switch in the narrow slot left of the popper, and a photograph shows a wire in that slot; the switch drawing marks a square 0.106 away, at the exit of the Boulder Machine. `switch.matrix-76.sensor`. *Closes with:* a photograph of the underside at the popper that shows which switch works in the slot, with its wires (Green-Violet and White-Blue).
- Gate and diverter at the panel behind the playfield. Photographs show the gate on the rear rail where the table has it, unmeasured; the drawing shows the diverter's coil 0.127 from the table's diverter. `device.left-up-down-gate.effect`, `device.top-diverter.effect`. *Closes with:* two photographs of the rear panel from clearly different sides, each with at least twelve recognizable holes or inserts.
- Read on the factory drawing, which disagrees with the table's bulbs by 0.278 and 0.035. `device.flintstones-flasher.emitter`, `device.dino-slide-flasher.emitter`. *Closes with:* photographs of the bottom arch and of the rear panel with these flashers visible.
- The second playfield bulb of the Bowl-O-Rama flasher (22) and of the Fred's Choice flasher (28) has no coordinate; the drawing shows one bulb each. *Closes with:* a photograph of these flashers lit in the ROM's flasher test (T.5).

## Explicit projections

- pinmame.input.switch 31: Projected onto the trough exit kicker BallRelease: the retained table models no trough opto objects (its cvpmTrough holds the balls virtually and exits them at BallRelease), so the five trough optos share the exit position.
- pinmame.input.switch 32: Projected onto the trough exit kicker BallRelease: the retained table models no trough opto objects (its cvpmTrough holds the balls virtually and exits them at BallRelease), so the five trough optos share the exit position.
- pinmame.input.switch 33: Projected onto the trough exit kicker BallRelease: the retained table models no trough opto objects (its cvpmTrough holds the balls virtually and exits them at BallRelease), so the five trough optos share the exit position.
- pinmame.input.switch 34: Projected onto the trough exit kicker BallRelease: the retained table models no trough opto objects (its cvpmTrough holds the balls virtually and exits them at BallRelease), so the five trough optos share the exit position.
- pinmame.input.switch 35: Projected onto the trough exit kicker BallRelease: the retained table models no trough opto objects (its cvpmTrough holds the balls virtually and exits them at BallRelease), so the five trough optos share the exit position.
- pinmame.output.solenoid 5: Projected to the mean of the three 3-bank drop targets (HitTarget Sw45-Sw47): the reset coil sits under the bank and the retained table models no coil object.
- pinmame.output.solenoid 6: Projected to the mean of the four 4-bank drop targets (HitTarget Sw41-Sw44): the reset coil sits under the bank and the retained table models no coil object.

## Counts

- Placements: 151
- Validated input addresses: 38
- Observed-only input addresses: 8
- Validated output bindings: 71
- Observed-only output bindings: 24
- Output bindings with no coordinate: 5
- Inputs with a controlled `cabinet_or_service` record: 18
- Inputs with a controlled `constant` record: 1
- Inputs with a controlled `dip_switch` record: 8
- Inputs with a controlled `internal_nonvisual` record: 3
- Inputs with a controlled `unused` record: 12
- Outputs with a controlled `cabinet_or_service` record: 5
- Outputs with a controlled `virtual` record: 14

## Promotion decision

Refused. `coverage.missing` is `["spatial_placement"]`: the five G.I. strings have no socket positions, and the placements listed under Open places are observed.

## Retained evidence

- Extraction manifest `external:pinmame-vpx-sources/williams/the-flintstones-1994/extracted-vpxtool.manifest.json`, SHA-256 `c748c3b416a8cb8b8974c679fe8dcb064f267dd1fb9f650b0bce597bfc4b0d88`, 1144 files, 386155547 bytes.
- Operations manual SHA-256 `6c615147ac98e217585858ad17c2dfc56d86897ee6934ea03f2e58a1599d94bb`.
