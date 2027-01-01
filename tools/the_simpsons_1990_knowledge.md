# The Simpsons (Data East, 1990)

Coverage: **partial. Every switch, lamp and solenoid address is identified from the manual and from the ROM's own tests, with wiring, polarity and mechanism. {validated} of {placed} placements are confirmed on a second picture. Only `spatial_placement` is missing: the parts on the ramp, on the back panel and in the trough, and some others above the board, have one source.**

## Identity

Data East, September 1990, model 500-5512-01, 5,502 units (IPDB #2158). The CPU is Data East's Version 3 board; the display has two rows of 16 characters. Stern's The Simpsons Pinball Party of 2003 is another machine.

PinMAME has two firmware versions, `simp_a27` (2.7, the parent) and `simp_a20` (2.0). Both share the driver data and the three sound ROMs. The service tests of both name every address the same way, and the same scripted game fires the same coils.

## Addresses

- **Switches and lamps.** Both matrices are numbered by column: address = (column - 1) x 8 + row. That is the printed number.
- **Flipper buttons.** Write 84 (left) and 82 (right). PinMAME copies them to 15 and 16 at every update, so a write to 15 or 16 is lost. The matrix calls 15 and 16 EOS, the switch list calls them cabinet switches, and the cabinet switch is the part that is fitted. The retained table writes 15 and 16 itself, without effect.
- **Diagnostic buttons.** -7 is the black STEP button, pressed for a moment. -6 is the green FORWARD/REVERSE button, which stays where it is put: 0 is FORWARD, button up, contact closed; 1 is REVERSE, button down, contact open. Step opens the audits in FORWARD and the diagnostics in REVERSE.
- **Drives 1 to 8** serve two loads each. While relay K1, output 10, is off they light flash lamps at 1 to 8. While it is on they work coils, which PinMAME publishes at 25 to 32. Drive 5 has no coil, so 29 is unused.
- **Special coils.** The manual numbers them SP1 to SP6. PinMAME's addresses follow another order, and the ROM's coil test agrees with PinMAME:

| Public | Coil | Manual |
| ---: | --- | --- |
| 17 | left bumper | SP4 |
| 18 | center bumper | SP2 |
| 19 | right bumper | SP1 |
| 20 | left slingshot | SP3 |
| 21 | right slingshot | SP5 |
| 22 | right drop target bank reset | SP6 |

- **General illumination** hangs on relay output 11, and the sense is reversed: 11 on means dark. All strings switch together.
- **23** is game-on: flippers and special coils work only while it is on. 45 to 48 are flipper states that PinMAME makes from the buttons.
- **Unused although printed or named.** The matrix prints Multiball Start at switch 53; the list and the ROM say not used. The ROM has a ticket dispenser at switch 8, which the machine does not have.
- **Jumper J8** is installed, value 0.

## Lamps off the playfield

12 and 45 to 48 are only in the backbox. 4, 13, 31, 40 and 50 have one bulb on the playfield and one in the backbox. 53 and 54 sit below the start button: red for a switch that needs a look, green for a playfield that needs cleaning. 17 to 24 spell MILLIONS on the panel behind the playfield. 49 and 51 are on the ramp.

## Mechanisms

- **Trough.** Three balls on 11, 12 and 13. The outhole is 10, with coil 25; 26 ejects a ball into the shooter lane, 14. The player launches with a plunger.
- **Locks.** There are three.
  - Left lock, 28: a kick-out hole that output 27 empties onto the playfield.
  - Center lock, 29: a vertical kicker, output 28. It lifts the ball up a tube past switch 30 onto the left wire ramp, which ends at the left return lane.
  - Right lock, 37: a vertical kicker, output 30. Its wire ramp ends at the right return lane.
- **Center bank**, 33 to 35: three bowling pins, raised by 31.
- **Right bank**, 41 to 45: five targets, raised by 22.
- **Left bank**, 25 to 27: three stand-up targets, Chocolate, Double Chocolate and Triple Chocolate.
- **Laser kick**, 16: a kickback in the left outlane, 17. It works only while lamp 32 is lit.
- **Ramp.** Entrance 38, exit 39. It climbs at the left, crosses behind the playfield and comes down on a wire ramp to the right return lane.
- **Spinner** 36, **bumpers** 46 to 48, **slingshots** 21 and 22.

A vertical kicker that keeps its switch closed is fired again after about 1.3 seconds. The switch has to open when the ball leaves.

## Play, as the ROM ran it

1. Start turns 23 on, and 26 serves a ball.
2. All three pins down: the display shows STRIKE, 31 raises them, and the lock lamps 26, 28 and 30 light.
3. A ball in a lit lock stays there, and 26 serves a second ball. The first playfield switch that the second ball closes starts two-ball play, and the locked ball comes out.
4. Both balls back in two locks: 26 serves the third. Its first playfield switch starts three-ball play; 28 and 30 lift the locked balls.
5. With three balls in play the center bank lights the jackpot, and the ramp exit 39 collects it.
6. All five targets of the right bank light Bonus Hold, then Extra Ball, then Special. Each has to be collected before the next.
7. Two ramp shots in a row give a mystery award.
8. The third closure of the tilt switch turns 11 on and 23 off, and the ROM fires 25, 16, 28, 27 and 30 to clear the playfield. When the balls are home, 11 goes off and the next ball is served.

The top lanes advance the bonus multiplier from 2X to 6X and spell MILLIONS; so does the ramp. The bumpers build the nuclear value, which a ball collects when it rolls down a return lane and into a lock.

## Placement

The frame is the playfield picture of the retained table, which shows a real board. Bare boards from above, undersides of three machines and the manual's drawings are fitted to it. The spatial report names the basis of every place and what would settle the open ones.

The general illumination has 28 sockets below the board. Bulbs on plastics and on the back panel are not counted. The manual's lamp drawing prints 50 twice: the one beside 49, at the ramp, stands where lamp 51 is.
