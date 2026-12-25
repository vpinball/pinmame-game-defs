# Cactus Canyon (Bally, 1998) spatial review

Status: partial. Every fitted device on the playfield has a place except the seven bulbs behind the back panel. 15 of 184 placements rest on a single weak source and stay `observed`.

The geometry source is the retained known-working `Cactus Canyon (Bally 1998) VPW 1.0.2.vpx` at SHA-256 `2e93faec289ce517a30f7285187d9eedca4652417ea2744e381c04a2e94e371b`, with the embedded script at SHA-256 `7b07f1492c5db71dd7acc33c8c5875cfbbe7a799092722b2372784149cd06313`. Playfield bounds are `left=0 top=0 right=952 bottom=2162`; a table coordinate is x/952 and y/2162 with at most six decimals, a measured one has three.

## How the places were checked

- **Bare board.** A flat scan of a bare original playfield is the frame. Its edges are the table's bounds. 19 insert lamps of the table lie within 0.0091 of the scan's inserts.
- **Undersides.** Three photographs of wired undersides, from three machines, are fitted to the scan over inserts, holes and edge screws. They show which holes carry a lamp socket, a leaf switch or a reed switch. Every measured point lies inside its controls in both directions and was checked on another photograph within 0.02.
- **Photographs from above.** Cameras fitted on the printed artwork, together with the three undersides, locate parts above and below the wood.
- **Location drawings.** Printed 2-37 and 2-40 confirm 69 placements within 0.07. The two pages are one manual and do not confirm each other.

| Photograph | Controls | Largest residual | Largest leave-one-out |
| --- | ---: | ---: | ---: |
| underside-113701 | 19 | 0.0093 | 0.0173 |
| underside-146093 | 29 | 0.0075 | 0.0079 |
| underside-198580 | 28 | 0.0076 | 0.0154 |

| Part located by cameras | x | y | Height | Photographs | Offset from the placement | Farthest from its place | With the readers' own points |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| auto plunger coil lug | 0.947 | 0.849 | -205 | 3 | 0.0 | 0.05 | 0.049 |
| back left dome | 0.115 | 0.163 | 193 | 5 | 0.006 | 0.008 | 0.007 |
| back right dome | 0.937 | 0.055 | 273 | 4 | 0.024 | 0.031 | 0.03 |
| middle right dome | 0.942 | 0.368 | 281 | 3 | 0.012 | 0.013 | 0.012 |
| mine motor | 0.118 | 0.329 | -257 | 3 | 0.0 | 0.075 | 0.072 |
| mine opto board | 0.246 | 0.337 | -299 | 3 | 0.0 | 0.067 | 0.064 |
| saloon flasher neck | 0.797 | 0.217 | 218 | 4 | 0.004 | 0.007 | 0.006 |
| switch 65 | 0.855 | 0.124 | 177 | 4 | 0.013 | 0.017 | 0.015 |
| switch 67 | 0.844 | 0.482 | 163 | 5 | 0.0 | 0.003 | 0.001 |
| switch 68 | 0.859 | 0.518 | 127 | 5 | 0.022 | 0.025 | 0.024 |
| switch 83 | 0.056 | 0.616 | 110 | 3 | 0.011 | 0.013 | 0.013 |
| switch 84 | 0.833 | 0.043 | 236 | 5 | 0.016 | 0.041 | 0.021 |
| train encoder board | 0.069 | 0.533 | 179 | 5 | 0.0 | 0.003 | 0.002 |
| train gear motor | 0.786 | 0.231 | 179 | 4 | 0.0 | 0.003 | 0.002 |
| train home switch | 0.881 | 0.308 | 150 | 3 | 0.0 | 0.003 | 0.002 |

A place that the cameras gave has no offset of its own: it is the placement. Heights are in table units above the wood.

The last two columns say how far a part can lie from its recorded place, which is the table's or the drawing's where the camera seed names one. Both try every lens. The first moves all reads the worst way at once, by the largest difference between two readers, or by one pixel where the part was read once; the second takes the readers' own points in every mixture, so a part that was read once only feels the lenses. The limit is 0.03; a place that comes from the photographs and can be farther off stays `observed`. `back right dome` and `switch 84` can be farther off as well: the photographs alone do not settle them, and they keep the table's places, which the drawings' callouts confirm.

The focal lengths tried, in lengths of each photograph's long side: `A` 0.786 to 0.813; `B` 0.78 to 0.806; `C` 0.786 to 0.81; `D` 0.836 to 0.869; `E` 0.845 to 0.867; `F` 0.841 to 0.874; `G` 0.797 to 0.818; `H` 0.748 to 0.762; `L` 0.803 to 0.832; `M` 0.788 to 0.809; `O` 0.8 to 0.822; `P` 0.851 to 0.869; `Q` 0.738 to 0.771; `U1` 0.693 to 0.925; `U2` 0.737 to 1.02; `U3` 0.5 to 1.05. A range ends where the residual of the controls has grown by 10 %, but for the short end of `U3`: there the controls allow every ordinary lens on that side and the range ends at 0.5 or 3.0.

## Decisions

- The flipper buttons 112 and 114 are cabinet buttons and have no playfield place; the end-of-stroke contacts 111 and 113 sit inside the flipper assemblies; 115-118 are not fitted.
- G.I. strings 1 and 2 follow the wires at the sockets, not the table: string 1 (white-brown) is the right half and string 2 (white-orange) the left. Two table lights under the apron stand for no bulb and were dropped, and a socket the table lacks was added at (0.955, 0.476).
- Lamp 23 has two bulbs on one board, and switches 15, 51, 52 and 55 have two contacts each.
- The train's motor, home switch and encoder board and, less precisely, the auto plunger's coil sit where photographs show them. The table has only the moving train and a launcher object under the apron.
- Switch 15 is a pair of reed switches in front of the mine; the table's wall in the mouth is 0.05 away.
- Flasher emitters use the bulb's own table object: the smallest-radius bulb Light of the script-bound collection, the base of the three domes (25, 27, 28), or for 26 the spotlight SpotP at the end of the printed 2-37 leader. The second bulb of 24, 26, 27 and 28 sits on the backbox insert panel.
- Solenoids 41 and 42 are PinMAME's mirror of the train motor lines 37 and 38 and have a `virtual` record.

## Placements that stay observed

- `device.auto-plunger.effect`
- `device.front-left-flasher.emitter`
- `device.front-right-flasher.emitter`
- `device.mine-flasher.emitter`
- `device.mine-motor.effect`
- `gi.string-3.emitter.11`
- `gi.string-3.emitter.3`
- `gi.string-3.emitter.5`
- `gi.string-3.emitter.8`
- `gi.string-3.emitter.9`
- `lamp.matrix-17.emitter`
- `lamp.matrix-18.emitter`
- `switch.matrix-55.sensor.2`
- `switch.matrix-77.sensor`
- `switch.matrix-78.sensor`

## Not checked against the location drawings

- `device.beacon-flasher.emitter`: The drawing prints no callout 24; three undersides show its lamp holder.
- `device.front-left-flasher.emitter`: The drawing prints no callout 19.
- `device.front-right-flasher.emitter`: The drawing prints no callout 20.
- `device.mine-flasher.emitter`: The drawing prints no callout 18.
- `device.mine-motor.effect`: The leader ends on the mine's popper assembly, not on the motor; the page draws the motor as a dashed box around (0.135, 0.316).
- `device.right-slingshot.effect`: The drawing prints no callout 11; the slingshot lies between its two leaf switches, whose slots a bare board and two undersides show.
- `device.train-forward.effect`: The leader ends on the right end of the train's rail, 0.14 from the motor that four photographs show.
- `device.train-reverse.effect`: The leader ends on the right end of the train's rail, 0.14 from the motor that four photographs show.
- `switch.matrix-15.sensor`: The drawing prints no callout 15.
- `switch.matrix-15.sensor.2`: The drawing prints no callout 15.
- `switch.matrix-51.sensor.2`: One callout 51 is printed, and it marks the rear one of the two leaf switches.
- `switch.matrix-52.sensor.2`: One callout 52 is printed, and it marks the rear one of the two leaf switches.
- `switch.matrix-55.sensor.2`: One callout 55 is printed, and it marks the slingshot assembly near the other leaf switch.
- `switch.matrix-71.sensor`: Printed beside 72 with one leader to the rail's right end. The assembly drawing and photographs of four machines show the encoder board at the rail's other end.
- `switch.matrix-73.sensor`: The leader crosses the saloon's gate and was read at the post behind it, 0.08 right of the gate.
- `switch.matrix-77.sensor`: The leader ends in the mine's mouth, 0.12 from the opto board on the motor's bracket.
- `switch.matrix-78.sensor`: The leader ends in the mine's mouth, 0.12 from the opto board on the motor's bracket.

## Open items

- Flashers 19 and 20 sit inside the two guns on the bottom arch, and flasher 18 on the back of the mine door. No photograph shows any of the three bulbs, and the manual's location drawing has no callout for them. Resolution path: pictures of the bottom arch from below or with a gun opened, and of the mine door from behind, on a machine whose printed artwork is in view.
- Seven bulbs behind the back panel (A-22301, sockets A-17826) have no known place, and their string is unknown. The panel's two bonus X lamps 17 and 18 rest on the table alone. Resolution path: a picture of the back of the back panel with its sockets and wires, and pictures of the panel's front from two sides on one machine.
- Three rear bulb holes (6, 13 and 14) show no socket on any underside, and the two round jet bumpers' bulbs show no wires; string 3 follows the table for these five. Resolution path: a picture of the rear underside with the harness and the gate coils moved aside, or a film of the ROM's General Illumination test, which lights one string after the other.
- The mine motor and its opto board (switches 77 and 78) hang far below the wood and were measured on undersides that look in nearly the same direction. Resolution path: a picture of the mine mechanism from the side, or from below at a clearly different angle.
- The auto plunger's coil hangs below the wood too and was measured on the same undersides. The solenoid drawing (printed 2-37) ends leader 01 in the open shooter lane and does not draw the coil. Resolution path: a picture of the lower right underside from a clearly different angle.
- The bottom jet bumper's second leaf switch is hidden behind its coil; only the bare board's hole places it. Resolution path: a picture of that assembly from the other side.

## Counts

- Placements: 184
- Located input addresses: 48
- Located output bindings: 97
- Inputs with a controlled `cabinet_or_service` record: 14
- Inputs with a controlled `constant` record: 1
- Inputs with a controlled `dip_switch` record: 8
- Inputs with a controlled `internal_nonvisual` record: 2
- Inputs with a controlled `unused` record: 15
- Outputs with a controlled `cabinet_or_service` record: 3
- Outputs with a controlled `unused` record: 7
- Outputs with a controlled `virtual` record: 26

## Promotion decision

The record is `partial` and lacks `spatial_placement` alone, for the open items above.

## Retained evidence

- Extraction manifest `external:pinmame-vpx-sources/bally/cactus-canyon-1998/extracted-vpxtool.manifest.json`, SHA-256 `a0f7c251d961e72d588951496cbafd73ff9836475c5bc006cc44e63906aaa8bb`, 1268 files, 139765398 bytes.
- Bare-board scan, photographs and drawing renders: `external:pinmame-review-artifacts/cactus-canyon-1998/bare-board-and-photographs`, manifest SHA-256 `a3b22869d6f200689428ea30f8927a86907aac7053e2010f181ce784e3ee9afb`.
- Transcription of the printed tables, SHA-256 `68119b41c5bc5cada849c64ea0fc105262394eaaa71f0f5704f4c43b1efe2904`.
- Geometry dump of the table objects used, SHA-256 `2f4ae8806e56d6ab75b82d24481efaf28f8bb18e601981e029c2adc9837af8aa`.
