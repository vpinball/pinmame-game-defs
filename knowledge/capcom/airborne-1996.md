# Airborne (Capcom, 1996)

Airborne is Capcom Coin-Op's air-show pinball of March 1996 (IPDB 3783, model AIR3001, 1,350 built), designed by Claude Fernandez: two flippers, two drop-target banks, a control tower the ball circles, and an
"injector" at the rear that the player fires with a flipper button to knock the ball into one of three jet lanes. This note collects what a table author needs beyond the structured definition
`machines/author-ready/capcom/airborne-1996.json`.

## Identity and drivers

One physical machine, three drivers with the same switch mask, flippers and address map: `abv106` (1.6, the root), `abv105` (1.5) and `abv106r` (redemption 1.6). Only `abv106` publishes solenoid 51, the ROM's
flipper-enable state. All runs for this record used `abv106`; the other two were not run.

`abv106r` is recorded as compatible, not identical. The manual describes one playfield and one set of parts for all software; its REDEMPTION menu is "not available in all versions" and pays out through an optional ticket or token
dispenser. The ticket notch switch is 14. PinMAME publishes no dispenser motor or coil, so a redemption build needs the dispenser modelled outside the emulator.

IPDB gives the project number as PB-2; the machine's own drawings and wiring diagrams print PB-4.

## Controller and addresses

- **Switches.** 1-8 are cabinet inputs on the CPU board, 9-16 the second cabinet group (slam 9, tilt 10, buy-in 11), 17-80 the matrix on the switch board. Write a closed contact or a blocked beam as 1: PinMAME's
  mask already inverts the twelve optos (29-31, 39, 44-47, 63, 72-74). `normally_closed` is true only for them.
- **Flipper buttons.** Press 84 (left) and 82 (right). PinMAME copies them into 5 and 6 every frame, so writing 5 or 6 does not last.
- **Solenoids.** 1-32 are the driver outputs; 18 is not fitted. 45/46 repeat 10, 47/48 repeat 9. 33-44, 49 and 50 never change.
- **Lamps.** 1-64 and 65-128 are two 8x8 matrices. 129 and 130 are the board LEDs.
- **Lamp numbers.** The lamp drawing counts playfield lamps without a gap, but the ROM's position 38B, public 88, is a backbox lamp. So drawing numbers from 88 on are one below the public lamp: disc 88 is public 89. 105-128 are
  backbox lamps too.
- **General illumination is controlled.** Every G.I. lamp sits in the matrix, several of them in pairs, and the ROM blinks them in its light shows. There is no uncontrolled string on the playfield.

The ROM's tests print every name and wire (`evidence/excerpts/capcom.airborne.1996/service-tests.md`), and names here follow it where the manual differs: 9 NIGHT VISION (manual NIGHT FLYING), 7 and 71 LEFT and RIGHT SPECIAL
(manual LEFT and RIGHT INLANE), 40 and 81 as the drop targets' stunt lamps, 74-76 as the three jets at the right ramp. The manual's S12, NEAR RIGHT SAUCER, is the right outlane gate.

## Ball path

1. The trough coil (2) serves the ball from 31 to the shooter lane (27). The ROM repeats the pulse about once a second until 31 clears.
2. The plunger shot climbs to the top ramp, which runs along the back panel. The injector (29) stands there. The first flipper press fires it. Well timed, it knocks the ball into the left (44), centre (46 and 47) or right jet lane (45).
3. A ball the injector misses runs on around the left side, over the high orbit switch (75).
4. The right ramp (55) leads to the same top ramp and arms the injector again.
5. A drained ball closes 28; coil 1 returns it to the trough, which fills from 31 to 29.

## The injector

The ROM fires 29 once per trip: on the first press after the ball leaves the shooter lane, or after 55. Further presses only move the flippers. A press after a top lane switch did nothing, and in the dogfight mayhem neither 55 nor 75 armed it. The manual says the same:
any time the ball goes up the right ramp or off the plunger, not during Air Mayhem. The mechanism is a plate with two rods in the back panel, pushed out by a crank and drawn back by two springs.

## Locks

There are four places that hold a ball.

- **Jet lock (46, 47; coil 30).** A post holds the front ball at 47. The ROM serves the next ball, and when that one rests at 46 it fires 30 and starts the two-ball dogfight. Only one ball can be stored here. The manual adds that a ball left by an earlier game stays,
  and that the next player can then start the mayhem with a single shot.
- **Left saucer (57; coil 8).** Lit as a lock by S-H-O-W. The ROM fired 8 each time the saucer closed in the runs.
- **Right saucer lock (56; coil 32).** Lit by A-I-R. The ball reaches it from under the raised left ramp, along the rear and through the ball eject diverter (31). The display then offers EJECT COPILOT? NO / YES, answered with the flipper buttons.
- **Left outlane lock (36, 39; coils 6 and 7).** Each time 36 closes the ROM opens the door with 7 for about a second. At 39 it fires 7 again and 6 a third of a second later, and the ball goes back up the outlane. This is the first ball's kickback. Both left
  standups make it a lock.

With three balls held at 56, 57 and 47 the harness saw no multiball start, so how the ROM opens the three-ball mayhem was not observed. The manual's rules are in `evidence/excerpts/capcom.airborne.1996/rules.md`.

## The left ramp and its two versions

The ramp's entrance is a hinged flap. On the production machine it rests down: the ball climbs it, passes the opto 63 and circles the tower. Coil 19 lifts it, and the ball can roll beneath it past the opto 72 to the right saucer lock. In the runs the ROM
lifted it when A-I-R was complete and dropped it the moment the ball reached 56.

Early machines have a prototype ramp that rests up. Adjustment B2-04, L. RAMP RELAXES DOWN, must match the ramp: YES (the default) for production, NO for the prototype. With the wrong setting the coil can burn out. In a recreation the wrong setting inverts the ramp,
so leave the default and model the production ramp.

The production mechanism has a micro switch, 67, that is closed while the ramp is down. The manual's switch table and drawings do not have it, and the retained table never sets it. The ROM's Switch Test names it and plays without it.

## Tower and fly-by

After circling the tower the ball meets the fly-by diverter (17). At rest it sends the ball into a short exit, past the tower exit switch (64), to the left flipper: a tower buzz. With 17 on, the ball runs along the rear to the right side: a tower flyby.
The ROM fires 17 when the ball passes 63. The tower's red dome is lamp 31; the two lamps in its foot are lamp 29.

## Parts the sources disagree on

- **64 and 75** are printed as optos in the switch table. Both are contacts: the ROM's test grid, the wiring sheet and PinMAME's mask agree, and the level 3 ramp's parts list has a micro switch for 64.
- **The TOWER FLASHER.** The solenoid table prints it as a second load of S22. The drawing has one disc 22, no parts list has the lamp, and photographs of two machines show none in the clear tower. It is not recorded.
- **S27** lists one lamp in the solenoid table but drives two, left and right of the injector on the back panel.
- **77** was a jumper for the ramp version in software before 1.2. It is unused now.
- **12** is drawn as BALL SAVER on the wiring sheet. Neither the manual nor the ROM has it.

## Flashers

Each flasher output except S27 also drives one or two lamps in the backbox, which the device notes count. S21-S25 and S28 stand under the inserts of the six stunt lamps, next to the #44 lamp of that insert, so such an insert has two independent lights. S20 and S26 have yellow domes on the ramps.

## Retained table

The RC 4 table by robbo43 and DCrosby runs `abv106` and is the source of most coordinates. Its defects, so that nobody copies them:

- Public lamps 92 and 93 are bound one address too low.
- S21-S25 and S28 drive nothing.
- It never sets switch 67.
- Its trigger for 72 stands about 0.08 from the opening on the real board.
- It lowers the left ramp when lamp 48 lights, not when 19 goes off. Following 19 is simpler and matches the ROM.

## Spatial evidence

The manual's drawings print their numbers without leaders, so each disc only confirms a place nearby. The back panel's parts were placed from three photographs of one machine and the exploded drawing. `reports/spatial/capcom/airborne-1996.md` has every check and the documented projections:
the trough under the apron, the outlane lock's opto and the ramp's micro switch.

## Sources

- Capcom operators manual, 03/28/96, and the preliminary manual, 2/12/96, from IPDB; the schematic diagrams with the PB-4 wiring sheets; three service bulletins. Excerpts are under `evidence/excerpts/capcom.airborne.1996/`.
- The ROM's own Switch, Solenoid and Lamp Tests and three short games, run on LibPinMAME (`evidence/runtime/capcom/airborne-service-diagnostics.json`).
- PinMAME `src/wpc/capgames.c`, `capcom.c` and `core.c` at the pinned revision.
- The RC 4 table and its script, with the VPinMAME `Capcom.vbs` it loads.
- IPDB's photograph of a bare board and a Pinside seller's photographs of a production machine (`playfield-photographs.md` in the excerpts).
