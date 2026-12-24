# Black Rose (Bally, 1992) spatial blockers

Retained VPX SHA-256 `41f965d27c1615841d39f0b83922e09e37e2fe6bad54318fd6bf18b08c1b1a8e`; script `c860e49c2b8be296ce73a64b5e9715245e290b3c2a799f24640234534f799f25`; 1715-file extraction manifest `6bcef73e07d14a8452b900476d320e0c26fff5d81395166afb283e17c4956a94`; manual `63c80f33ae9570c6c9575b198f7b2d73634750f0395c7280782bf7e91437cc90`.

Bounds: `left=0 top=0 right=952 bottom=2162`. Every canonical coordinate is x/952.0 and y/2162.0 rounded to at most six places (factory-drawing measurements to three).

## Placement status

- `validated`: 121 devices
- `observed`: 12 devices
- `candidate`: 0 devices
- controlled `not_applicable` records: 73
- used devices with no placement record: 1

## Projection classes

- **switch:** Exact VPX collision object the retained script binds to the matrix switch (trigger, target, kicker, gate, bumper or slingshot wall), observed, and validated where the factory drawing's own callout agrees within the limit. The outhole and trough switches 15-18 and the subway switch 66 are located on photographed undersides. The Ramp Down switch 54 has no table object and is measured on the switch drawing; the cannon kicker switch 35 uses the cannon's CannonKicker kicker.
- **lamp:** Exact VPX Light centre for each lamp's playfield bulb, observed, validated where the lamp drawing's callout agrees; 11 and 86 place both of their bulbs. The sword lamps 14-17 are validated by their sockets on two photographed undersides, because the drawing numbers them in reverse. The backbox insert lamps 78 and 87 and the Credit button lamp 88 are controlled not-applicable records.
- **solenoid:** Named VPX mechanism anchor or visible effect object for each coil, and the script-driven bulb Light for each flasher with render doubles collapsed, observed, validated where the solenoid/flasher drawing's own callout agrees. Flipper windings are placed at the flipper's shaft, whose crank photographs of undersides locate. The cannon kicker (8) is placed at the middle of the board's cannon opening, the outhole kicker (2) at its callout's tip, and the ramp-lift coils (10, 11) at the front ends that fitted cameras give. The cannon motor (3) and the lockup coil (9) project onto the cannon disc and the first lockup kicker.
- **gi:** The board's own holes, matched to sockets and wire colours on three photographed undersides; the jet-bumper bulbs at the bumpers' centres; the cannon's bulbs where photographs show them on its ring at rest. Table lights without a bulb behind them are retired.

## Drawing callout check

A placement is validated when its own callout on the factory location drawing (each callout paired with at most one placement of its label, nearest first) lands within 0.07 normalized of it under two least-squares fits of that page: one on independently read controls (jet-bumper caps and flipper pivots, or another crisp mechanism feature where balloons hide a pivot), and one, measured leave-one-out, on the page's other callout reads, from which any read beyond the limit is dropped. Placements without such a read keep their table status. Placements measured on a drawing are never checked against it. It validates 114 of the 119 table placements it checks ([seed](../../../tools/seeds/bally/black-rose-1992-callouts.json)); the rest keep their observed status:

- `device.cannon-kicker.effect`: callout 8 on pdf-101, 0.072 normalized away.
- `switch.matrix-56.sensor`: callout 56 on pdf-100, 0.115 normalized away.
- `switch.matrix-61.sensor`: callout 61 on pdf-100, 0.140 normalized away.
- `switch.matrix-62.sensor`: callout 62 on pdf-100, 0.117 normalized away.
- `switch.matrix-72.sensor`: callout 72 on pdf-100, 0.183 normalized away.

## Photographed undersides

Photographs of three wired playfields are fitted to the table's playfield picture ([seed](../../../tools/seeds/bally/black-rose-1992-photo-register.json)). A position is used for a validated placement only if the controls of a page enclose it.

| Page | Controls | Largest leave-one-out error |
| --- | ---: | ---: |
| underside-101395-front | 18 | 0.0055 |
| underside-187738 | 29 | 0.0079 |
| underside-85965-front | 16 | 0.0034 |
| underside-85965-middle | 12 | 0.0042 |
| underside-85965-rear | 13 | 0.0057 |
| underside-85965-upper | 15 | 0.0045 |

| Position | x | y | Offset on each page that shows it (enclosed by its controls) |
| --- | ---: | ---: | --- |
| G.I. hole a3 | 0.780 | 0.043 | underside-85965-rear 0.0020 (yes), underside-187738 0.0044 (yes) |
| G.I. hole a4 | 0.831 | 0.043 | underside-85965-rear 0.0029 (yes), underside-187738 0.0042 (yes) |
| G.I. hole b1 | 0.292 | 0.105 | underside-85965-rear 0.0041 (yes), underside-187738 0.0018 (yes) |
| G.I. hole b2 | 0.321 | 0.095 | underside-187738 0.0034 (yes) |
| G.I. hole c1 | 0.955 | 0.118 | underside-85965-rear 0.0021 (yes), underside-187738 0.0037 (yes) |
| G.I. hole c2 | 0.961 | 0.155 | underside-85965-rear 0.0035 (yes), underside-187738 0.0025 (yes) |
| G.I. hole d1 | 0.662 | 0.268 | underside-85965-upper 0.0033 (yes), underside-187738 0.0038 (yes) |
| G.I. hole d2 | 0.648 | 0.285 | underside-85965-upper 0.0021 (yes) |
| G.I. hole d3 | 0.822 | 0.285 | underside-85965-rear 0.0047 (no) |
| G.I. hole d4 | 0.812 | 0.298 | underside-85965-rear 0.0010 (no), underside-85965-upper 0.0033 (yes), underside-187738 0.0031 (yes) |
| G.I. hole e1 | 0.278 | 0.405 | underside-85965-upper 0.0006 (no), underside-187738 0.0027 (yes) |
| G.I. hole e2 | 0.284 | 0.420 | underside-85965-upper 0.0008 (no), underside-187738 0.0029 (yes) |
| G.I. hole f1 | 0.935 | 0.370 | underside-85965-upper 0.0018 (yes), underside-85965-middle 0.0016 (no), underside-187738 0.0028 (yes) |
| G.I. hole f2 | 0.936 | 0.398 | underside-85965-upper 0.0022 (yes), underside-85965-middle 0.0020 (yes), underside-187738 0.0024 (yes) |
| G.I. hole g1 | 0.935 | 0.504 | underside-85965-upper 0.0015 (yes), underside-85965-middle 0.0028 (yes), underside-187738 0.0032 (yes), underside-101395-front 0.0051 (no) |
| G.I. hole g3 | 0.935 | 0.549 | underside-85965-upper 0.0004 (no), underside-85965-middle 0.0020 (yes), underside-187738 0.0047 (yes), underside-101395-front 0.0025 (yes) |
| G.I. hole h1 | 0.051 | 0.561 | underside-187738 0.0015 (yes), underside-101395-front 0.0074 (no) |
| G.I. hole h3 | 0.050 | 0.603 | underside-85965-middle 0.0062 (yes), underside-187738 0.0045 (yes), underside-101395-front 0.0095 (yes) |
| G.I. hole i1 | 0.867 | 0.614 | underside-187738 0.0034 (yes) |
| G.I. hole i2 | 0.867 | 0.639 | underside-187738 0.0063 (yes) |
| G.I. hole j1 | 0.164 | 0.708 | underside-85965-middle 0.0040 (no), underside-101395-front 0.0023 (yes) |
| G.I. hole j3 | 0.164 | 0.741 | underside-85965-middle 0.0014 (no), underside-85965-front 0.0049 (yes), underside-187738 0.0015 (yes), underside-101395-front 0.0058 (yes) |
| G.I. hole k1 | 0.742 | 0.708 | underside-85965-middle 0.0037 (yes), underside-85965-front 0.0044 (yes), underside-187738 0.0047 (yes), underside-101395-front 0.0038 (yes) |
| G.I. hole k3 | 0.741 | 0.740 | underside-85965-middle 0.0023 (yes), underside-85965-front 0.0028 (yes), underside-187738 0.0048 (yes), underside-101395-front 0.0034 (yes) |
| cannon ring socket, front left | 0.400 | 0.826 | underside-101395-front 0.0177 (yes) |
| cannon ring socket, front right | 0.507 | 0.825 | underside-101395-front 0.0059 (yes) |
| cannon ring socket, right barrel | 0.651 | 0.766 | underside-101395-front 0.0152 (yes) |
| cannon ring socket, right holder | 0.620 | 0.790 | underside-101395-front 0.0088 (yes) |
| center trough switch | 0.812 | 0.884 | underside-101395-front 0.0046 (yes) |
| left flipper shaft hole | 0.289 | 0.851 | underside-85965-front 0.0149 (yes), underside-101395-front 0.0152 (yes) |
| left trough switch | 0.755 | 0.900 | underside-101395-front 0.0001 (yes) |
| outhole switch wires | 0.548 | 0.952 | underside-101395-front 0.0068 (yes) |
| right flipper shaft hole | 0.623 | 0.851 | underside-85965-front 0.0055 (yes), underside-101395-front 0.0062 (yes) |
| right trough switch | 0.885 | 0.873 | underside-101395-front 0.0056 (yes) |
| subway bottom switch | 0.168 | 0.576 | underside-187738 0.0124 (yes), underside-101395-front 0.0094 (no) |
| sword lamp socket 1 | 0.823 | 0.363 | underside-85965-middle 0.0070 (no), underside-187738 0.0034 (yes), table light.l14 0.0032 |
| sword lamp socket 2 | 0.807 | 0.387 | underside-85965-middle 0.0050 (no), underside-187738 0.0018 (yes), table light.l15 0.0027 |
| sword lamp socket 3 | 0.789 | 0.409 | underside-85965-middle 0.0051 (no), underside-187738 0.0035 (yes), table light.l16 0.0027 |
| sword lamp socket 4 | 0.770 | 0.434 | underside-85965-middle 0.0029 (yes), underside-187738 0.0019 (yes), table light.L17 0.0070 |
| upper right flipper shaft hole | 0.858 | 0.452 | underside-85965-upper 0.0050 (yes), underside-187738 0.0077 (yes) |

## Ramp-lift coils

Cameras fitted to three of the photographs ([seed](../../../tools/seeds/bally/black-rose-1992-cameras.json)) give the front end of each coil; the trials show how far it moves.

| Trial | ramp down solenoid, front end | ramp up coil, front end |
| --- | --- | --- |
| all photographs | (0.248, 0.245) | (0.184, 0.215) |
| without underside-187738 | (0.247, 0.245) | (0.183, 0.215) |
| without underside-85965-rear | (0.241, 0.237) | (0.181, 0.208) |
| without underside-85965-upper | (0.262, 0.254) | (0.206, 0.230) |
| focal lengths times 0.94 | (0.249, 0.242) | (0.186, 0.213) |
| focal lengths times 1.06 | (0.247, 0.245) | (0.184, 0.216) |

Retired general-illumination emitters: `gi.string-1` 5, 7, 8, 11, 12, 13, 14, 15; `gi.string-2` 1, 2, 3, 4, 10, 11; `gi.string-3` 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 17, 18.

## Unresolved physical geometry

- The two Top Popper flashers (solenoid 25) sit on the back panel behind the Broadside popper. The drawing prints their balloons without leaders above the playfield's top edge and the table models them only as glow lights, so solenoid 25 has no placement. A photograph of the assembled rear panel with the popper and its two flasher sockets in view would settle it.
- Of the six bulbs on the cannon's ring, one (a bare barrel at the left) has no placement and one (left, in a holder) rests on a single photograph. The other four stay observed too: they hang below the board and turn with the cannon, which moves them by up to .018 between the photographs. Underside photographs of two machines with the cannon at its home position, one of them turned enough to show the left bulbs, would settle them.
- Six more general-illumination bulbs stay observed: gi.string-1.emitter.3 and .4 (holes a1, a2), whose sockets the ramp lift hides in every retained photograph, and gi.string-2.emitter.6 (hole d3), which one photograph shows outside its controls; and gi.string-2.emitter.8 and .13 and gi.string-3.emitter.20 (holes b2, i1, i2), whose places are confirmed but whose strings rest on the wires of one machine, for b2 and i2 by the wires of the socket beside them. An underside photograph of a second machine with the wires at these sockets in view would settle them.
- The ramp-lift coils (10, 11) hang far below the board. Leaving out one photograph moves them by up to .027, so they stay observed.
- The outhole kicker coil (2) and the Ramp Down switch (54) rest on the tip of one drawing leader each. A photograph of the apron area without the apron, and one of the ramp lift from the side, would settle them.
- Switches 56, 61, 62 and 72 keep the table's positions, which the switch drawing does not confirm within the limit. Photographs of the ramps with these switches in view would settle them.

## Promotion decision

partial: every used device except the Top Popper flashers has a placement or a controlled not-applicable record, but the devices listed above are not validated.
