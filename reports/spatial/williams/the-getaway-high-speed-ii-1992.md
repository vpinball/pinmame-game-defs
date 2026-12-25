# The Getaway: High Speed II (Williams, 1992) spatial review

Status: partial. The retained table is thin (875 extracted files, a 39,497-byte script), so the factory location drawings, a scan of the bare playfield and owner photographs supply what it lacks.

The matching source is the retained known-working `Getaway, The - High Speed II v1.2.vpx` at SHA-256 `22e7257316dcb3c414f62a0543f6a68063e8f50524ad9559f1ff98bd38184efc`. The retained `vpxtool` extraction produced the embedded script at SHA-256 `4f91dbf71bf134b1113939a517900c27d87fa1a142109e79ad64306a40aeb78e`; that embedded stream is the runtime and causality authority. Exact playfield bounds are `left=0 top=0 right=964 bottom=2162`, and every canonical coordinate is x/964 and y/2162 rounded to at most six fractional places.

## Evidence decisions

- The embedded VPW-style script is the runtime address and causality authority; the Williams operations manual is the physical inventory, quantity, polarity, and wiring authority; pinned PinMAME owns controller topology; the retained table supplies geometry. The pinned driver source's own #define comment labels are treated with reduced authority for semantic device identity specifically, because the driver's own header comment states its author had no access to the physical machine and guessed most switch/solenoid labels from a photo and the rulesheet; its numeric public addresses remain real hardware regardless.
- The retained manual PDF carries an Adobe Acrobat Pro Paper Capture OCR text layer that is present but garbled for the multi-column wiring tables. Every printed table used here was read from rendered pages and transcribed into `external:pinmame-review-artifacts/getaway/manual-transcription.md`.
- The three location drawings were read callout by callout and fitted to the jet bumpers and to the corners and large holes of the bare playfield. 90 placements have a callout with a leader or a marked part; 90 lie within 0.07 of it under both fits. Numbers printed without a leader check nothing and are listed in the seed.
- The drawing itself places the three accelerator coils (25/26/28), their optos (81-83), the left-ramp opto (84). The table's triggers for 83 and 84 lay 0.15 and 0.11 from the drawn optos.
- The trough switches (56-58) are measured on photographs of the trough from below, each fitted to holes and slots of the bare playfield that enclose the trough. Levers 56 and 57 were read twice on three machines, the second time without sight of any coordinate, and every reading lies within 0.02 of the mean. Rod 58 was read twice on one photograph; another machine puts it within 0.03. The wire colours name 56 and 57, the parts list's leaf switch 58.
- Lamps 66 and 67 stand behind the sign over the left ramp, whose print names the left lens SUPER CHARGER and the right one RED LINE MANIA.
- The bare playfield has exactly nine 78-pixel lamp holes, and the drawing points exactly nine #89 callouts at the flashers (17 twice, 19, 21 twice, 22 twice, 23, 24). Seven leaders end on such a hole. Those of 19 and 24 end on the small hole beside it, but an underside photograph shows the flash sockets in the large ones.
- The three #906 bulbs of flashers 18, 21 and 23 sit under the domes on the Supercharger cover, at the centres of the table's dome meshes in the world-space export. The script's order of the domes is confirmed by an owner who ran the ROM's flasher test; two more owners name the left one 21 and the middle one Supercharger.
- Lamps 73-75 are the three bulbs of one raised traffic light, one above the other. They are projected onto the pivot of the table's lenses, about an inch in front of the bulb board. The drawing has one leader for the three, to the housing. The middle of the housing it marks lies 0.014 from that position, so it confirms the fixture, not a single bulb.
- The gear shifter (33/34) is a lever on the cabinet front and has no playfield position.
- Switches 31/32 (slingshots) and solenoid 54's causing pair (2/3, the ramp lift) are documented projections onto the mechanism object the retained script actually manipulates in the same event that sets the switch/solenoid state, not onto an unrelated placeholder.
- GI addresses 0 and 1 are both playfield-wired per the manual, and the retained script drives one shared 25-member collection for either. The ROM blinks them against each other when multiball starts. In recordings of that moment every pixel is fitted to the two strings' brightness, and a socket gets a string where at least three quarters of the light around it, out to 1.7 inches or halfway to the next socket, comes from one string on two machines, or on one machine and its wires agree. A machine is used only if it reads the traced sockets as their wires show; machine-3, filmed from low down, fails that and is left out. Machine-2 has added spotlights at the slingshots and is not used there.
- The harness run fixes which series is which string: string 2 goes dark first and string 1 0.125 s later. The two used recordings that show the first blink have 0.125 s and 0.130 s. The traced sockets, one on string 1 and three on string 2, agree without having been used for it.
- The socket in front of the right ramp (0.7990, 0.2992) has string 2's heavy white-orange pair on three machines (advertisements 64786, 49763 and 65351), read twice, and machine-1's recording agrees.
- Photographed machines differ in their G.I. wiring at some sockets. The front socket of the group left of the jet bumpers (0.2423, 0.2280) has string 1's heavy brown pair on ten machines (six clear, four probable) and string 2's heavy orange pair on two (one clear, one probable); seven more could not be read. Whether the difference is the factory's or a later repair's is not known. Of the other three sockets too few could be read: the back one has string 1 on two machines (one clear, one probable) and string 2 on two (both probable); the middle and the inner one each have string 1 on one and string 2 on two, all probable. The lower bulb of the left slingshot (0.2108, 0.7626) has string 2's orange and white-orange on 72683 and string 1's brown on 41176. All of these stay open whatever a recording shows. The machine of post 4309486 is not counted: its parts were moved to another playfield.
- At the jet bumper socket (0.5134, 0.2733) and the bank socket (0.4443, 0.2964) machine-1 reads string 1, machine-2 and machine-4 string 2. No photograph shows the wires of both ends, so whether these two vary too is open.
- The 128x32 DMD is backbox hardware, so its spatial record is a controlled `not_applicable` with both PinMAME core and manual provenance.

## Explicit projections

- pinmame.input.switch 31: Projected onto the Wall.LeftSlingshot collision wall's centroid: the retained script's LeftSlingShot_Slingshot handler pulses switch 31 on collision with this wall (vpmTimer.pulseSw 31), and no separate switch-31 trigger object exists.
- pinmame.input.switch 32: Projected onto the Wall.RightSlingshot collision wall's centroid; see switch 31.
- pinmame.input.switch 54: Projected onto the RampaMovil moving-ramp object, like solenoids 2 and 3; the factory drawing prints 54 at the same ramp lift, within 0.03. SolRampUp/SolRampDown set Controller.Switch(54) directly in code (RampaMovil.Collidable is toggled in the same Sub), matching the manual's own finding that the physical sensor is the B-12576 Ramp Lifting Mechanism's own microswitch (part 5647-12001-00, identical to the part this manual prints for switch 54) rather than a separate playfield object.
- pinmame.input.switch 55: Projected onto the Kicker.Drain object (the retained table's drain/outhole entry kicker): the cvpmBallStack class (bsTrough.InitSw 55,58,57,56) manages switches 55-58 internally with no individually named trigger object per address; Kicker.Drain is the one physically-modeled object at the outhole/drain position.
- pinmame.output.solenoid 1: Projected onto the sc_div Primitive, like solenoid 10: the assembly has one coil, whose power winding this is. The factory drawing points callout 1 at the diverter's pivot post.
- pinmame.output.solenoid 2: Projected onto the RampaMovil moving-ramp object's centroid: SolRampUp/SolRampDown directly toggle RampaMovil.Collidable and rotate the div_ramp flap in the same handler; there is no separate coil-plunger object modeled.
- pinmame.output.solenoid 3: Projected onto the RampaMovil moving-ramp object's centroid; see solenoid 2.
- pinmame.output.solenoid 4: Projected onto the postlock Primitive (the retained script's LockPost sub raises/lowers PosteArriba and repositions postlock.z in the same event).
- pinmame.output.solenoid 5: Projected onto the Wall.LeftSlingshot collision wall's centroid, the object the retained script's LeftSlingShot_Slingshot handler animates on the same event that pulses switch 31.
- pinmame.output.solenoid 6: Projected onto the Wall.RightSlingshot collision wall's centroid; see solenoid 5.
- pinmame.output.solenoid 8: Projected onto the retained table's literal Plunger1 object (near the left outlane, raw x=53.5 next to switch 25's raw x=53.3): the retained script's SolKickback handler calls Plunger1.Fire/Plunger1.PullBack directly, confirming this VPX Plunger-type object -- not the shooter-lane plunger -- is the kickback mechanism.
- pinmame.output.solenoid 9: Projected onto the Kicker.sw77 object, the same physical captive-ball saucer switch 77 senses.
- pinmame.output.solenoid 10: Projected onto the sc_div Primitive (the visible Supercharger loop diverter flap the retained script's SuperchargerDiverter handler rotates); the companion Wall29 collision wall shares the same mechanism.
- pinmame.output.solenoid 12: Projected onto the Trigger.ShooterLane position: the retained script's cvpmImpulseP plunger instance (plungerIM) is initialized against the ShooterLane object at the same physical shooter-lane location as switch 78.
- pinmame.output.lamp 73: One of three bulbs on one board in the raised traffic light, one above the other; all three are projected onto the pivot of the table's lenses, about an inch in front of the board.
- pinmame.output.lamp 74: One of three bulbs on one board in the raised traffic light, one above the other; all three are projected onto the pivot of the table's lenses, about an inch in front of the board.
- pinmame.output.lamp 75: One of three bulbs on one board in the raised traffic light, one above the other; all three are projected onto the pivot of the table's lenses, about an inch in front of the board.

## Counts

- Placements: 163
- Located input addresses: 48
- Located output bindings: 91
- Unresolved (no spatial key) input addresses: 0
- Unresolved (no spatial key) output bindings: 0
- Inputs with a controlled `cabinet_or_service` record: 18
- Inputs with a controlled `constant` record: 1
- Inputs with a controlled `dip_switch` record: 8
- Inputs with a controlled `internal_nonvisual` record: 3
- Inputs with a controlled `unused` record: 10
- Outputs with a controlled `cabinet_or_service` record: 6
- Outputs with a controlled `internal_nonvisual` record: 6
- Outputs with a controlled `unused` record: 2
- Outputs with a controlled `virtual` record: 14

## Promotion decision

This record stays `partial` with `coverage.missing = ["spatial_placement"]`. The string of about half the playfield G.I. sockets is open. Everything else is validated. The blocker in the JSON report names the pictures that would settle it.

## Retained evidence

- Drawing renders, callout readings and the playfield scan: `external:pinmame-review-artifacts/getaway/callout-check`; photographs: `pinside-underside-8353865`, `pinside-gallery`, `owner-photographs-2026-12-24`, `gameplay-video-2026-12-24` and `market-photographs-2026-12-25` beside it, each with a manifest.
- Extraction manifest `external:pinmame-vpx-sources/williams/the-getaway-high-speed-ii-1992/extracted-vpxtool.manifest.json`, 875 files.
- Human transcription of every printed table read from the rendered manual pages, SHA-256 `a450922126d99280fb9accedbe3c40cf00a70fde102ad541fb322b0521f0743f`.
