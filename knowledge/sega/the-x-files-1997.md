# The X Files (Sega, 1997)

Coverage: **author ready**. Every I/O address, controller binding, polarity, wiring detail, mechanism, driver variant and
playfield position is reconciled with its sources. No conflict is open.

## Identity and evidence

Sega's Whitestar machine of September 1997, model 46, IPDB 4137, OPDB `G4jPq-MQdlK`, designed by Rob Hurtado. The manual spells the name "The X-Files".

The five drivers of pinned PinMAME (`46e1a01a`) run on identical hardware: `xfiles` and the French `xfilesf` (3.03), `xfiles2` (2.04), `xfiles20` (2.00) and `xfiles304`, an unofficial
3.04 of 2023. The display ROMs of 3.03, 2.04 and 2.00 hold the same names for switches, lamps and coils. IPDB and PinMAME's source mention twelve co-branded machines sold by
Neiman Marcus, whose program shows a serial number; PinMAME has no driver for it.

- The Sega game manual (148 scanned pages) settles construction, wiring, parts and the factory location drawings.
- Nine harness runs of `xfiles` and one each of `xfiles2` and `xfiles20` settle runtime behavior. The ROM's own service tests name every coil, lamp and switch, and they agree with the manual's tables.
- One retained table, a VP10 version by Hanibal after Sliderpoint and JPSalas, supplies coordinates and corroborates the bindings, apart from the defects listed below. Its playfield picture is a scan of a bare production board.
- Pinned PinMAME settles the address topology. Photographs of several machines and of a stripped board confirm positions.

## Addresses a table author needs to know

- **Flippers.** Bind the left flipper to public 48 and the right one to 46; 47 and 45 are their drive states, not second coils.
- **Flipper buttons** are 84 (left) and 82 (right). PinMAME overwrites the end-of-stroke inputs 83 and 81 from the flipper outputs. Do not write them.
- **Public 15** is PinMAME's game-on state, not transistor Q15. All five drivers publish it.
- **Optos.** 15, 43-45, 46 and 47 all read 1 when something is in the beam: a ball at 15, 46 and 47, the cabinet's flag at 43-45.
- **Start state.** Four balls close 12, 13, 14 and 15, the cabinet stands at the top (43 at 1), the trap door is closed (40 at 0) and -3 (memory protect, coin door closed) is 1.
- **Trough opto 15.** With 12-14 at 1 and 15 at 0 the ROM believes that a ball is missing from the up-kicker. It fires Q1 again and again and searches with Q2, Q3, Q18, Q19 and the cabinet motor.
- **Unused inputs.** 10, 34 and 36 are not fitted, although the retained table writes them.
- **General illumination** is one relay at public 0, 9 for on and 0 for off. It switches 49 playfield sockets and two in the coin door.
- **No plunger.** The launch button (53, lamp 65) makes the ROM fire the auto launch Q2.
- **Flasher names** follow the side of the board, not the ramp. The two domes of 27, "LT RAMP", stand at the left and sit on the right ramp; those of 30 and 31, "RT RAMP TOP" and "RT RAMP BOT", stand at the right and sit on the left ramp.
- **Under-trough switches.** 41 is in the plastic trough from the file cabinet, 42 in the metal one under the trap door. The manual's assembly pages swap the names of the two harnesses.
- **Optional parts.** The coin meter (24), a European token dispenser (8) and the coin slots 2, 3 and 7.

## Ball paths and mechanisms

**Trough and launch.** Q1 lifts the ball at opto 15 into the shooter lane (16), and Q2 strikes it up the right side into the top arch. On an orbit shot the ROM energizes Q19 for 0.6 s after the first orbit
switch of the pass, 33 or 35: it raises a post that stops the ball above the top lanes 29-31, which lead to the three bumpers. At rest the post is down and the ball runs through to the other side.

**Hole at the right edge.** The lane at the right edge has an opening; a ball that falls in passes 39 and rolls to the super up-kicker.

**Super up-kicker (48, Q3).** Three troughs below the board end here: from the file cabinet over 41, from the trap door over 42, from the lane at the right edge over 39. Q3 throws the ball up through a metal
chute back onto the board. The ROM waits for the award to end, 0.8 to 8.7 s in the runs. It also fires Q3 once about 2.5 s after every launch, with nothing on 48.

**Left ramp.** The ramp starts at the left, passes gate 25, runs round the rear, curls down to gate 26 at the right and leads down the right side to the right return lane (61). On the way Q18 swings a flap. Energized, it
sends the ball onto a wire ramp that crosses the board to the right ramp, so the ball ends at the left return lane (58). In a run the ROM energized Q18 for 1.15 s right after 26.

**Right ramp.** It starts right of the file cabinet at gate 27, runs to the left along the rear, passes gate 28 and leads down the left side to the left return lane (58). Each shot adds a letter of F-B-I.

**Sneak-out holes.** The manual marks one beside each ramp, next to a wire gate without a switch near the first bend. It doesn't say more.

**File cabinet.** Motor Q21 turns a crank that moves the cabinet down and up through an opening of the board, always turning the same way. Optos 43 (top), 44 (middle) and 45 (bottom) tell the ROM where it is. In the runs:

- At the top the cabinet is a block that balls hit. A hit breaks beam 47, and the ROM starts the motor within 0.2 s.
- After the first hit it stops at 44, after the second one at 45. There the display says MULTIBALL READY, and the top drawer, a hinged door with a spring, stands at the board.
- The next ball runs into the cabinet, falls into the plastic trough and closes 41 and 48. The ROM runs the motor at once until 43 closes, ignoring 44 on the way, and throws the ball out 8.7 s later.
- Two more balls follow from the trough: FILE CABINET MULTIBALL with three balls.
- After a power-up with none of the three switches closed the motor ran, past 44, until 43 closed.

**Magnet.** Q14 is an electromagnet below the board in front of the cabinet, between the ends of beam 46. In multiball the ROM energized it for about 0.3 s right after beam 47 had been broken, on two of three hits. It catches the ball that
bounces back. Outside multiball it stayed off.

**Trap door.** A round lid right of the magnet, hinged at the rear. With F-B-I complete, the right ramp (28) made the ROM raise it with Q17, and the display said SHOOT TRAP DOOR!!!. The door closes 40 while it is up. A ball that
falls in passes 42, the ROM drops the door 0.2 s later, and an episode starts. Flasher 23 lights the trough under it.

**Mini loop.** A horseshoe lane round the back of the cabinet, with 37 at the left mouth and 38 at the right one. Only the first of the two scores.

**Alien.** A baby in a clear cylinder on the right ramp at the rear left, lit by lamps 66 and 68 under the lid. It doesn't move.

**Flippers.** One 22-1080 coil each. The CPU applies 50v DC for 40 ms, then 1 ms every 12 ms. An end-of-stroke switch repeats the 40 ms pulse if a ball pushes the bat back.

**Tilt.** The second closure of 56 tilted the game at the default setting: the general illumination went off, the flippers died and public 15 fell.

## Rules in short

From the factory's instruction card and the runs:

- At the start the player selects Mulder or Scully for secret power-ups.
- File Cabinet Multiball: hit the cabinet twice, then shoot the ball into it. In multiball each hit on the cabinet readies a jackpot, which the left ramp collects.
- "The Truth" Multiball: lit X shots, such as the mini loop, light the arms of the big X in the middle of the board.
- The right ramp spells F-B-I, which opens the trap door; the trap door starts an episode.
- The 3-banks raise jackpots: the left one the Truth jackpot, the right one the multiball jackpot.
- The letters E-B-E belong to the three top lanes.

## Defects of the retained table

- The bottom and the right bumper pulse each other's switches, 51 and 50.
- The trap door's flasher 23 is commented out.
- Trigger objects write the unused switches 34 and 36, and the drain pulses 10.

## Positions

Most parts stand at the centres of the table's objects where these agree with the factory drawings, and inserts and sockets at the holes of the bare board. Switches inside the troughs below the board are measured on the assembly
drawings, laid on the drawing of the whole board. The spatial report lists every page, its controls and the check of each part. Switch 39 and coil 18 rest on one drawing alone.

Coils are placed where they act, not at their bodies: flipper coils at the bats' pivots, the auto launch at the shooter lane switch, diverters at their flaps.

Six lamps stand above the board. Photographs of several machines settle their places:

- Left cabinet spotlight: a bulb in a cone reflector on a bracket, which can be turned about the bracket's screw. It stands differently on 2 machines, up to 0.077 apart; the limit is 0.025. The bulb at (0.33, 0.24) is the middle of these machines, and they stand 0.039 (machine 205776), 0.039 (machine 213717) from it. The placement is therefore not the bulb but the lamp's fixed mounting, a projection of the emitter: the screw that holds the left spotlight's bracket on its hexagonal post, at (0.29, 0.255), which doesn't move when the lamp is turned. Two readers put it up to 0.003 apart on 3 machines. Over every lens that the photographs' controls allow it lies up to 0.003 from the placement with the two readers' own points, which decides, and up to 0.006 with all reads moved the worst way at once. Machines 205776 and 213717 measure its height themselves; the others are taken at 122. The bulb lies 0.077 (machine 205776), 0.026 (machine 213717) from the placement. On machines 164821 and 182523 this lamp hangs on another, lower post and the screw of this one is bare; they are not used.
- Right cabinet spotlight: a bulb in a cone reflector on a bracket, which can be turned about the bracket's screw. It stands differently on 3 machines, up to 0.073 apart; the limit is 0.025. The bulb at (0.688, 0.285) is the middle of these machines, and they stand 0.034 (machine 196100), 0.010 (machine 205776), 0.039 (machine 164821) from it. The placement is therefore not the bulb but the lamp's fixed mounting, a projection of the emitter: the screw that holds the right spotlight's bracket on its tube spacer, at (0.751, 0.296), which doesn't move when the lamp is turned. Two readers put it up to 0.017 apart on 3 machines. Over every lens that the photographs' controls allow it lies up to 0.013 from the placement with the two readers' own points, which decides, and up to 0.023 with all reads moved the worst way at once. The bulb lies 0.077 (machine 196100), 0.074 (machine 205776), 0.062 (machine 164821) from the placement.
- Left lamp in the alien's cylinder: the lamp itself doesn't turn. Its socket hangs under the opaque lid of the alien's cylinder on a screw through the lid, and the bulb lies flat below the lid beside that screw. The point that is read and placed is the screw, a projection of the hidden bulb. It was measured on 5 machines, up to 0.018 apart; the limit is 0.025. The place (0.174, 0.077) is the middle of these machines, and they stand 0.006 (machine 164821), 0.001 (machine 205776), 0.004 (machine 196100), 0.012 (machine 213717), 0.004 (machine 219311) from it. The cylinder stands on one bracket: on a photograph of a sixth machine (market ad 142884) it leans, and the screws lie about 0.05 farther to the rear, so that machine is not used. Nor is the one low view of machine 180654, in which 10 units of height move the place by 0.018; at the height 400 it puts both screws up to 0.015 nearer the front. So its own place counts. Over every lens that the photographs' controls allow it lies up to 0.015 from the placement with the two readers' own points, which decides, and up to 0.025 with all reads moved the worst way at once. Machines 164821 and 205776 measure its height themselves; the others are taken at 400.
- Right lamp in the alien's cylinder: the lamp itself doesn't turn. Its socket hangs under the opaque lid of the alien's cylinder on a screw through the lid, and the bulb lies flat below the lid beside that screw. The point that is read and placed is the screw, a projection of the hidden bulb. It was measured on 5 machines, up to 0.016 apart; the limit is 0.025. The place (0.227, 0.077) is the middle of these machines, and they stand 0.001 (machine 164821), 0.006 (machine 205776), 0.006 (machine 196100), 0.010 (machine 213717), 0.003 (machine 219311) from it. The cylinder stands on one bracket: on a photograph of a sixth machine (market ad 142884) it leans, and the screws lie about 0.05 farther to the rear, so that machine is not used. Nor is the one low view of machine 180654, in which 10 units of height move the place by 0.018; at the height 400 it puts both screws up to 0.015 nearer the front. So its own place counts. Over every lens that the photographs' controls allow it lies up to 0.012 from the placement with the two readers' own points, which decides, and up to 0.022 with all reads moved the worst way at once. Machines 164821 and 205776 measure its height themselves; the others are taken at 400.
- Left dome on the file cabinet: a bulb under a fixed dome on the top of the file cabinet, which moves up and down with the cabinet but not sideways. The point is the middle of the dome's body. It was measured on 3 machines, up to 0.013 apart; the limit is 0.025. The place (0.473, 0.221) is the middle of these machines, and they stand 0.004 (machine 196100), 0.007 (machine 205776), 0.006 (machine 219311) from it. So its own place counts. Over every lens that the photographs' controls allow it lies up to 0.009 from the placement with the two readers' own points, which decides, and up to 0.014 with all reads moved the worst way at once.
- Right dome on the file cabinet: a bulb under a fixed dome on the top of the file cabinet, which moves up and down with the cabinet but not sideways. The point is the middle of the dome's body. It was measured on 3 machines, up to 0.008 apart by the second reader and 0.007 by the first; the limit is 0.025. The place (0.513, 0.22) is the middle of these machines, and they stand 0.003 (machine 196100), 0.002 (machine 205776), 0.004 (machine 219311) from it. So its own place counts. Over every lens that the photographs' controls allow it lies up to 0.008 from the placement with the two readers' own points, which decides, and up to 0.012 with all reads moved the worst way at once.
