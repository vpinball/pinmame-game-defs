# Transformers Pro (Stern, 2011)

Coverage: **partial - physical inventory, PinMAME bindings, mechanism behavior, and edition differences validated; thirteen of the playfield positions are open**

## Identity and evidence precedence

This definition covers non-`h` PinMAME drivers `tf_120`, `tf_140`, `tf_150`, `tf_160`, `tf_170`, and `tf_180`. They are mutually compatible Pro firmware even though the clone graph points at the `tf_180h` Limited Edition root; that parent records software lineage, not physical compatibility. The known-working `Transformers Pro (Stern 2011) v.2.3.1.vbs` is ground truth for public controller addresses, callbacks, ball routing, and mechanism causality. The official Pro service supplement governs physical channels and wiring. Pinned PinMAME governs SAM serialization and the native 128x32 four-bit DMD.

## Controller topology and initial state

The SAM switch matrix is public 1-64. Dedicated cabinet inputs are 65-72, 81-88, and -7 through 0; DIP inputs are 1-8. The four-ball trough starts with switches 18-21 closed and jam opto 22 downstream. Main outputs are public 1-32, standard lamps 1-80, and aggregate GI 0. The Pro does not install the Limited Edition auxiliary board.

## Resolved output-4 VPX exception

The proven script registers callbacks for two orbit gates at outputs 4 and 5 because it shares mechanism code with fuller editions. The official Pro coil chart marks output 4 unused, and physical-machine review states that the additional left rollover-lane gate is an LE feature. A physical Pro recreation must therefore leave Q4 unused and build only the right/top orbit gate on output 5. This is a narrow physical-wiring correction; all other public controller semantics continue to follow the working script.

## Megatron mini-trough

The Megatron assembly is a four-position vertical mini-trough, not a single saucer. Balls stack at switches 41, 40, 39, and 38, with switch 42 guarding the exit. Output 3 ejects one ball at a time and may be pulsed in rapid succession for multiball. Build the complete stack and single-file exit so ROM lock accounting matches physical occupancy. The manual identifies the ball-trap assembly as `511-6977-00`.

## Optimus Prime

Output 30 powers the ramp motor relay. With the ramp down, the shot enters a curved lane and continues toward the right orbit; when raised, the rear of the ramp becomes a jump into Optimus Prime. Switches 43/44 are the full-up/full-down limits and both should be open in transit. The working script models intermediate collision ramps rather than teleporting the ball, which is the correct construction principle for a digital recreation. Switch 51 in the left leg senses the hit, and output 12 actuates a solenoid under the right foot to rock the figure. Output 12 is a toy coil, not a third flipper.

## Allspark, Bumblebee, and standard ball devices

The Allspark saucer holds a ball on switch 3 and ejects through output 22. Output 2 auto-launches from shooter switch 23 while retaining a manual plunger path. Bumblebee uses standup switch 1 and captive-ball switch 45; the car and captive ball have no controlled actuator. Pops use output/switch pairs 9/30, 10/31, and 11/32. Slings use 13/26 and 14/27. The passive right-orbit spinner pulses switch 34. The two physical flippers are outputs 15/16 with public button/EOS pairs 84/83 and 82/81; both EOS contacts are normally closed.

## Ramps, targets, lamps, and flashers

Switches 4/10 bracket the left ramp. The Pro right ramp uses entrance 35 and exit 14. Switch 13, which both charts name MEGATRON BACK DOOR, is a rollover slot in the lane behind the Megatron figure. The left orbit uses 5/6, right orbit 12, top lanes 7/8, and center lane 11. Energon standups are 2/46/49, the right two-bank is 37/50, and Bumblebee is 1. All 80 lamp addresses are explicit: 1-55 and 57-62 are used according to the Pro chart; 56 and 63-80 are unused. Flashers and toy/ball-device outputs are enumerated separately from lamps so authors do not infer physical type from PinMAME transport group.

## Lighting

One relay switches the whole general illumination (public GI 0). The lighting page of the manual (PDF page 102) splits it into four fused circuits: B at the upper left and middle (ten #44 bulbs), Y at the lower left (six #44 and one #555), V on the right (nine #44 and one #555) and G on the back panel, with #555 bulbs in the coin door, two for the United States and three for Europe. The definition places 29 playfield sockets and the Pro's six back-panel bulbs. It finds ten sockets for B and seven for Y, as printed, and eleven for V, where the page prints ten; the page itself warns that quantities may change during production. A further bulb, which no page draws, shines up through the opening beside the captive ball on the undersides of two machines. The row beside the right orbit has two more holes, at 0.896, 0.414 and 0.896, 0.458, that carry sockets on the Limited Edition and lights in the table; wiring hides both on the photographs of the Pro, so the definition does not count them. The page is shared with the Limited Edition and draws ten back-panel bulbs. It says that the #555 bulbs of Y and V stand above the playfield but not where, so the definition does not say which sockets carry them.

Three lamps stand behind or inside the Megatron figure and are easily confused: lamp 58 lights the head from inside, lamp 57 is a red #555 at the exit of the ball trap under the figure, and flasher 28 is a bulb behind the figure. Flasher 20 is a chrome cone spotlight on a clear post beside the right ramp entrance, aimed left at Bumblebee; its position is the rim of the reflector. Flasher 17 lights the Decepticon emblem cut out of the left ramp from behind, and flasher 25 shares the OPTIMUS PRIME CHALLENGE insert with lamp 59. Flashers 18, 23, 26 and 27 are domes on the ramps and slingshots, and flasher 32 lights the Allspark cube.

## Spatial coordinate model

Positions are normalized: x 0 is left and 1 right, y 0 the rear and 1 the apron. Most come from the VPW table, whose playfield measures 952 by 2164 units, and are confirmed by the callouts of the three factory location drawings. Four kinds of part needed other evidence:

- Parts above the playfield whose drawing label is a box set aside in free space: photographs of one Pro from three directions, the factory flyer and a photograph of another machine place them. That covers the entries of the ramps, the spinner, the Energon targets, the left ramp's and the slingshots' domes, the Allspark cube, the sign lamps 53 and 55, the light at the top of Megatron (58) and flasher 28. For lamp 58 the position is the figure's head; the photographs do not show the lamp itself.
- General-illumination sockets: the drilled holes of a bare playfield place them. The photographed undersides of two Pros show 25 of the 29 lit; the other four, at the return lanes, rest on the factory drawing of the playfield bottom, the holes and the table.
- Coils and motors under the playfield: the drawing of the playfield bottom shows both slingshot coils, the launcher and the coil under Optimus Prime, and three photographs of the underside of one machine agree with it within 0.03. That last coil sits at about 0.45, 0.14, on the side of the foot at the left as the player sees it, and not at the middle of the figure.
- Parts no source draws individually: the trough and ball-trap contacts are spread along the drawn assemblies, the end switches of the ramp stand between the two switches that the photographs of the underside show on its motor, because nothing tells which is which, and the end-of-stroke contacts at the flipper pivots. Where the ramp's relay is mounted is not documented; its position is a projection onto the motor it switches, not a mounting place.

Thirteen positions are open and keep the record partial: the six bulbs of the back panel, which only one photograph shows; flashers 17, 20, 23 and 31; the exits of both ramps (switches 10 and 14); and the target in Optimus Prime's leg (switch 51). They keep the best place at hand, most of them the table's.

`reports/spatial/stern/transformers-pro-2011.md` lists every offset and every reason.

Two table details not to copy: the script drives the right-hand slingshot dome from output 26 and the left-hand one from 27, the reverse of the manual, and the table's lights for lamps 53, 55 and 58 and flashers 20 and 28 are pools of light on the playfield, not the bulbs.

## Author construction checklist

- Build the four-ball trough, shooter/manual plunger, auto launcher, Megatron four-ball stack/eject, Allspark eject, single orbit gate, motorized Optimus ramp with two limits, Optimus bash toy, Bumblebee captive-ball area, two flippers, three pops, two slings, spinner, both ramps, both orbits, top lanes, center lane, targets, and optional shaker.
- Bind every input, main output, lamp, GI 0, and DMD from the JSON; retain explicit unused channels and the physical Q4 exception.
- Preserve ball occupancy and endpoint causality. Do not replace the Megatron stack with a pulse-only toy or the Optimus ramp with a cosmetic animation.
- Use the proven VPX force, timing, and animation choices as starting values while keeping the service-manual wiring and physical edition boundary.

## Sources

- `manual.transformers-pro-le.2011`: official combined Stern manual, SHA-256 `9a4ff4cc3f5391bf730d226eb969c855c7c8c0f429c33e66d846d4069c7898b8`; Pro switch chart/locations, coil-flasher chart/locations, and lamp chart/locations are PDF pages 129/130, 131/132, and 133/134 respectively; the general illumination wiring is page 102.
- `vpx.transformers-pro-vpw-2.3.1`: known-working Pro script at revision `0c036bb61b4b4e8c778c37559f6795df8cd1521e`, SHA-256 `987b8cae80fbe6cb00c652507fba2eaf422afef8a57852a7e4c59d5b3f9e157b`.
- `vpx-table.transformers-pro-vpw-2.3.1`: the VPW Pro table 2.3.1, SHA-256 `e33eea31994e327bc11dec5348e66618f7713486680e302f3e87a7cbdde67469`, retained outside the repository.
- `photo.transformers-pro.pinside-1184` and `scan.transformers-playfield`: photographs of a Pro and a scan of the bare playfield, retained outside the repository with their addresses and hashes.
- `photo.transformers-pro.pinside-sale-207562`: three photographs of the underside of another Pro, retained outside the repository.
- `evidence.transformers-pro-drawing-callouts`, `evidence.transformers-pro-photo-cameras`, `evidence.transformers-pro-lamp-sockets` and `evidence.transformers-pro-underside`: the reads and checks behind the positions, under `tools/seeds/stern/`.
- `review.pinball-news.transformers.2011`: contemporaneous physical mechanism and edition-difference review.
- `pinmame.core.4ec52ff0ac13`: pinned SAM implementation and driver family.
