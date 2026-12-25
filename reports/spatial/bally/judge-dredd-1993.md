# Judge Dredd (Bally, 1993) spatial review

Status: partial. The physical machine record lives at `machines/partial/bally/judge-dredd-1993.json`, and every address has a placement or a controlled `not_applicable` record. Most placements are objects of the retained table. The trough, the crane magnet, lamp 83, flashers 21, 22 and 24, general-illumination string 5 and one bulb of string 2 come from other evidence, which the sections on the photographs give.

The matching source is the retained known-working `Judge Dredd (Bally 1993) VPW v1.1.vpx` at SHA-256 `61f6844d947cc788f81a9ed91e108bd800bd3172abd125ad2ecfb51f6d55be06`. The retained `vpxtool git:v0.33.3` extraction produced the embedded script at SHA-256 `817427aed72dc68a5e96a6a50614e8ab822d9d6d98c6033757ef245eda5b6d32`; that embedded stream is the runtime and causality authority. Exact playfield bounds are `left=0 top=0 right=1093 bottom=2162` — this is a wide-body Superpin, so every canonical coordinate is x/1093 and y/2162, rounded to at most six fractional places, and the 952 divisor that standard-width WPC games use would stretch every x by about 15 percent.

## Evidence decisions

- The embedded VPW script is the runtime address and causality authority; the Bally operations manual is the physical inventory, quantity, polarity and wiring authority; pinned PinMAME owns controller topology; the retained table supplies geometry.
- The retained manual PDF carries an Adobe Paper Capture OCR layer, but its output for every multi-column table in Sections 2 and 3 is scrambled. Every printed table used here was read from 300-600 dpi renders and transcribed by hand into `evidence/excerpts/bally.judge-dredd.1993/`.
- Which switch-matrix cells carry the "Opto, Typically Closed" halftone was settled by a mechanical connected-component sweep of all 64 cells at 600 dpi, not by eye, and the result was cross-checked against the switch-locations parts list's independent LED/phototransistor disclosure. The two agree cell for cell.
- Lamp bindings come from the retained script's `Lampz.MassAssign` table, which assigns the primary `L<nn>` Light plus co-located glow and flare doubles per address. Only the primary object supplies a coordinate. Addresses 38, 87 and 88 have no assignment at all, matching the manual, which prints them as cabinet button lamps with a blank bulb number.
- Lamp 61 is printed `Extra Ball (2)` and drawn twice in the manual's location diagram; the retained table models it as two Lights far apart on the playfield, so it takes two placements. Lamp 83 is also printed with a quantity of two. Its single retained Light is the midpoint of the two printed positions and is not used; the two sockets are measured on undersides.
- General-illumination strings 1 to 4 keep the table's grouping. Every one of its emitters lies on a bulb opening of the board, no other table contradicts it, and the wires that photographs of undersides show at the sockets are those of the string (`evidence/excerpts/bally.judge-dredd.1993/undersides.md`). The wires of emitter 4 of string 1 are hidden behind the harness.
- Flasher placements match the manual's own playfield bulb counts address by address: one each for 17-20, two each for 21, 22, 24, 25 and 27, one each for 23 and 26, and none for 28, which the printed table gives blank Playfield columns and three backbox bulbs.
- Several switches have no dedicated playfield object because the retained script and pinned PinMAME both derive their public state from a mechanism's own continuous position (the globe rotation counter, the crane arm counter) or from another device's event (the trough eject). Those are explicit documented projections onto the real table object that carries the underlying mechanism, never a centroid of other devices.
- The 128x32 DMD is backbox hardware, so its spatial record is a controlled `not_applicable` with both PinMAME core and manual provenance.

## Explicit projections

- Switch 18: Three physical standup targets share the one matrix address. The manual's own location diagram draws the 18 callout three times against a single `A-14227-15` part number, and the retained script instantiates three separate hit targets (sw18, sw18a, sw18b) that all report the same public switch. Each of the three retained objects supplies one placement rather than one being chosen or the three being averaged.
- Switch 61: Projected onto the rotating Deadworld disc (Primitive DW_Disc, table object center). The manual marks item 61 `*Not Shown` in the parts list yet draws its callout inside the disc outline at the hub, and pinned PinMAME reads it as the ball-resting-on-the-globe state in jd_stateDef's "Planet" step rather than from a fixed playfield sensor.
- Switch 71: Projected onto the crane assembly (Primitive Crane, table object center). The manual marks item 71 `†Located Under Playfield`, and the retained script asserts public switch 71 from the crane arm's own rotation angle inside Crane_X_Timer rather than from a playfield trigger.
- Switch 77: Projected onto the rotating Deadworld disc (Primitive DW_Disc, table object center). The manual marks item 77 `*Not Shown` and draws its callout at the disc hub beside 61; the retained script asserts public switch 77 when the disc's own rotation angle brings a loaded slot under the crane (FWTimer_Timer), and pinned PinMAME's jd_handleMech does the same from a 0-100 globe-position counter. It is an angular position sensor, not a playfield location.
- Switch 81: Projected onto the ball trough below the playfield, on the line from the drain opening to the opening of the shooter lane, with the spacing of the receivers on the trough's phototransistor board A-16926 (printed 3-16). Where that board begins and ends is read on photographs of two undersides and is approximate. The retained table keeps its balls in a row of kickers in front of the playfield, so its objects do not show the place.
- Switch 82: Projected onto the ball trough below the playfield, on the line from the drain opening to the opening of the shooter lane, with the spacing of the receivers on the trough's phototransistor board A-16926 (printed 3-16). Where that board begins and ends is read on photographs of two undersides and is approximate. The retained table keeps its balls in a row of kickers in front of the playfield, so its objects do not show the place.
- Switch 83: Projected onto the ball trough below the playfield, on the line from the drain opening to the opening of the shooter lane, with the spacing of the receivers on the trough's phototransistor board A-16926 (printed 3-16). Where that board begins and ends is read on photographs of two undersides and is approximate. The retained table keeps its balls in a row of kickers in front of the playfield, so its objects do not show the place.
- Switch 84: Projected onto the ball trough below the playfield, on the line from the drain opening to the opening of the shooter lane, with the spacing of the receivers on the trough's phototransistor board A-16926 (printed 3-16). Where that board begins and ends is read on photographs of two undersides and is approximate. The retained table keeps its balls in a row of kickers in front of the playfield, so its objects do not show the place.
- Switch 85: Projected onto the ball trough below the playfield, on the line from the drain opening to the opening of the shooter lane, with the spacing of the receivers on the trough's phototransistor board A-16926 (printed 3-16). Where that board begins and ends is read on photographs of two undersides and is approximate. The retained table keeps its balls in a row of kickers in front of the playfield, so its objects do not show the place.
- Switch 86: Projected onto the ball trough below the playfield, on the line from the drain opening to the opening of the shooter lane, with the spacing of the receivers on the trough's phototransistor board A-16926 (printed 3-16). Where that board begins and ends is read on photographs of two undersides and is approximate. The retained table keeps its balls in a row of kickers in front of the playfield, so its objects do not show the place.
- Switch 87: Projected onto the ball trough below the playfield, on the line from the drain opening to the opening of the shooter lane, with the spacing of the receivers on the trough's phototransistor board A-16926 (printed 3-16). Where that board begins and ends is read on photographs of two undersides and is approximate. The retained table keeps its balls in a row of kickers in front of the playfield, so its objects do not show the place. Switch 87 stands above 86 at the lane end.
- Solenoid 1: Projected at the magnet's end of the crane arm in its parked position: the table's arm (Primitive Crane) gives the pivot and the direction, and the parts drawing on printed 2-24 puts the magnet at .92 of the way from the pivot to the tip. The magnet swings with the arm, so this is its place at rest.
- Solenoid 4: Projected onto the crane assembly (Primitive Crane, table object center); the Globe Arm motor drives that assembly and the manual draws its callout on it. The anchor is the arm's pivot.
- Solenoid 5: Projected onto the "J" drop target (Primitive sw54prim), the left-hand end of the five-target JUDGE bank that this coil resets. The manual marks item 05 `†Located Under Playfield` and draws its callout at that end of the bank. The coil is part of the bank's own mechanism; it is not placed at a centroid of the five targets.
- Solenoid 10: Projected onto the "D" drop target (Primitive sw56prim), the single target this coil pulls down. The manual marks item 10 `†Located Under Playfield` and the retained script's TripDrop handler drops exactly that target.
- Solenoid 13: Projected onto the ball position that this coil ejects from, trough switch 86 below the opening of the shooter lane; the manual draws item 13 there.

## Photographed undersides: lamp 83

Photographs of five wired undersides, each of another machine, are fitted to the cut-outs of the retained table's playfield picture ([seed](../../../tools/seeds/bally/judge-dredd-1993-photo-register.json)). The controls of every one of them enclose both Drain Shield sockets. The bare board of IPDB image 31 is another board than the table's picture.

| Page | Controls | Largest leave-one-out error |
| --- | ---: | ---: |
| a122 | 8 | 0.0065 |
| c533 | 7 | 0.0057 |
| d788 | 7 | 0.0127 |
| e665 | 7 | 0.0081 |
| u21 | 7 | 0.0229 |

| Position | x | y | Offset on each other underside |
| --- | ---: | ---: | --- |
| left Drain Shield socket | 0.442 | 0.834 | c533 0.0045, d788 0.0024, u21 0.0044, e665 0.0041 |
| right Drain Shield socket | 0.534 | 0.833 | c533 0.0051, d788 0.0051, u21 0.0021, e665 0.0042 |

## Trough

The retained table keeps its balls in a row of kickers in front of the playfield, so its objects do not show where the trough is. The trough runs below the board from the drain opening (0.5974, 0.9563) to the opening of the shooter lane (0.857, 0.8816), 326.5 table units apart. Its phototransistor board (printed 3-16) carries one receiver per ball, and the seven switches are projected onto the line between the openings with that spacing. Where the board begins and ends on the line, in table units from the drain opening:

| Underside | Drain end | Lane end |
| --- | ---: | ---: |
| a122 | 18.8 | 301.9 |
| c533 | 6.4 | 307.8 |
| d788 | -13.7 | 271.4 |
| e665 | 29.7 | 310.9 |
| u21 | 55.6 | 293.1 |

The mean of a122 and c533 is used. These reads are approximate: the ends lie outside the controls, partly behind the trough's bracket and wires, and below the board, so that they shift with the camera. The lane end agrees within 40 table units on all five, the drain end within 70, against 57 for one ball. The switches are therefore projections onto the trough and no measured sockets.

## Light board A-16891

The board below the playfield beside the Deadworld ring carries fourteen bulbs, which the table does not model: the twelve #555 of general-illumination string 5 and the two #906 of flasher 24. Its three-pin connector has a violet and a white-violet wire, those of string 5, and its four-pin connector a blue-gray and a red one, those of flasher 24, on the photographs of the advertisements 26, 42, 1993-2011 and 1993-2024. Printed 2-29 draws the board to scale.

The board is placed as one piece. Cameras are fitted to four photographs of undersides on the cut-outs and screws of the playfield ([seed](../../../tools/seeds/bally/judge-dredd-1993-cameras.json)); the board's place, turn, scale and height are then solved so that the drawn bulbs and screws ([seed](../../../tools/seeds/bally/judge-dredd-1993-light-board.json)) fall on their images. The rms miss is 8.1 thousandths of a picture's long side, at a height of 59 table units below the playfield. The bulb right 1 is missing in the drawing. Homographies over the board's other bulbs, screws, pins and corners carry it into the drawing from photographs of four machines, to (904, 1786), (905, 1783), (895, 1784), (888, 1774) pixels of a 2544 by 3302 render.

| Photograph | Controls | rms, pixels | Largest, pixels |
| --- | ---: | ---: | ---: |
| a120 | 12 | 1.7 | 3.2 |
| c534 | 12 | 2.9 | 5.0 |
| f895 | 12 | 3.0 | 5.4 |
| h244 | 13 | 1.0 | 1.8 |

| Bulb | x | y | From the point its own sight lines give |
| --- | ---: | ---: | ---: |
| left 1 | 0.141 | 0.251 | -, read on h244 only |
| left 2 | 0.141 | 0.224 | -, covered by the crane's bracket |
| left 3 | 0.161 | 0.198 | 0.0099 |
| left 4 | 0.172 | 0.171 | 0.0029 |
| left 5 | 0.182 | 0.145 | 0.0045 |
| left 6 | 0.193 | 0.119 | 0.0034 |
| left 7 | 0.202 | 0.092 | 0.0047 |
| left 8 | 0.212 | 0.065 | 0.0083 |
| rear | 0.283 | 0.035 | 0.0121 |
| right 1 | 0.264 | 0.262 | 0.0221 |
| right 2 | 0.299 | 0.156 | 0.0233 |
| right 3 | 0.309 | 0.129 | 0.0062 |
| right 4 | 0.329 | 0.103 | 0.0018 |
| right 5 | 0.328 | 0.076 | 0.0037 |

No bulb moves by more than 0.0068 with another lens for one photograph (0.0064), the second reads (0.0041), one photograph left out (0.0068); the limit is 0.025. Taken one by one, some bulbs do not pass the camera stability test: with the worst lenses the point that the sight lines give moves by up to .041 (left 3 and rear) and .031 (right 1 and right 5). That is why the board is placed as one piece and not bulb by bulb. The second reads of right 1, right 5 and rear were taken with the first ones known, so they are no independent check of these three. The bulbs left 1, seen on one photograph, and left 2, which is one of flasher 24's and hidden on all, are carried by the fit of the whole board.

Flasher 24's two published places, the table's lights, lie 0.025 and 0.015 from the bulbs left 2 and right 4 that the board gives, and are moved there.

## Above the playfield: string 2's sixth bulb and the Pursuit light bars

Cameras are fitted to photographs from above on artwork that each shares with the table's playfield picture ([seed](../../../tools/seeds/bally/judge-dredd-1993-topside-cameras.json)). g425a, g425b, g425c and g329 show one machine, s747 another.

| Photograph | Controls | rms, pixels | Largest, pixels |
| --- | ---: | ---: | ---: |
| g329 | 43 | 1.3 | 2.9 |
| g425a | 23 | 1.4 | 3.0 |
| g425b | 40 | 1.2 | 3.0 |
| g425c | 35 | 1.2 | 3.1 |
| s747 | 18 | 0.4 | 0.7 |

| Part | x | y | Height | From the table's object | Read error, pixels | Farthest from its place | With the readers' own points |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| lamp 58 bulb | 0.358 | 0.275 | 45 | 0.003 | 10.0 | 0.013 | 0.004 |
| left bar left bulb | 0.164 | 0.387 | 114 | 0.011 | 15.1 | 0.026 | 0.012 |
| left bar right bulb | 0.313 | 0.366 | 129 | 0.013 | 9.2 | 0.02 | 0.013 |
| right bar left bulb | 0.651 | 0.462 | 121 | 0.016 | 12.9 | 0.024 | 0.016 |
| right bar right bulb | 0.800 | 0.488 | 114 | 0.013 | 12.0 | 0.028 | 0.014 |
| socket eyelet | 0.305 | 0.294 | 22 | - | 3.3 | 0.004 | 0.002 |

The last two columns say how far a part can lie from its recorded place, which is the table's or the drawing's where the camera seed names one. Both try every lens. The first moves all reads the worst way at once, by the largest difference between two readers, or by one pixel where the part was read once; the second takes the readers' own points in every mixture, so a part that was read once only feels the lenses. The focal lengths tried, in lengths of each photograph's long side: `g329` 0.614 to 0.658; `g425a` 0.795 to 0.863; `g425b` 0.754 to 0.777; `g425c` 0.749 to 0.777; `s747` 1.019 to 1.035. A range ends where the residual of the controls has grown by 10 %.

**String 2 has one bulb more than the table.** A wedge socket with an orange and a white-orange wire stands above the board behind the JUDGE targets, left of the Subway Entrance hood. It is seen on the machine of g425a, on s747 and on the parts machine of r355, and lit on c010; the table has no light there. Its place is the eyelet that fixes the socket, solved from g425a and g425b at (0.305, 0.294). At the same height the sight line of s747, the other machine, passes 0.0086 from it, that of g329, the first machine at another time, 0.0052, and the routed recess in the board, bare on s747b, lies 0.0036 away. The socket can be turned: the bulb points to the front on g425a, to the right on g329 and to the left on s747, about .02 to .03 from the eyelet each time. The placement is the eyelet. It stays `observed`, because the rule for sockets that swivel in docs/SPATIAL.md makes no exception for the mounting.

**Pursuit light bars.** The table's lights F21, F21a, F22 and F22a lie on the artwork in front of the bars. The bars themselves are the meshes Pursuit_LLights and Pursuit_RLights, which the script flashes with solenoids 21 and 22, and each holds two bulbs. The flashers take the centres of those four glass globes. The cameras find the bulbs of one machine 0.011 to 0.016 from them, farther apart along the bar than the table's. With the readers' own points and every lens that the controls allow, each stays within 0.016 of its globe; with all reads moved the worst way at once that grows to 0.028, past the limit of 0.025. The cameras are a check here and give no place.

## Counts

- Placements: 177
- Located input addresses: 45
- Located output bindings: 98
- Inputs with a controlled `cabinet_or_service` record: 21
- Inputs with a controlled `constant` record: 1
- Inputs with a controlled `internal_nonvisual` record: 4
- Inputs with a controlled `unused` record: 9
- Outputs with a controlled `cabinet_or_service` record: 5
- Outputs with a controlled `unused` record: 2
- Outputs with a controlled `virtual` record: 15
- Inputs with no spatial record at all: 0
- Outputs with no spatial record at all: 0

## Promotion decision

This record stays `partial` with `coverage.missing = ["spatial_placement"]`. The sixth emitter of general-illumination string 2 is observed only. Its wedge socket can be turned on the eyelet that fixes it, and the bulb points to the front on one machine, to the left on a second, and to the right on the first at another time, about .02 to .03 from the eyelet. The eyelet itself is settled: (0.305, 0.294), two machines agree on it within .009 and the board's routed recess lies .004 away. Resolution path: a factory drawing or photographs of unaltered machines that show which way production turned the socket, or a rule in docs/SPATIAL.md that places a lamp that can be aimed at its fixed mounting.

Everything else is validated, and the two conflicts are settled. The ROM's own G.I. test prints each string's number and wire colours while that public string is lit, and they are the manual's; the wire colours in the table's comments are wrong. Positions 28, 32 and 65 belong to the prototype and sample games or to nothing: the L-7 ROM names all three NOT USED, the manual prints them as not used, and owners find no switch 32. The games with the original ring and the L-1 program are now the separate record `bally.judge-dredd-prototype.1993`.

## Retained evidence

- Extraction manifest `external:pinmame-vpx-sources/bally/judge-dredd-1993/extracted-vpxtool.manifest.json`, SHA-256 `8eaa44e94e08384f9fd0f77b1d237539d73f2c79bb716fa51eb78197268d81d2`, 1840 files, 419225172 bytes.
- Manual reading record, SHA-256 `78b62d0f8a3a2b1b4a2b1e29bdcbd0aa2e3b6c76eb5a2c19e6a1cd9a4dfd8e01`, with the rendered page cache at `external:pinmame-manuals/rendered/bally.judge-dredd.1993/`.
- Photographs `external:pinmame-review-artifacts/judge-dredd-1993/photographs-20261225`, manifest SHA-256 `2cb5ad2b4323d253bc65e8d9fecc4f7355f6790f3dead46caf25656962bf4b51`.
- Photographs `external:pinmame-review-artifacts/judge-dredd-1993/photographs-topside-20261225`, manifest SHA-256 `5ec81e1503569af72e86355c2f7d77d60adff1a20268ede72eb184fc34dc3083`.
