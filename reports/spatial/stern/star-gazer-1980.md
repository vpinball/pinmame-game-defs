# Star Gazer (Stern 1980) spatial audit

Coverage: **author_ready**.

Placements: 136 validated. Cabinet, back-box, option-switch and unused devices carry controlled `not_applicable` records (21 cabinet_or_service, 32 dip_switch, 10 unused).

## Photographs

The table's playfield picture is a flat scan of a bare board with its inserts, slots and holes cut out, drawn edge to edge, so its pixels are table coordinates. Each photograph is fitted to it with a homography. No check may miss by more than 0.0125, and a fit leaves out every control within 0.02 of the position it checks. Controls must surround a position where it is measured and in one photograph that checks it, or two photographs of different boards must agree on it outside their controls. [Method and reads](../../../evidence/excerpts/stern.star-gazer.1980/photo-register.md)

| Page | Source | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `board-scan` | `vpx-table.star-gazer.v2-0-0` | the frame itself | - | - |
| `harness-front-underside` | `photo.star-gazer.harness-maker-front` | 47 | 0.005 | 0.0071 |
| `harness-rear-underside` | `photo.star-gazer.harness-maker-rear` | 55 | 0.0084 | 0.0122 |
| `original-front-top` | `photo.star-gazer.original-board-front` | 30 | 0.0066 | 0.0076 |
| `original-rear-top` | `photo.star-gazer.original-board-rear` | 34 | 0.005 | 0.0085 |
| `sockets-underside` | `photo.star-gazer.rebuild-underside` | 62 | 0.0064 | 0.007 |

The largest offset of any check is 0.0098.

These positions lie outside the controls of their photographs. Two different boards agree on each:

- `gi.left-bank-front`: the two photographs differ by 0.0007 (harness-front-underside: 0.0311 beyond its controls, 4 controls held out over 0.1202, worst error 0.0056; sockets-underside: 0.0257 beyond its controls, 2 controls held out over 0.0808, worst error 0.0028).
- `gi.left-bank-rear`: the two photographs differ by 0.0027 (harness-front-underside: 0.0395 beyond its controls, 2 controls held out over 0.1202, worst error 0.0066; sockets-underside: 0.0308 beyond its controls, 2 controls held out over 0.0808, worst error 0.0028).
- `gi.left-rear-lower`: the two photographs differ by 0.0027 (harness-rear-underside: 0 beyond its controls, largest leave-one-out error 0.0122; original-rear-top: 0.0222 beyond its controls, 2 controls held out over 0.0705, worst error 0.004).
- `gi.left-rear-upper`: the two photographs differ by 0.0029 (harness-rear-underside: 0.0185 beyond its controls, 2 controls held out over 0.0632, worst error 0.006; original-rear-top: 0.0296 beyond its controls, 2 controls held out over 0.0705, worst error 0.004).
- `gi.left-spinner`: the two photographs differ by 0.0053 (harness-rear-underside: 0.0019 beyond its controls, 2 controls held out over 0.0632, worst error 0.006; original-rear-top: 0.0401 beyond its controls, 2 controls held out over 0.1153, worst error 0.0086).
- `gi.left-wall`: the two photographs differ by 0.0083 (harness-front-underside: 0.0284 beyond its controls, 3 controls held out over 0.0599, worst error 0.006; sockets-underside: 0.0305 beyond its controls, 2 controls held out over 0.0808, worst error 0.0028).
- `gi.rear-left-corner`: the two photographs differ by 0.0001 (harness-rear-underside: 0.0338 beyond its controls, 2 controls held out over 0.0686, worst error 0.0067; original-rear-top: 0.0338 beyond its controls, 2 controls held out over 0.0686, worst error 0.0047).
- `gi.rear-right`: the two photographs differ by 0.0046 (harness-rear-underside: 0.0007 beyond its controls, 2 controls held out over 0.1425, worst error 0.0123; original-rear-top: 0.0007 beyond its controls, 2 controls held out over 0.1425, worst error 0.0087).
- `lamp.62`: the two photographs differ by 0.0026 (harness-front-underside: 0.01 beyond its controls, 2 controls held out over 0.0598, worst error 0.006; sockets-underside: 0.0749 beyond its controls, 8 controls held out over 0.2073, worst error 0.0078).

## Factory drawings

35 of 42 checked placements lie within 0.07 of their own number on the manual's switch and solenoid drawings. The drawing puts these numbers farther away, and the photographs decide them: `device.left-drop-bank-reset.effect`, `device.left-flipper.effect`, `device.left-slingshot.effect`, `device.outhole-kicker.effect`, `device.right-drop-bank-reset.effect`, `device.right-flipper.effect`, `switch.outhole.sensor`.

## General illumination

| Playfield bulb | x | y |
| --- | ---: | ---: |
| `gi.left-bank-front` | 0.041 | 0.514 |
| `gi.left-bank-rear` | 0.041 | 0.475 |
| `gi.left-rear-lower` | 0.069 | 0.175 |
| `gi.left-rear-upper` | 0.049 | 0.118 |
| `gi.left-slingshot-front` | 0.169 | 0.792 |
| `gi.left-slingshot-middle` | 0.126 | 0.732 |
| `gi.left-slingshot-rear` | 0.103 | 0.684 |
| `gi.left-spinner` | 0.065 | 0.241 |
| `gi.left-wall` | 0.035 | 0.576 |
| `gi.rear-center` | 0.386 | 0.023 |
| `gi.rear-left-corner` | 0.063 | 0.034 |
| `gi.rear-right` | 0.858 | 0.026 |
| `gi.right-bank-front` | 0.731 | 0.357 |
| `gi.right-bank-rear` | 0.731 | 0.319 |
| `gi.right-below-pisces` | 0.809 | 0.263 |
| `gi.right-below-taurus` | 0.865 | 0.578 |
| `gi.right-rear-corner` | 0.923 | 0.059 |
| `gi.right-slingshot-front` | 0.734 | 0.795 |
| `gi.right-slingshot-middle` | 0.77 | 0.734 |
| `gi.right-slingshot-rear` | 0.796 | 0.686 |
| `gi.aquarius-target` | 0.816 | 0.228 |
| `gi.aries-target` | 0.849 | 0.474 |
| `gi.libra-target` | 0.676 | 0.065 |
| `gi.scorpio-target` | 0.769 | 0.09 |
| `gi.taurus-target` | 0.848 | 0.528 |
| `gi.center-bumper` | 0.450589 | 0.280353 |
| `gi.left-bumper` | 0.241074 | 0.116927 |
| `gi.right-bumper` | 0.653977 | 0.17139 |
| `gi.left-star-roll-over` | 0.222838 | 0.768637 |
| `gi.right-star-roll-over` | 0.679101 | 0.768511 |

Every lamp-sized drilled hole of the scan is used:

- (0.386, 0.023): `gi.rear-center`.
- (0.858, 0.026): `gi.rear-right`.
- (0.063, 0.034): `gi.rear-left-corner`.
- (0.923, 0.059): `gi.right-rear-corner`.
- (0.049, 0.118): `gi.left-rear-upper`.
- (0.069, 0.175): `gi.left-rear-lower`.
- (0.1, 0.218): hole of the center spinner's leaf switch.
- (0.065, 0.241): `gi.left-spinner`.
- (0.809, 0.263): `gi.right-below-pisces`.
- (0.731, 0.319): `gi.right-bank-rear`.
- (0.132, 0.335): hole of the left spinner's leaf switch.
- (0.731, 0.357): `gi.right-bank-front`.
- (0.738, 0.398): hole of the right spinner's leaf switch.
- (0.041, 0.475): `gi.left-bank-rear`.
- (0.041, 0.514): `gi.left-bank-front`.
- (0.035, 0.576): `gi.left-wall`.
- (0.865, 0.578): `gi.right-below-taurus`.
- (0.123, 0.662): `slingshot.left-rear-contact`.
- (0.767, 0.671): `slingshot.right-rear-contact`.
- (0.103, 0.684): `gi.left-slingshot-rear`.
- (0.796, 0.686): `gi.right-slingshot-rear`.
- (0.173, 0.703): `slingshot.left-front-contact`.
- (0.716, 0.712): `slingshot.right-front-contact`.
- (0.126, 0.732): `gi.left-slingshot-middle`.
- (0.77, 0.734): `gi.right-slingshot-middle`.
- (0.745, 0.788): front socket hole of the right slingshot, drawn too far to the right; the position is measured on a photograph instead.
- (0.169, 0.792): `gi.left-slingshot-front`.
- (0.276, 0.834): `flipper.left`.
- (0.623, 0.834): `flipper.right`.

## Projections

- `device.upper-left-drop-bank-reset`, `device.right-drop-bank-reset`, `device.left-drop-bank-reset`: hidden assembly projected onto the bank's middle drop target (sw26, sw29, sw23).
- `device.left-slingshot`, `device.right-slingshot`: hidden coil placed at the slot its arm works through.
- `switch.left-slingshot`, `switch.right-slingshot`: two parallel contacts on one address, one placement per contact at the hole its blade comes through.
- `switch.outhole`, `device.outhole-kicker`: placed on the table's Drain kicker, the outhole slot, not on the BallRelease kicker the script binds switch 33 to.
- `switch.left-flipper-end-of-stroke`, `switch.right-flipper-end-of-stroke`: contact of the flipper assembly, placed at the flipper pivot.
- `lamp.shoot-again`: one SCR drives a playfield insert and a backglass lamp; only the playfield bulb is placed.
- `lamp.left-3-from-top-star-roll-over`, `lamp.left-right-b-4-star-roll-over`: one lamp number lights a bulb at each star roll-over; both are placements.
- `gi.playfield`: bulbs in the bumper bodies are placed at the bumper centres, bulbs behind stand-up targets at the target openings they shine through.
