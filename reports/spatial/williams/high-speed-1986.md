# High Speed (Williams, 1986) spatial review

Status: validated. The physical machine record is `author_ready` at `machines/author-ready/williams/high-speed-1986.json`.

The matching source is the retained known-working `High Speed (Williams 1986).vpx` at SHA-256 `f57801a428f78f85b6cd40f4e47a74bd8e063227355d26ec4f15ef7f11d78af1`. The retained vpxtool extraction produced the embedded script at SHA-256 `149cab01a1fbe7657ffae87f72fa6982ed631653627b938186d5d8ed893195eb`; that embedded stream is the runtime and causality authority. Exact playfield bounds are `left=0 top=0 right=952 bottom=1974`, and every canonical coordinate is x/952 and y/1974 rounded to at most six fractional places. The y bound of 1974 is much shorter than the 2115-2594 of the later machines curated in this project, which is what a mid-1980s playfield measures.

## Evidence decisions

- The embedded VPX script is the runtime address and causality authority; the Williams instruction manual is the physical inventory, quantity, wiring and location authority; pinned PinMAME owns controller topology and the System 11 address-space rules; the retained table supplies geometry, but only where the manual's own numbered locations drawings agree with it.
- That last qualification matters on this machine. The retained table binds switch 34 to the rightmost jet bumper and switch 35 to the lowest, which is the opposite of both of the manual's own numbered locations drawings; the coordinates recorded here follow the manual, and the disagreement is disclosed on all three bumper switches.
- The Ramp Stoplight bulbs (lamps 42-44) are measured on the lamp drawing, because the table does not model them where the manual draws them: its Lights for them are parked off-table and its stoplight toy stands in front of the drawn housing. The drawing's own round inserts and star rollovers fix the page to the playfield, the housing outline is measured side by side, and the B-10921 assembly drawing's bulb spacing places the three sockets across it. Physical photographs corroborate the box, its red-amber-green order from left to right and where it stands.
- System 11 has no separate GI address space: general illumination is one ordinary solenoid address (11). High Speed has one GI relay where Whirlwind has two, and the Power Wiring Diagram feeds every GI string through it. Its playfield placements are the bulb Lights of the table's one GI collection, which the script drives from solenoid 11, with render doubles collapsed onto one bulb; the table's grouping gives no quantity.
- High Speed declares no A/C select relay (`sxx.muxSol = 0`) and no sound-overlay board (`hw.gameSpecific1 = 0`), so the platform's 25-32 alias bank and 37-44 overlay range are both enumerated as unpopulated rather than mapped to devices. This is the largest single difference from the project's other System 11 machine.
- Switches 9-12 (outhole and trough), 37/38 (flipper lane change) and 49/50 (slingshot scoring) have no object of their own in the retained table and are documented projections onto their own mechanism's retained object; switches 39 and 47 take their coordinates from two unbound triggers whose positions are corroborated by the manual's own upper-above-lower ordering in each hideout lane.
- Cabinet and backbox devices get controlled `not_applicable` records rather than coordinates: the eight cabinet switches, the four diagnostic buttons, the Country jumper, the police-light relay, the insert-board flashers, the knocker, the coin-lockout relay, the three backglass lamps and all six displays.
- The police beacon is backbox hardware. Both the Solenoid Table's Playfield/Cabinet column and the Solenoids/Flashers parts list say so explicitly, so it takes a controlled `not_applicable` record despite being the machine's signature device.

## Explicit projections

- Switch 9: Projected onto the Drain kicker (Kicker.Drain, table object centre): the outhole switch has no dedicated VPX object because the retained script's cvpmBallStack helper manages it abstractly (bsTrough.InitSw 9,12,11,10) and Drain_Hit is what feeds the stack. The manual's own switch-locations drawing puts switch 9 at the left end of the outhole/trough tube.
- Switch 10: Projected onto the BallRelease kicker (Kicker.BallRelease, table object centre): the three trough positions have no individual VPX objects, the retained script managing all four trough switches through one cvpmBallStack against the single BallRelease exit kicker (bsTrough.InitKick BallRelease,90,10).
- Switch 11: Projected onto the BallRelease kicker (Kicker.BallRelease, table object centre); see switch 10.
- Switch 12: Projected onto the BallRelease kicker (Kicker.BallRelease, table object centre); see switch 10.
- Switch 37: Projected onto the left flipper's own assembly (Flipper.LeftFlipper, table object centre). The Lane Change switch is item 2b of the C-9952-R Flipper Base/Lane Change Assembly, mounted below the playfield as part of that assembly, and the manual's own switch-locations drawing places callout 37 at the left flipper. The retained script never drives this address; it drives public 84 through S11.VBS, which core_updateSw copies here.
- Switch 38: Projected onto the right flipper's own assembly (Flipper.RightFlipper, table object centre); see switch 37, with callout 38 at the right flipper.
- Switch 39: Taken from the retained table's Trigger.sw39, an object with no _Hit handler anywhere in the script. It is used rather than discarded because three things agree: its name matches this address, it sits directly above Kicker.LKick which the script does bind to switch 40 (bsLeftLock.InitSaucer LKick,40), and the manual's own switch-locations drawing draws callout 39 above callout 40 in the same left ball chute.
- Switch 47: Taken from the retained table's Trigger.sw37, whose name is a misnomer -- switch 37 is the left flipper's Lane Change switch at the bottom of the playfield, and this object sits high on the right side. It is the exact mirror of Trigger.sw39: it lies directly above Kicker.RKick, which the script binds to switch 48 (bsRightLock.InitSaucer RKick,48), and the manual draws callout 47 above callout 48 in the right ball chute. The coordinate is therefore derived from the mirror geometry of the right hideout lane plus the manual's own ordering, not from the object's name.
- Switch 49: Kicker (slingshot) scoring switch, projected onto the centroid of its own slingshot wall's four drag points (Wall.LeftSlingShot), the assembly the switch is part of; the script's LeftSlingShot_Slingshot handler is what pulses this address.
- Switch 50: Kicker (slingshot) scoring switch, projected onto the centroid of Wall.RightSlingShot's four drag points; see switch 49.
- Solenoid 1: Projected onto the Drain kicker (Kicker.Drain, table object centre): the outhole kicker coil has no separate actuator object, the retained script routing it through bsTrough.SolIn.
- Solenoid 3: Projected onto the eject-hole saucer's own kicker object (Kicker.sw16, table object centre), the object the retained script initialises as the saucer (bsSaucer.InitSaucer sw16,16,96,5).
- Solenoid 5: Placed at the centre of the single elongated flasher lens the manual's own solenoid-locations drawing gives item 5, taken from Light.F105. The retained table models that lens with three lights: a co-located bulb/glow pair (F105/F105b) at the centre plus F105c and F105d offset about (43.5, -28.5) either side of it. Because the manual draws one lens with one leader line, this is one device location, not three.
- Solenoid 6: Placed at the centre of item 6's elongated lens (Light.F106); see solenoid 5 for the derivation.
- Solenoid 7: Projected onto the left hideout's own kicker object (Kicker.LKick, table object centre), the object the retained script binds to switch 40 and ejects with bsLeftLock.SolOut.
- Solenoid 8: Projected onto the right hideout's own kicker object (Kicker.RKick, table object centre); see solenoid 7.
- Solenoid 13: Projected onto the retained table's left ramp-gate object (Wall.Diverter1, four-drag-point centroid). The manual's Ramp Gate Assembly D-10884 parts list has one coil, one drive arm, one drive link and one gate (C-10888), and the assembly appears once in the Playfield Parts list, so there is one physical gate; the retained table splits it into two gate objects that its single Divert handler moves together, the second at normalized (0.666716, 0.017356). The left object is used as the anchor.
- Solenoid 14: Projected onto the left outlane kickback's own plunger object (Plunger.Plunger1, table object position), which the retained script's SolKickback handler fires.
- Solenoid 17: Projected onto the centroid of its own slingshot wall's four drag points (Wall.LeftSlingShot); the kicker coil and its scoring switch 49 are the same assembly.
- Solenoid 18: Projected onto the centroid of Wall.RightSlingShot's four drag points; see solenoid 17.
- Solenoid 22: Placed at the two Light members of the two Flupper flasher assemblies the retained script drives for this address (Light.Flasherlight5 and Light.Flasherlight6). Their dome base and lit primitives (Flasherbase5/6, Flasherlit5/6) are parked off-table at raw x about -2000, so only the lights carry usable coordinates; both sit along the top edge of the playfield, matching the manual's own item-22 callout to a slot along the top edge.

## Drawing measurements

Seed `tools/seeds/williams/high-speed-1986-callouts.json` (SHA-256 `17d201cbe65f718d728023e6c9574998504cf84ae37621ca022f5063a8a3e223`). The lamp drawing's control fit uses 19 controls, RMS 0.0025 and worst leave-one-out 0.0063 normalized; the page checks no placement. Every measurement lies inside the convex hull of the page's controls.

- `lamp.matrix-42.emitter`: lamp 42, drawing pixel (1047.7, 791.3), (0.153, 0.183); corroborated by the physical photographs. Table: not modelled at the drawn position: Light l42 is parked at raw x about -2237.
- `lamp.matrix-43.emitter`: lamp 43, drawing pixel (1081.4, 787.0), (0.19, 0.181); corroborated by the physical photographs. Table: not modelled at the drawn position: Light l43 is parked at raw x about -2237.
- `lamp.matrix-44.emitter`: lamp 44, drawing pixel (1115.2, 782.6), (0.228, 0.178); corroborated by the physical photographs. Table: not modelled at the drawn position: Light l44 is parked at raw x about -2237.

## Lamp 40's two sockets

Seed `tools/seeds/williams/high-speed-1986-lamp-40.json` (SHA-256 `a87ad3e7a27ec587a26906b395825c7ecf4c6655ed5c2c9d340a1e3fbab5a1b5`). The bare board's photograph is fitted to the table through 20 round insert holes, worst leave-one-out 0.0063 normalized. 10 screws and insert corners seen on both boards carry the wired board onto it, worst leave-one-out 9.3 pixels of the bare board's photograph (0.005 to 0.008 normalized); leaving out any one of them moves a socket by at most 0.0006 normalized. Both sockets lie inside both sets of controls. The strip socket stands over the insert's wide end; the side socket's mouth is at the insert's long edge and points into it. Its bulb is out of sight, so its placement is a projection: the middle of the stretch from the mouth, (0.444319, 0.335435), along the barrel to the insert's opposite edge, (0.453542, 0.329198). With the reading error included, no point of that stretch is further than 0.0114 from the placement. The sockets stand above the board, so the camera shifts them: the 3 sockets of lamps 22-24, read on the same photograph, land up to 0.0151 from their own inserts, as one camera position explains to 0.0023. At the side socket, nearer the point below the camera, that height gives 0.0085. Estimated error, taking those three sockets to stand over the middles of their inserts: 0.0222 for the side bulb, 0.0118 for the strip socket. The side bulb stands over the insert it lights, no corner of which is further than 0.0462 from the placement as the insert is fitted to the table. With that fit's worst leave-one-out error added, its bound is 0.0525.

- `lamp.matrix-40.emitter`: read at pixel (768, 835) of the wired board, (0.48038, 0.339397), 0.94 of the way from the insert's tip to its wide end, 0.0061 off its middle line.
- `lamp.matrix-40.emitter.2`: computed from its position, not read: pixel (716.9, 860.4) of the wired board, (0.448931, 0.332317), 0.46 of the way from the insert's tip to its wide end, 0.0 off its middle line.
- The table's single Light L40 is at (0.467318, 0.338833), between the two.

## General illumination

Solenoid 11, the relay; SolCallback(11) = PFGI, which drives the GI collection inverted. Routing: Power Wiring Diagram (printed page 47): the relay's two contact sets feed every GI string, playfield, cabinet and backbox, and the diagram draws no second GI circuit. Lights within 30 table units of each other are render doubles of one bulb; the member that shows its own bulb mesh is kept, then the smallest falloff radius. 28 sockets; the nearest two kept apart are GI_23 and GI_28, 35.5 units. 34 members draw no bulb and make no socket; GI_45 is listed twice. Quantity: none asserted: the table's grouping is not the machine's wiring, and the manual prints no GI bulb inventory.

- `GI_Bumper_1` (0.465947, 0.102135)
- `GI_Bumper_2` (0.655277, 0.138568)
- `GI_26` (0.97479, 0.162445)
- `GI_22` (0.702413, 0.176474)
- `GI_42` (0.822304, 0.193033)
- `GI_Bumper_3` (0.496096, 0.201386)
- `GI_18` (0.156634, 0.214862)
- `GI_30` (0.972924, 0.222157)
- `GI_10` (0.033613, 0.234718)
- `GI_19` (0.550818, 0.249216)
- `GI_55` (0.05042, 0.279635)
- `GI_27` (0.916667, 0.293144) (absorbs GI_7)
- `GI_8` (0.237395, 0.309017)
- `GI_23` (0.866371, 0.370299)
- `GI_28` (0.895415, 0.381602)
- `GI_56` (0.073529, 0.423506)
- `GI_54` (0.872627, 0.432849)
- `GI_57` (0.138655, 0.453901)
- `GI_16` (0.081746, 0.498109)
- `GI_60` (0.861811, 0.551728) (absorbs GI_15)
- `GI_13` (0.049463, 0.573771)
- `GI_61` (0.884221, 0.591805) (absorbs GI_14)
- `GI_4` (0.17869, 0.671719)
- `GI_3` (0.732867, 0.672109)
- `GI_11` (0.696374, 0.739188)
- `GI_12` (0.216431, 0.742696)
- `GI_53` (0.698179, 0.803107) (absorbs GI_2)
- `GI_9` (0.213585, 0.804458) (absorbs GI_1)

## Counts

- Placements: 154
- Located input addresses: 43
- Located output bindings: 79
- Outputs with an omitted spatial key: 0
- Inputs with a controlled `cabinet_or_service` record: 15
- Inputs with a controlled `dip_switch` record: 1
- Inputs with a controlled `unused` record: 18
- Outputs with a controlled `cabinet_or_service` record: 7
- Outputs with a controlled `virtual` record: 28

## Blockers

None.

## Promotion decision

Every controller address is enumerated and given a semantic disposition, every printed wiring detail is recorded, and the whole mechanism inventory is covered. Polarity is not a gap on this machine: `hsGameData`'s `wpc` struct is zero-initialised by its own `{{0}}` positional initializer so `wpc.invSw` is entirely unset and PinMAME normalizes no address, and the manual documents no opto and no normally-closed matrix switch anywhere -- no row of the Switches parts list carries an opto part number or is printed blank, and neither copy of the Switch-Matrix Table has an opto legend or a single shaded cell.

Every located placement is validated: the three Ramp Stoplight sockets through the lamp-drawing measurement and the photographs, lamp 40's two sockets through photographs of two playfields from below, and the general-illumination relay's playfield sockets through the table's bulb Lights and the Power Wiring Diagram's single-relay routing. The Power Wiring Diagram's flipper circuits settle which button fires the upper-right flipper (the right one, through a second contact), so that conflict is gone. The coin-lockout relay's two printed part numbers stay recorded but do not block: nothing a recreation consumes depends on them. Unresolved conflicts: 0. The record is promoted to `author_ready` with nothing missing.

## Retained evidence

- Retained vpxtool extraction, 1712 files.
- Manual reading log with the verified page offset and the questions the manual does not answer, SHA-256 `7ec30ad943a45cf4407cc0ce6001c6dad1b6f5eaf28c7420f349cd531551aa98`.
- VPX script/geometry cross-reference, SHA-256 `58b98d92fc633c8b5ef2f02adda885d8195a2d63dc76cd018041a338fb7f2c0f`.
- Lamp-drawing fits, housing measurement and overlay: `high-speed-1986/callout-check`, manifest SHA-256 `f9e6965041f135a2432b5bb17c33c89d93a5ddd225b8f8dad877f49c49c1fd7d`.
- Physical photographs: `high-speed-1986/physical-photos`, manifest SHA-256 `aef01aca68c2676434a0532f01b999f768e0b77946b592a2a6c4b42b22a7fe8d`.
- Photographs of the lamp 40 sockets: `high-speed-1986/lamp-40-photos`, manifest SHA-256 `16ca3fa7c665a0a989af414ef0ce7715ebfd4058dbfe604983266b76d707dea0`.
- 13 transcribed excerpts and 10 rendered manual crops under `evidence/excerpts/williams.high-speed.1986/`.
