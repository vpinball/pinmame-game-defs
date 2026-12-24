# White Water (Williams, 1993) spatial review

Status: validated. The physical machine record is `author_ready` at `machines/author-ready/williams/white-water-1993.json`: photographs with one G.I. string lit put every bulb on its string, and photographs of several machines place the flash bulbs and the two lamps on the raised whirlpool sign.

The matching source is the retained known-working `Whitewater (Williams 1993).vpx` at SHA-256 `7c59095e9c6a7e100e79f80d7d83497b1c87817bc9daf939721f1a8727a781cd`. The retained extraction produced the embedded script at SHA-256 `0676acb1e610bda8f42f94a915a70bb1b71b6e48462326dd43083a3ab4fa0096`; that embedded stream is the runtime and causality authority. Exact playfield bounds are `left=0 top=0 right=952 bottom=2092`, and every canonical coordinate is x/952 and y/2092 rounded to at most six fractional places.

## Evidence decisions

- The embedded script is the runtime address and causality authority; the Williams operations manual is the physical inventory, quantity, polarity, and wiring authority; pinned PinMAME owns controller topology; the retained table supplies geometry.
- The retained manual carries a real text layer, but its Section 2/3 tables scramble under column-aware `pdftotext -layout` extraction, so every printed table used here was read from 200 dpi renders and transcribed by hand into `external:pinmame-review-artifacts/white-water/manual-transcription.md` and the excerpt files it indexes.
- Switches 86/87 (the Bigfoot head-position optos) have no dedicated playfield trigger object: the retained script sets them directly from an internal motor-step counter, matching pinned PinMAME's own ww_handleMech. Both are documented projections onto the Bigfoot figure's own retained primitive.
- Solenoids 25/26 (Bigfoot Drive/Enable) project onto the same Bigfoot figure primitive for the same reason.
- Flashers 17 to 24 stand off the main playfield except 20 and 23, which fill holes of the bare playfield. The camera table below places 17, 21 and 24, for which the table has only glows, and checks the table's domes for 18, 19 and 22. The drawing's balloons 21 and 22 lie at the two wire holes on the left edge; those of 17 to 20 have no leader and are not followed.
- G.I. strings 1 to 3 (public 0 to 2) have fifteen, ten and eleven bulbs on the playfields. The script fades the table's own bulbs by region; photographs with one string lit put Bulb17, which it fades with the Center string, and five more sockets that earlier revisions put there by inference on the strings that light them, and add the jet bumpers and a socket behind the right rail to the Center string. A placement number whose bulb changed string is retired.
- G.I. strings 4 and 5 (Backglass Boat, Backglass Sky), public 3 and 4, print no Playfield connection at all on the solenoid/flasher wiring page, and the retained script's UpdateGI has no case for public GI addresses 3/4 -- full agreement between the manual and the runtime script -- so both take a controlled `cabinet_or_service` record.
- The sixteen auxiliary lamp addresses (91-98, 101-108) published through wwGameData's `hw.lampCol = 2` are backbox chase-lamp hardware per the Backbox Assembly parts breakdown; the retained table does not model their individual bulbs, so all sixteen take a controlled `cabinet_or_service` record with no fabricated coordinate.
- The 128x32 DMD is backbox hardware, so its spatial record is a controlled `not_applicable` with both PinMAME core and manual provenance.
- Lamps 17 and 55 are the only two addresses whose Lamp Locations parts-list row is printed "Not Used" with every field blank while the same page's own drawing still draws a numbered balloon there and the Lamp Matrix wiring page and the retained script's LampTimer_Timer both name a real feature at the same address; all three agree they are fitted despite the blank parts-list row.

## Explicit projections

- Switch 86: Projected onto the rotating Bigfoot figure (Primitive Primitive_BigFoot, table object center): the two head-position optos 86/87 are printed on a board mounted inside the Bigfoot mechanism, not as separate playfield objects, and PinMAME's ww_handleMech reads them from a single 7-bit motor-position counter (locals.bigfootPos) rather than from any Trigger/Kicker on the retained table.
- Switch 87: Projected onto the rotating Bigfoot figure (Primitive Primitive_BigFoot, table object center); see switch 86.
- Solenoid 25: Projected onto the rotating Bigfoot figure (Primitive Primitive_BigFoot, table object center); solenoid 25 is the H-bridge-style drive pulse for the head motor.
- Solenoid 26: Projected onto the rotating Bigfoot figure (Primitive Primitive_BigFoot, table object center); solenoid 26 sets the head motor's rotation direction.

## World-space mesh derivations

Roughly forty playfield-decoration Primitives in this extraction (the apron, the Bigfoot cave and right-pop-bumper rocks, the wave ramps, the side reflections, and others) share one signature: position (0,0,0), size (1000,1000,1000), and rot_and_tra (90,180,0). For these, vpxtool's own per-object OBJ export is not further transformed by position/rotation/scale (confirmed against Primitive_BigFoot, an ordinarily-positioned Primitive whose nonzero position (774,370,280) is not reflected in its own OBJ vertex range), so the mesh vertices themselves encode the final table position at 1000x scale with x and z(-as-y) sign-flipped: world_x = -1000 * mean(min,max) of vertex x, world_y = -1000 * mean(min,max) of vertex z. Primitive23 (the apron) reproduces the table's own 952x2092 bounds almost exactly (its own x/z extents span 0..951.9 and 1690.5..2091.9), which confirms the scale, sign, and axis mapping. Three further compact objects corroborate the formula without proving placement-level accuracy: Primitive27 (the left-slingshot plastic) lands within 0.002 of the already-validated switch 51; Rock5_bigfoot_cave lands 0.033 from switch 58; and Primitive62 (the plastic behind the whirlpool) agrees with switch 62 in x (within 0.005) but not y (off by 0.074) -- Rock3_Rightpopbumper is excluded from this list because it spans roughly 840 units of the table's own depth, so its bounding-box center landing near a switch is not meaningful evidence. Lamps 17 and 55 use this same convention and land within 0.05 normalized units of Primitive98 ("plastics 0.60 whirlpoolislit.obj"), the static "Whirlpool Is Lit" plastic insert they sit behind. Both stand on a raised sign, so a flat photograph fit cannot place them. In a first measurement three photographs of two machines were instead fitted to artwork on the playfield and the mini-playfield and to the two rear domes. The bulbs triangulate to within 0.012 of the mesh points, at the meshes' own height, and without the domes the result moves by less than 0.01. The controls enclose both bulbs in plan. A second fit of the same photographs to about sixty artwork controls each gives the figures in the camera table below; it puts the two rear domes, higher than the sign, within 0.025 of their table objects. The leaderless balloons on the drawing lie about 0.10 away and are not followed.

- Lamp 17 (Primitive99): Drives a dedicated image-cycling Primitive whose own position/size/rot_and_tra fields are (0,0,0)/(1000,1000,1000)/(90,180,0), the retained table's world-space baked-mesh convention (shared by roughly forty other playfield-decoration Primitives). The coordinate is the bounding-box center of the Primitive's own exported OBJ mesh, scaled and axis-mapped per that convention (world_x = -1000 * mean(min,max) of vertex x; world_y = -1000 * mean(min,max) of vertex z). The apron control point reproduces the table's own bounds almost exactly, confirming the scale/sign/axis mapping; three further compact objects corroborate but do not prove placement-level accuracy (the left-slingshot plastic within 0.002 of its switch; the Bigfoot cave mesh 0.033 away; the plastic behind the whirlpool agreeing in x within 0.005 but off by 0.074 in y). Triangulation from three photographs lands within 0.02 of the point and at the mesh's own height, below the two rear domes that the same photographs place within 0.025 of their table objects; the drawing's leaderless balloon, about 0.10 away, is not followed.
- Lamp 55 (Primitive100): Drives a dedicated image-cycling Primitive whose own position/size/rot_and_tra fields are (0,0,0)/(1000,1000,1000)/(90,180,0), the retained table's world-space baked-mesh convention (shared by roughly forty other playfield-decoration Primitives). The coordinate is the bounding-box center of the Primitive's own exported OBJ mesh, scaled and axis-mapped per that convention (world_x = -1000 * mean(min,max) of vertex x; world_y = -1000 * mean(min,max) of vertex z). The apron control point reproduces the table's own bounds almost exactly, confirming the scale/sign/axis mapping; three further compact objects corroborate but do not prove placement-level accuracy (the left-slingshot plastic within 0.002 of its switch; the Bigfoot cave mesh 0.033 away; the plastic behind the whirlpool agreeing in x within 0.005 but off by 0.074 in y). Triangulation from three photographs lands within 0.02 of the point and at the mesh's own height, below the two rear domes that the same photographs place within 0.025 of their table objects; the drawing's leaderless balloon, about 0.10 away, is not followed.

## Raised bulbs from photographs

Each camera is fitted to patches of the table's pictures of the bare playfield (height 0) and of the mini-playfield (height 132) found on the photograph. A part is placed where the sight lines of two or more photographs meet, and read a second time by a separate pass. Heights are in table units; the distance is to the table object or part named.

| Part | x | y | Height | Photographs | Largest miss (pixels) | Second reading | Distance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| dome_18 | 0.8901 | 0.036 | 316 | 3 | 8.9 | 0.006 away | 0.025 from Flasherbase18 |
| bulb_18 | 0.8866 | 0.0344 | 285 | 2 | 5.9 | 0.001 away | 0.022 from Flasherbase18 |
| dome_19 | 0.2721 | 0.0742 | 350 | 4 | 13.6 | 0.001 away | 0.018 from Flasherbase19 |
| bulb_22 | 0.1362 | 0.6008 | 188 | 2 | 18.0 | 0.001 away | 0.02 from Flasherbase22 |
| bulb_21 | 0.0492 | 0.4221 | 99 | 2 | 1.3 | 0.003 away | |
| socket_17 | 0.7918 | 0.1133 | 170 | 2 | 5.2 | 0.001 away | |
| socket_24 | 0.8904 | 0.3838 | 124 | 2 | 1.2 | 0.001 away | |
| screw_24 | 0.8952 | 0.3699 | 136 | 2 | 0.5 | 0.001 away | 0.001 from bracket hole 24 |
| lamp_24_rebuild | 0.8827 | 0.411 | 190 | 2 | 1.3 | 0.004 away | 0.028 from socket_24 |
| lamp_17 | 0.4189 | 0.2113 | 237 | 3 | 16.3 | 0.001 away | 0.012 from Primitive99 |
| lamp_55 | 0.4958 | 0.1853 | 247 | 3 | 4.0 | 0.002 away | 0.019 from Primitive100 |

Every part was located again with its reads and the lenses changed together. The reads move by the part's read error, the largest distance between its two readings on one photograph and at least 1 pixel, in the worst directions. The lenses are the fitted focal length and 3 and 5 percent more or less, each with and without distortion, the same change for all photographs; then every combination of the fitted focal length without distortion and 5 percent more or less with it, photograph by photograph. The last test takes every mixture of the two readings. The table gives the largest move, the heights, and the largest distance to the published placement, or to the part's own place where it has none. A part that moves more than 0.02 supports no placement.

| Part | Read error, pixels | One lens change for all | Own change each | Mixed readings | Heights | Largest distance | Holds |
| --- | --- | --- | --- | --- | --- | --- | --- |
| dome_18 | 2.8 | 0.024 | 0.055 | 0.007 | 289 to 347 | 0.058 | no |
| bulb_18 | 1.0 | 0.011 | 0.012 | 0.001 | 270 to 295 | 0.025 | yes |
| dome_19 | 6.1 | 0.01 | 0.009 | 0.001 | 345 to 355 | 0.027 | yes |
| bulb_22 | 16.4 | 0.007 | 0.006 | 0.001 | 187 to 189 | 0.026 | yes |
| bulb_21 | 14.2 | 0.007 | 0.006 | 0.003 | 97 to 101 | 0.007 | yes |
| socket_17 | 4.2 | 0.007 | 0.006 | 0.001 | 166 to 173 | 0.007 | yes |
| socket_24 | 18.4 | 0.008 | 0.007 | 0.002 | 123 to 125 | 0.008 | yes |
| screw_24 | 5.0 | 0.003 | 0.002 | 0.001 | 135 to 137 | 0.004 | yes |
| lamp_24_rebuild | 3.2 | 0.031 | 0.053 | 0.004 | 157 to 207 | 0.053 | no |
| lamp_17 | 3.2 | 0.003 | 0.002 | 0.001 | 236 to 239 | 0.014 | yes |
| lamp_55 | 12.2 | 0.008 | 0.008 | 0.002 | 246 to 248 | 0.026 | yes |

The dome of flasher 18 does not hold: its three photographs look at it from the front, so its depth depends on their lenses. Two photographs of rebuilt machines without the rock, taken from the front and from the side, show the bulb under it, and that place holds. The rebuilt machine's lamp 24 does not hold either; `socket_24` rests on its own two photographs, which also put the bracket's screw at its hole.

Flash bulb 17 moved by 0.008 in this revision. Its earlier reads were no matching pair: on one photograph the lower part of the empty socket's rim, on the other the face of a bulb that stands out of the socket. Both now read the socket's rim, and the sight lines meet more closely.

## G.I. bulbs on photographs with one string lit

| Placement | Seen lit | Seen glowing | Seen dark on another string |
| --- | --- | --- | --- |
| gi.string-1.emitter.20 | rebuild-2-brown |  |  |
| gi.string-1.emitter.21 | rebuild-2-brown |  |  |
| gi.string-1.emitter.22 | rebuild-2-brown |  |  |
| gi.string-1.emitter.23 | rebuild-2-brown | rebuild-1-brown |  |
| gi.string-1.emitter.24 | rebuild-2-brown |  |  |
| gi.string-1.emitter.25 | rebuild-1-brown-mini, rebuild-1-mini-bench |  |  |
| gi.string-1.emitter.26 | rebuild-1-mini-bench | rebuild-1-brown-mini |  |
| gi.string-1.emitter.27 | rebuild-1-mini-bench |  |  |
| gi.string-1.emitter.28 | rebuild-1-mini-bench |  |  |
| gi.string-1.emitter.29 | rebuild-1-brown-mini, rebuild-1-mini-bench |  | rebuild-1-orange-mini |
| gi.string-1.emitter.30 | rebuild-2-brown |  |  |
| gi.string-1.emitter.31 | rebuild-2-brown | rebuild-1-brown | rebuild-2-orange |
| gi.string-1.emitter.32 | rebuild-2-brown |  | rebuild-2-orange |
| gi.string-1.emitter.33 | rebuild-2-brown |  | rebuild-2-orange |
| gi.string-1.emitter.34 | rebuild-2-brown | rebuild-1-brown | rebuild-2-orange |
| gi.string-2.emitter.16 | rebuild-2-orange | rebuild-1-orange | rebuild-2-brown |
| gi.string-2.emitter.18 | rebuild-2-orange | rebuild-1-orange | rebuild-2-brown |
| gi.string-2.emitter.19 | rebuild-2-orange | rebuild-1-orange |  |
| gi.string-2.emitter.20 | rebuild-2-orange |  |  |
| gi.string-2.emitter.21 | rebuild-2-orange |  |  |
| gi.string-2.emitter.22 | rebuild-2-orange |  |  |
| gi.string-2.emitter.24 | rebuild-2-orange |  |  |
| gi.string-2.emitter.25 | rebuild-2-orange |  |  |
| gi.string-2.emitter.26 | rebuild-2-orange | rebuild-1-orange |  |
| gi.string-2.emitter.27 | rebuild-2-orange |  |  |
| gi.string-3.emitter.1 | rebuild-2-yellow, rebuild-1-yellow |  | rebuild-1-orange |
| gi.string-3.emitter.2 | rebuild-2-yellow |  |  |
| gi.string-3.emitter.3 | rebuild-2-yellow |  |  |
| gi.string-3.emitter.4 | rebuild-2-yellow, rebuild-1-yellow |  | rebuild-1-orange |
| gi.string-3.emitter.5 | rebuild-2-yellow |  |  |
| gi.string-3.emitter.6 | rebuild-2-yellow |  |  |
| gi.string-3.emitter.9 | rebuild-2-yellow |  |  |
| gi.string-3.emitter.10 | rebuild-2-yellow |  |  |
| gi.string-3.emitter.12 | rebuild-2-yellow |  |  |
| gi.string-3.emitter.13 |  | rebuild-2-yellow |  |
| gi.string-3.emitter.22 | rebuild-2-yellow |  | rebuild-2-orange |

## Counts

- Placements: 171
- Located input addresses: 48
- Located output bindings: 90
- Inputs with a controlled `cabinet_or_service` record: 16
- Inputs with a controlled `constant` record: 1
- Inputs with a controlled `dip_switch` record: 8
- Inputs with a controlled `internal_nonvisual` record: 3
- Inputs with a controlled `unused` record: 12
- Outputs with a controlled `cabinet_or_service` record: 26
- Outputs with a controlled `unused` record: 5
- Outputs with a controlled `virtual` record: 14

## Promotion decision

The record is `author_ready`. Every placement is validated: the last open ones were the string of each playfield G.I. bulb, seven flash bulbs, and lamps 17 and 55. The curator recomputes both photograph seeds and refuses a bulb that no photograph shows lit on its string, one read lit on another string, and a raised part that its photographs, its second reading or its table object contradict.

## Retained evidence

- Extraction manifest `external:pinmame-vpx-sources/williams/white-water-1993/extracted-vpxtool.manifest.json`, SHA-256 `0ec3e7f0c856de3767d1f7e3bf285cd14e533501c798fedcf316833962076b59`, 1166 files, 141788903 bytes.
- Owner photographs, manifests SHA-256 `7c0c101b49eecfdee12d331d9338d610d76f029cb55603a113ebe20c9e78f335` (gallery) and `b6a6c7ee4de31ca3ca30215423bbbababc64d0c59e4bfa34b1a53d90a843996b` (whirlpool sign) and `9ccdc8c127e45b277191f753a8bc10495fc68d7a0b45013453a5a9d358a4fe93` (G.I. strings and flash bulbs).
- Human transcription index of every printed table read from the rendered manual pages, SHA-256 `0c55e5c896738526846d9a04b3b96f5ca61fbfbd5dc85fdd3516c29f1f94a64f`.
