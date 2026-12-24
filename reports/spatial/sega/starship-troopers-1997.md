# Starship Troopers (Sega, 1997) spatial review

Status: validated. The machine record is `author_ready` at `machines/author-ready/sega/starship-troopers-1997.json`.

The coordinates start from the retained table, SHA-256 `0d7020ac848dc66f12d5faf2a12961bde69a606d154511947755bd0ac9b4731a`, whose embedded script (SHA-256 `e97088ef82faf82205fbb080dac0f8489370ec03364cedc7d5b3f26bd5b03c3a`) binds its objects to addresses. Bounds are `left=0 top=0 right=952 bottom=2133.17`; a table coordinate is x/952 and y/2133.17, rounded to at most six places. Every placement is then checked against the machine.

## Evidence decisions

- A table coordinate stays when a measurement lies within 0.02 of it or its printed number confirms it; otherwise the measured position is recorded.
- The manual's bottom view and location drawings count as one source. A part measured on one of them needs the bare board, a photograph or a table object as its check.
- 12 placements moved away from the table: `device.q2-auto-launch.effect` (0.1165), `lamp.34-warrior-bug.emitter` (0.0745), `switch.10-under-trough-bug-hole.sensor` (0.0436), `switch.12-4-ball-trough-1-left.sensor` (0.2014), `switch.13-4-ball-trough-2.sensor` (0.1331), `switch.14-4-ball-trough-3.sensor` (0.0685), `switch.16-shooter-lane.sensor` (0.0289), `switch.33-stepper-motor-rear.sensor` (0.0659), `switch.34-stepper-motor-front.sensor` (0.0644), `switch.35-warrior-bug-target.sensor` (0.0579), `switch.38-brain-bug-hit.sensor` (0.0516), `switch.9-under-trough-skill-shot.sensor` (0.0334).
- The table has no object for the brain bug, ramp and pop flashers (Q23, Q30, Q31, Q32), for two of F5's four bulbs and for five G.I. sockets; those 19 placements are measured.
- One photograph shows switch 9. The bulb socket of G.I. 29, partly hidden by wiring, is the control that encloses it at the rear; the photograph finds the switch 0.0126 from the drawn position. The table's trigger `sw9`, 0.0334 away, stands at the top exit hole above and not at the switch, so it settles nothing.
- The two bulbs behind the upright plastic at the warrior bug (F5's fourth bulb and lamp 34) are clear on one photograph only. Their height is taken from the plastic's upper edge, which two photographs give, and their printed numbers confirm them.
- The domes at the rear and the right lie up to 0.04 from the table's on the photographs, always towards the middle of the board, so the two light reflectors and the two bulbs behind the plastic are uncertain by about that much.

## Photo register

| Page | Picture | Controls | Largest residual | Largest leave-one-out error |
| --- | --- | --- | --- | --- |
| board | the retained table's playfield picture (pf_off.png): a photographed production playfield, straightened to the table's bounds, with its inserts, lane slots, socket holes, posts and bushings | 0 | frame | frame |
| bottom | manual PDF page 105: the playfield bottom view with its lamp sockets, switches and coils | 60 | 0.0131 | 0.0141 |
| dr5 | manual PDF page 7: the switch location drawing (DR. 5, left half) | 21 | 0.0129 | 0.027 |
| dr7 | manual PDF page 9: the flash lamp location drawing (DR. 7, right half) | 37 | 0.0115 | 0.013 |
| under-front | Pinside photograph of the front half of an underside | 24 | 0.006 | 0.0073 |
| under-full | Pinside market advertisement 223155, picture 13: the whole underside of another machine, lit | 33 | 0.0176 | 0.0225 |
| dr7c | manual PDF page 9: the coil location drawing (DR. 7, left half) | 41 | 0.0315 | 0.0388 |

Two pictures must agree within 0.035.

## Location drawings

| Drawing | Controls | Largest leave-one-out control error | Callouts that agree |
| --- | --- | --- | --- |
| manual PDF page 7: the lamp location drawing (DR. 5, right half) | 6 | 0.0077 | 80 |
| manual PDF page 7: the switch location drawing (DR. 5, left half) | 19 | 0.0062 | 39 |
| manual PDF page 9: the coil location drawing (DR. 7, left half) | 48 | 0.0215 | 15 |
| manual PDF page 9: the flash lamp location drawing (DR. 7, right half) | 36 | 0.0073 | 19 |

A number must stand within 0.07 of its placement. Placements that no number checks:

- `device.q14-mini-flipper.effect`, `device.q15-left-flipper.effect`, `device.q16-right-flipper.effect`: The printed number stands on the coil, 0.03 to 0.09 from the pivot at which a flipper is recorded; the pivot is measured instead.
- `device.q2-auto-launch.effect`, `device.q23-brain-bug-flashers-x2.emitter.1`, `device.q23-brain-bug-flashers-x2.emitter.2`, `device.q29-f5-multiball-flashers-x4.emitter.3`, `device.q30-f6-left-ramp-flashers-x4.emitter.1`, `device.q30-f6-left-ramp-flashers-x4.emitter.2`, `device.q30-f6-left-ramp-flashers-x4.emitter.3`, `device.q30-f6-left-ramp-flashers-x4.emitter.4`, `device.q31-f7-right-ramp-flashers-x4.emitter.1`, `device.q31-f7-right-ramp-flashers-x4.emitter.2`, `device.q31-f7-right-ramp-flashers-x4.emitter.3`, `device.q31-f7-right-ramp-flashers-x4.emitter.4`, `device.q32-f8-pop-flashers-x2.emitter.1`, `device.q32-f8-pop-flashers-x2.emitter.2`, `switch.10-under-trough-bug-hole.sensor`, `switch.12-4-ball-trough-1-left.sensor`, `switch.13-4-ball-trough-2.sensor`, `switch.14-4-ball-trough-3.sensor`, `switch.16-shooter-lane.sensor`, `switch.9-under-trough-skill-shot.sensor`: Measured on one of the manual's drawings, which cannot confirm it; the bare board, an underside photograph or the table does.
- `switch.37-brain-bug-up.sensor`, `switch.38-brain-bug-hit.sensor`, `switch.39-brain-bug-up.sensor`: The three numbers stand on the Brain Bug Assembly around its middle, 0.06 to 0.1 from it; the assembly is confirmed by the number of its coil.
- `switch.81-right-flipper-end-of-stroke.sensor`, `switch.83-left-flipper-end-of-stroke.sensor`: DR. 5 draws no number for the end-of-stroke switches; the flipper's pivot is measured instead.

## Photographs taken at an angle

| View | Picture | Controls | RMS error in pixels |
| --- | --- | --- | --- |
| topic-flashers-00 | Pinside flasher topic, picture 1: the whole playfield from the front, lit | 36 | 4.0 |
| ad-211664-07 | Pinside advertisement 211664, picture 8: the left half of the upper playfield, seen from the right | 30 | 9.6 |
| ad-223155-10 | Pinside advertisement 223155, picture 11: the upper playfield from the front | 22 | 5.3 |
| ad-223155-11 | Pinside advertisement 223155, picture 12: the rear of the playfield from the front | 13 | 8.0 |

| Part | x | y | Height | Photographs | Offset from the table |
| --- | --- | --- | --- | --- | --- |
| bumper-left | 0.507 | 0.165 | 59 | 3 | 0.007 |
| bumper-right | 0.748 | 0.186 | 55 | 2 | 0.012 |
| bumper-bottom | 0.596 | 0.241 | -15 | 2 | 0.024 |
| dome-SL-yellow | 0.104 | 0.497 | 176 | 2 | 0.006 |
| dome-SL-green | 0.111 | 0.463 | 173 | 2 | 0.004 |
| dome-SR-yellow | 0.849 | 0.513 | 253 | 2 | 0.037 |
| dome-SR-green | 0.855 | 0.482 | 259 | 2 | 0.037 |
| dome-SR-blue | 0.875 | 0.541 | 235 | 2 | 0.029 |
| dome-BR-red | 0.586 | 0.063 | 271 | 2 | 0.04 |
| dome-BR-yellow | 0.704 | 0.084 | 252 | 2 | 0.025 |
| dome-BR-green | 0.649 | 0.073 | 266 | 2 | 0.037 |
| dome-BR-blue | 0.747 | 0.108 | 249 | 2 | 0.018 |
| dome-BL-yellow | 0.125 | 0.062 | 245 | 2 | 0.027 |
| dome-BL-blue | 0.09 | 0.085 | 230 | 2 | 0.016 |
| bug-bulb-left | 0.262 | 0.184 | 113 | 2 | 0.007 |
| bug-bulb-right | 0.352 | 0.174 | 99 | 2 | 0.012 |
| nuke-right | 0.83 | 0.132 | 327 | 2 | 0.032 |
| nuke-left | 0.122 | 0.141 | 205 | 3 | 0.032 |
| bug-pin-left | 0.271 | 0.291 | 160 | 2 | not in the table |
| bug-pin-right | 0.4 | 0.283 | 156 | 2 | not in the table |
| bug-pin-rear-left | 0.225 | 0.114 | 117 | 2 | not in the table |
| bug-pin-rear-right | 0.358 | 0.105 | 111 | 2 | not in the table |
| bug-target | 0.333 | 0.26 | 33 | 2 | not in the table |
| plastic-corner | 0.216 | 0.108 | 285 | 2 | not in the table |
| plastic-pear-bulb | 0.305 | 0.095 | 285 | 1 | not in the table |
| plastic-tube-bulb | 0.324 | 0.079 | 285 | 1 | not in the table |
| reflector-left | 0.111 | 0.388 | 104 | 2 | not in the table |
| reflector-right | 0.862 | 0.449 | 193 | 2 | not in the table |

Parts that did not agree and are not used:

- The red dome at the rear left lies 0.055 from the table's on two photographs, more than the limit; its reader marks the read as estimated. The other domes of the rear lie up to 0.04 in front of the table's, so parts near the rear edge are uncertain by about that much from front to back.
- With the third photograph of the bug track (ad-223155-11) the front ends of the support pins disagree by 31 and 30 pixels, more than the limit, and move by up to 0.007; the two photographs taken from further away are used.

## Projections

- **Flippers.** The three flipper coils and the two end-of-stroke contacts are recorded at the pivot of their flipper. DR. 7 prints 14, 15 and 16 on the coils, 0.03 to 0.09 from the pivots.
- **Brain bug.** The coil Q7 and the switches 37, 38 and 39 are recorded at the middle of the Brain Bug Assembly. The three switches sit on that assembly, up to 0.1 from its middle by their numbers on DR. 5.
- **Warrior bug motor.** The four stepper phases are one motor, recorded on the rear wall of the bug's track where the assembly drawing mounts it; DR. 7 prints their numbers along the track.
- **Warrior bug target.** The target 35 rides the bug; it is recorded with the carriage at the front end of its travel, as DR. 5 draws it.
- **Trough switches.** 12, 13 and 14 sit inside the trough. They are recorded at the middle of the numbers that DR. 5 prints on the trough, which photographs show at the switches' screws within 0.03.
- **Inserts.** A lamp under the playfield is recorded at the insert it lights, which the table models; its number stands within 0.05 of that point on DR. 5.
- **Displays.** Each segment of the four LED displays is recorded at its own centre; DR. 5 prints one number range per display, which confirms the display.

## Counts

- Placements: 214 (validated 214)
- Located input addresses: 50
- Located output bindings: 108
- Outputs with an omitted spatial key: 0
- Inputs with a controlled `cabinet_or_service` record: 16
- Inputs with a controlled `dip_switch` record: 8
- Inputs with a controlled `unused` record: 10
- Outputs with a controlled `cabinet_or_service` record: 2
- Outputs with a controlled `unused` record: 3
- Outputs with a controlled `virtual` record: 18

## Retained evidence

- Table extraction: 1294 files, manifest SHA-256 `8b75f4b4810f47bfdfc06598e46e89a7a6891494808e7a23a9bbc74e73739cde`.
- Manual SHA-256 `0b773570c3ddaa38f6d63f7a590d4a8986f34facf70064cf3446cfc44ae22d09`; committed excerpts under `evidence/excerpts/sega.starship-troopers.1997/`.
- `external:pinmame-review-artifacts/starship-troopers-1997/photographs/`, manifest SHA-256 `f75e8cbb4a2a0663ec6728725e02566c5a21aabebfb905879540b9b01601bf1c`.
- `external:pinmame-review-artifacts/starship-troopers-1997/placement-reads/`, manifest SHA-256 `3037d283845b0527c2eac4a9d3f8d6d43d6754abe4d4fca849a4e74c0e4a2db6`.
