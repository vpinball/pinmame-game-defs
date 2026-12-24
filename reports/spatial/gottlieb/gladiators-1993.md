# Gladiators (Gottlieb, 1993) spatial review

Status: observed. The machine record stays `partial` at `machines/partial/gottlieb/gladiators-1993.json`; its spatial dimension stays open because of the 7 spatial blockers below.

The geometry source is the retained `Gladiators (Premier 1993) v1.1.1 VR.vpx`, a VR edit of Kiwi's VPX v1.1.1, SHA-256 `b2925083424e053ebf9149657301b4358ef5448008ba41f3fd7e747c1d126ef9`. Its embedded script (SHA-256 `0c8c67f2e39b62597bc4b067fd9b1fb092a402deba8e673067b877d718f2380f`) binds every controller address exactly as the pinned known-working v1.1.1 script does. Bounds are `left=0 top=0 right=952 bottom=2162`; every coordinate is x/952 and y/2162, rounded to at most six places. `evidence/excerpts/gottlieb.gladiators.1993/vpx-table-objects.md` lists each placed object, its coordinate and the script lines that bind it, and the curator's `verify_retained_table` re-derives every coordinate from the retained extraction and OBJ export.

## Evidence decisions

- A placement is the table object the script binds to the address: a trigger, target, spinner, gate, kicker, bumper or slingshot wall for a switch, the `l<n>` light `UpdateLamps` fades for each lamp, the light under each flasher dome, the object a coil moves or kicks from, and each G.I. bulb light `GIRelay` switches.
- Primitives whose stored position is not the part's centre (the kicking targets, the catapult ramp and the billboard LED bulbs) are placed at the centre of their world-space mesh from `vpxtool export obj --units vpu`.
- Sensors and coils with no table object of their own are documented projections onto their own mechanism's object.
- Backbox and cabinet devices take controlled `not_applicable` records: the six lightbox lamps, the four backglass flashers 8, 9, 22 and 24 (whose bulbs photographs show on the lightbox insert panel), the credit-button lamp, the lightbox and game-over relays, the shaker motor, the knocker, the coin meter, the cabinet and flipper-button switches, the test inputs and the DMD.
- 97 placements are validated against the machine's own printed SWITCH LOCATIONS card. A reader without table data read its inserts, domes and switch parts; each placement lies within 0.02 normalized of its own drawn part, with every insert measured by a fit on all the others (largest offset 0.0149). The card shows where an insert is, not which lamp lights it; that comes from the ROM's names and the script.

## Explicit projections

- Switch 30: Projected onto the catapult ramp (Primitive RMotor, world mesh centre), the moving rail the script turns about its top end and whose home step writes this switch (.AddSw 30, 0, 0); the sensor has no object of its own.
- Switch 33: Projected onto the ball release (Kicker BallRelease), the trough exit the script's four-ball stack kicks from; the script keeps the trough as a virtual stack and has no object for this switch.
- Solenoid 4: Projected onto the left kicking target it drives (the script's KickingT primitive, which it swings on the target's hit); the coil has no object of its own.
- Solenoid 5: Projected onto the right kicking target it drives (the script's KickingT primitive, which it swings on the target's hit); the coil has no object of its own.
- Solenoid 6: Projected onto the left hole the script ejects from; the coil has no object of its own.
- Solenoid 7: Projected onto the top hole the script ejects from; the coil has no object of its own.
- Solenoid 10: Projected onto the bank's middle drop target; the reset coil sits below the bank and has no object of its own.
- Solenoid 11: Projected onto the center upkicker the script lifts the ball from; the coil has no object of its own.
- Solenoid 12: Projected onto the right upkicker the script ejects from; the coil has no object of its own.
- Solenoid 23: Projected onto the catapult ramp its motor turns; the relay and motor have no object of their own.
- Solenoid 28: Projected onto the trough exit the script releases balls from; the coil has no object of its own.
- Solenoid 29: Projected onto the outhole kicker the script receives drained balls on; the coil has no object of its own.

## Counts

- Placements: 153 (observed 56, validated 97)
- Located input addresses: 30
- Located output bindings: 105
- Inputs with an omitted spatial key: 0
- Outputs with an omitted spatial key: 3
- Inputs with a controlled `cabinet_or_service` record: 14
- Inputs with a controlled `unused` record: 63
- Inputs with a controlled `virtual` record: 1
- Outputs with a controlled `cabinet_or_service` record: 16
- Outputs with a controlled `unused` record: 4
- Outputs with a controlled `virtual` record: 4

## Excluded table objects

- Bulb<n>a Light doubles of the G.I. bulbs, and Bulb8T15, Bulb8T25 and Bulb8T35 beside the drop targets: Bulb1-Bulb19, the members with a bulb mesh, are the placements
- giB1-giB3 and LR1-LR3 Light objects, which model no bulb
- Flasher sprites: fgit, the f<n> lamp and flasher overlays, and f19-f21; a sprite is a render helper, not a socket
- The l197a companion light the script fades with l197, and the LEDR primitives of the apron LEDs, which sit at their l<n> lights
- VR room, cabinet and backbox objects

## Blockers

- Right Horseshoe opto 81: the switch card prints its number near the left ramp's exit without drawing a sensor, and the left ramp or the rear sign hides that part of the loop in every photograph found. A photograph of the rear left corner with the left ramp off, or the manual's parts pages, would settle it.
- Left Horseshoe opto 80 and Left Ramp #1 opto 90: the card draws one bracket with two sensor boxes and one pair of screws at the left ramp's turn, and prints both numbers there. It does not show which sensor is which, so the table's positions stay observed. The same photograph would settle them.
- Switches 10, 11, 15, 21, 25, 30, 32, 33, 35, 91, 95, 100, 101 and 104, the outhole 23 and the coils that share those parts: the card prints the number without a part it clearly names, so nothing checks the table's position. Photographs show the catapult's home switch (30) at the rear of the catapult, not at the ramp's centre where it is projected.
- Lamps 27, 30, 31, 32 and 37 are missing from the card or drawn at an earlier place, and it does not draw the left billboard's lamps 94-97.
- Solenoid 31 (Tilt Relay, playfield G.I.): the 19 placements are the bulb lights the table's GIRelay switches. Their number is not the machine's: a photographed pop bumper holds a bulb and the rear light strip ten small sockets that the table lacks, and no source names their circuit.
- Lightstrip flashers 19-21: the photographed strip has three flash sockets, but not where the strip's ends sit or which socket is #1.
- Spinner flasher 18, plunger gate 13 and ramp motor relay 23 have no part on the card to check them against.

## Promotion decision

Every controller address is enumerated with a semantic disposition taken from the ROM's own service tests, the mechanisms are covered, and polarity is settled for every switch by the read path, the ROM's Switch Matrix Test and the known-working script. Promotion to `author_ready` is refused because the placements named above still rest on one community table's geometry and the light strip is unplaced, so `coverage.missing` is `["spatial_placement"]`. The instruction manual's location drawings, or photographs of the rear of the playfield with the ramps off, would close the gap.
