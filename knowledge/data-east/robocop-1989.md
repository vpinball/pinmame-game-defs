# Data East RoboCop (1989)

Machine definition: `machines/partial/data-east/robocop-1989.json`

## Identity and drivers

Pinned PinMAME publishes three drivers for the one physical machine: root `robo_a34` (3.4) and clones `robo_a30` (3.0) and `robo_a29` (2.9). All three share one `INITGAMES11` block and the same sound ROMs, so they run identical hardware. The ROM library holds `robo_a34` and `robo_a30`; both were walked through the ROM's own service tests and print the same names in the same order. `robo_a29` is not held and was not run.

`INITGAMES11(robo, GEN_DE, de_dispAlpha3, FLIP1516, SNDBRD_DE1S, S11_LOWALPHA, 0)` sets generation `GEN_DE` (`0x1000`), two 16-character alphanumeric rows, `hw.flippers = FLIP1516`, `hw.display = S11_LOWALPHA`, no `gameSpecific1` flags (so no `S11_MUXDELAY`), an empty special-solenoid switch table and `sxx.muxSol = 10`.

## Controller contract

- Inputs: service buttons -7 (Black, Step) and -6 (Green, Forward/Reverse), CPU jumper J8 (PinMAME: W7) at DIP 0, matrix 1-64 and PinMAME's flipper column 81-88.
- Outputs: lamps 1-64 and public solenoids 1-50.
- Solenoid 10 is the A/B relay K1. The eight L/R pairs share a driver: L01-L08 publish at 1-8 and R01-R08 at 25-32. Only R01-R06 carry coils. 31 and 32 are `unused`: pins 2 and 1 of PPB connector J2, where their branches end, have no wire. PinMAME still publishes state there, the driver bits of the fitted L07 and L08 flash lamps whenever K1 is energized. Ignore it.
- Solenoid 11 is the G.I. relay; 23 is Game On; 24 and 33-44 are unused; 45-48 are synthetic flipper winding states; 49 is a simulation shooter; 50 is reserved.
- Public 17-22 are the six switch-triggered special solenoids. The Left, Center and Right Turbo Bumpers (printed SP4, SP2 and SP1) are 17, 18 and 19, the Left and Right Slingshots (SP3, SP5) 20 and 21, and the unfitted SP6 is 22 (`unused`). **These addresses always read 0.** On the CPU board only the switch and the enable line reach a coil's gate, so the wiring gives the coils no public address; the order is a convention of this project, taken from Data East's later REV.B board (docs/PLATFORMS.md). The program sets the PIA lines that PinMAME would publish to inputs at start-up and never writes them again; and `sxx.ssSw` is empty. An earlier version of this record had the order 17 right bumper, 18 left slingshot, 19 left bumper, 20 unfitted, 21 right slingshot, 22 center bumper. So a recreation fires the bumpers and slingshots from its own switch events.

Every matrix switch rests open. The ROM's Active Switch test reads NONE with all public switches at 0 and names each switch as it closes, so `normally_closed` is false for all of them.

The Forward/Reverse button stays up or down. Up is Forward: its contact is closed and public -6 is 0. Down is Reverse: the contact is open and -6 is 1. The cabinet wiring diagram prints FOR (CLOSED) and REV (OPENED), the CPU board and the interrupt routine turn a closed contact into the same flag that public 0 sets, and in the retained runs one press, to 1, lets Step enter the diagnostics, which the manual gives for Reverse. The diagnostics need -6 at 1; stepping forward through them needs 0. The memory-protect switch on the coin door is not a PinMAME input.

FLIP1516 makes `core_updateSw` copy the cabinet buttons into 15 and 16 on every update: left button 84 into 15, right button 82 into 16, fabricating 47/48 and 45/46 from them. **A recreation drives 82/84, never 15/16.** The ROM's Switch Test names the held left flipper key LEFT FLIPPER at 15 and the right RIGHT FLIPPER at 16. The manual prints the flippers' Instant Info and EOS contacts there; PinMAME models no EOS on this platform, so the label follows what a consumer receives.

## Names

The manual's matrix, its part list, the ROM's own tests and the coil schematic name a few devices differently. Each set denotes one device, so none is a conflict:

- Switch 17: matrix and ROM Laser Kick, part list Left Outlane — the left-outlane rollover in front of the kickback.
- Switch 28 / coil 27: matrix Left Eject, ROM MID EJECT, schematic Middle Eject — the upper-left saucer (location drawing R03).
- Switch 29 / coil 28: matrix Center Eject, list and ROM Top Eject, schematic Ball Guide Eject — the top saucer (R04).
- Coil 26: schematic Trough, ROM SHOOTER LANE — the trough eject into the shooter lane.

## Wiring

The ROM's Switch Test and Lamp Test print each address's wire code on the Player 3/4 row. Every code matches the manual's matrix headers: switches return 91-98 and drive 51, 52, 53, 54, 50, 56, 57, 58 by column; lamps return 21, 20, 23-28 and drive 41, 42, 43, 40, 45-48. Coil Auto prints each driver's bank code, L01-L08, 09-16 and R01-R08.

## Flash lamps

The coil location page has a separate `Backbox Flash lamps` inset of nineteen bulbs. Together with the schematic's bulb counts, it gives each flash output's split: 1 has 3 backbox + 1 playfield, 3 has 2 + 1, 4, 5 and 6 have 1 + 1 each, 7 has 3 + 1, 9, 12 and 13 have 2 + 2 each, 14 and 15 have 1 + 3 each, and 2 and 8 are one playfield bulb each. Every output's total matches its schematic row. The playfield callouts agree with the table's flash objects: the L01-L06 ladder up the right center, 09 and 12 in the center, 13 lower right, 14/15 alternating up the right ramp, L07 at the left and L08 at the top left.

L01-L06 stand in the ladder at the right center, each on one bracket with the matrix lamp of the same step. L07's playfield lamp is the red dome on the left ramp. L08, Top Left, is one No.906 on the left ramp behind the decal of the police car: on an owner's loose ramp its socket has the violet and grey wire that the schematic leads there. Machines differ. One owner found no socket on the ramp and has one on the blue plastic below ED-209, and two others have both.

The coil part chart lists six 23-800 coils while the schematic draws seven (Vertical Up Kicker, Laser Kick and SP1-SP5). Both readings are kept in the excerpt.

## Lamps

Lamps 41-43 (Back Panel Red, Yellow, Green) are on the upright panel at the rear of the playfield, from right to left; `y` is the board's rear edge. The retained table draws them on the apron; those are presentation proxies. The manual's drawing does not show lamps 44, 63 or 64. 63 and 64 are the red lamps in the tips of ED-209's guns, left and right, listed as `Red Mini Lamp - ED 209 (2)`. Lamps 47 and 48 share the one insert on the figure's waist, between the slingshots, with a green and an orange cap below it. Lamps 52-55 stand in holes below the ball guides of the top lanes. Lamp 56 is unused.

The general illumination of the playfield has 29 sockets: 26 below holes in the board and one in each turbo bumper.

## Retained-table defects

These are bugs in the retained table, not facts about the machine:

- Its right turbo bumper (Bumper3) pulses switch 46 instead of 48, so the table never closes 48.
- It has no object for the two 10-point switches 37 and 38.
- Its key handlers write switch 15 from the right flipper key and 16 from the left. PinMAME overwrites both every update, so the writes have no effect; the real flipper input goes through DE.VBS to 82/84.
- Its trough puts switch 12 before 11; from the exit the real order is 13, 11, 12.
- It adds Light44, Light46, Light48 and Light50, the objects for lamps 52-55, to its GI collection.

## Mechanisms

- A three-ball trough (500-5012-00) is fed by the outhole kicker (25) and ejects into the shooter lane (26).
- Three Playfield Eject saucers sit at the upper left (switch 28, coil 27), top (29 / 28) and top right (30 / 29). The right one is the Scanner shot.
- The Vertical Up Kicker (45 / 30) lifts the ball onto a feed ramp to the left flipper.
- The Laser Kick (17 / 16) is a left-outlane kickback.
- Three turbo bumpers and two slingshots fire from the CPU's switched-solenoid circuit, straight from their switches, while the game enables it.
- There are fixed standups: a green four-bank (33-36), a yellow three-bank (41-43) and two 10-point switches (37, 38).
- The right trap ball is a captive ball in the lane at the right edge. It rests between two posts at the lower end; a ball that strikes it from below drives it up the lane against the target of switch 23, and it rolls back. Photographs of two machines show it.
- The remaining features are passive: the 2-0-9 top lanes, the Left Catch Ramp and Right Ramp, a spinning target (44) and the return lanes and outlanes. The playfield has no drop targets, diverters, magnets or motors.

## Coverage

Status stays `partial`; `coverage.missing` is [`spatial_placement`].

Everything but two placements is settled. Both stay `observed` at the retained table's object:

- `coil.driver-8`: the lamp stands on the plastic left ramp, behind the decal of the police car. On an owner's loose ramp the socket is riveted there, and its wires are brown and violet with a grey stripe: the BRN +32VL and the VIO-GRY of PPB connector J9 pin 12 that the coil schematic leads to Top Left. The same decal stands on all six machines photographed. By eye, its place on them puts the socket at about (0.17, 0.115), 0.01 from the table's light, but no flat part of the board shows to the left of or behind it, so no control encloses it. Some machines carry another flash socket on the blue plastic below ED-209, whose wiring no photograph shows. The recorded place is the light of the retained table. Would resolve: The same photograph or drawing as for switch 31, with the socket or the decal read on it.
- `switch.matrix-31`: the switch stands at the exit of the plastic left ramp. On ten photographs, through cameras, its wire comes out at (0.085, 0.164), 0.027 to the left of the table's trigger. That point lies left of and behind every flat part that the photographs show, so no control encloses it, and nothing else measures it. The recorded place is the trigger of the retained table. Would resolve: A photograph of the fitted left ramp that also shows flat parts of the board to the left of and behind its exit, or a dimensioned drawing of the ramp.

The other placements are `validated`. They come from owners' photographs of three bare boards and four undersides, and, for the parts above the board and on the back panel, from fourteen photographs of assembled machines through cameras. The spatial report lists the measure of each. These lie outside the controls of the photographs they rest on, so two photographs of different boards had to agree on them:

- `lamp.matrix-9.placement-1` (0.445, 0.455): extrapolated from photographs of two boards that agree within 0.003 (underside-b: 0.0367 beyond its controls, 5 controls held out over 0.2105, worst error 0.0082; underside-a-whole: 0 beyond its controls, largest leave-one-out error 0.008).
- `lamp.matrix-11.placement-1` (0.562, 0.478): extrapolated from photographs of two boards that agree within 0.0027 (underside-b: 0.081 beyond its controls, 5 controls held out over 0.2105, worst error 0.0082; underside-a-whole: 0 beyond its controls, largest leave-one-out error 0.008).
- `coil.driver-11.socket-17` (0.984, 0.383): extrapolated from photographs of two boards that agree within 0.0023 (bare-top-c: 0.0274 beyond its controls, 5 controls held out over 0.0621, worst error 0.0043; bare-top-b: 0.0179 beyond its controls, 2 controls held out over 0.0414, worst error 0.0063).
- `coil.driver-11.socket-26` (0.769, 0.806): extrapolated from photographs of two boards that agree within 0.0005 (bare-top-a: 0.0057 beyond its controls, 2 controls held out over 0.06, worst error 0.0021; bare-top-c: 0.0059 beyond its controls, 2 controls held out over 0.0372, worst error 0.0075).
- `coil.driver-25.placement-1` (0.554, 0.969): extrapolated from photographs of two boards that agree within 0.005 (underside-a-whole: 0.0977 beyond its controls, 7 controls held out over 0.2828, worst error 0.0079; underside-b: 0.0977 beyond its controls, 7 controls held out over 0.4392, worst error 0.0063).
- `coil.driver-26.placement-1` (0.863, 0.885): extrapolated from photographs of two boards that agree within 0.0034 (underside-b: 0.0959 beyond its controls, 7 controls held out over 0.4392, worst error 0.0063; underside-a-front: 0.1082 beyond its controls, 9 controls held out over 0.4077, worst error 0.0069).
- `switch.matrix-10.placement-1` (0.554, 0.969): extrapolated from photographs of two boards that agree within 0.005 (underside-a-whole: 0.0977 beyond its controls, 7 controls held out over 0.2828, worst error 0.0079; underside-b: 0.0977 beyond its controls, 7 controls held out over 0.4392, worst error 0.0063).
- `switch.matrix-11.placement-1` (0.762, 0.917): extrapolated from photographs of two boards that agree within 0.0057 (underside-d: 0.1007 beyond its controls, 8 controls held out over 0.3024, worst error 0.0057; underside-a-front: 0.1048 beyond its controls, 9 controls held out over 0.4077, worst error 0.0069).
- `switch.matrix-12.placement-1` (0.728, 0.914): extrapolated from photographs of two boards that agree within 0.0042 (underside-a-front: 0.0928 beyond its controls, 9 controls held out over 0.4077, worst error 0.0069; underside-d: 0.0933 beyond its controls, 8 controls held out over 0.3024, worst error 0.0057).
- `switch.matrix-13.placement-1` (0.874, 0.885): extrapolated from photographs of two boards that agree within 0.0031 (underside-a-whole: 0.0988 beyond its controls, 7 controls held out over 0.2828, worst error 0.0079; underside-b: 0.1005 beyond its controls, 7 controls held out over 0.4392, worst error 0.0063).
- `switch.matrix-14.placement-1` (0.955, 0.903): extrapolated from photographs of two boards that agree within 0.0013 (underside-d: 0.1488 beyond its controls, 8 controls held out over 0.3024, worst error 0.0057; underside-b: 0.1492 beyond its controls, 6 controls held out over 0.4024, worst error 0.0057).
- `switch.matrix-19.placement-1` (0.862, 0.769): extrapolated from photographs of two boards that agree within 0.0007 (underside-d: 0.0641 beyond its controls, 4 controls held out over 0.1325, worst error 0.0077; underside-a-whole: 0.0641 beyond its controls, 4 controls held out over 0.1333, worst error 0.0072).

## Recreation boundary

Consume PinMAME's decoded outputs, with K1 already applied to 25-30. Drive the flipper buttons at 82/84. Fire the turbo bumpers and slingshots from switch events, because PinMAME will not publish 17-22. Fire the Laser Kick, the ejects and the kicker from their outputs. Put lamps 41-43 on the back panel at the rear of the playfield, and split each flash output's bulbs between the backbox and the playfield as listed above.
