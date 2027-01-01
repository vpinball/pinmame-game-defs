# Hook (Data East, 1992)

Coverage: **partial, for its places only. Every switch, lamp and solenoid address is identified from the manual and from the ROM's own tests, with wiring, polarity and mechanism. {validated} of {placed} placements are measured on photographs and confirmed by a second source; some switches, coils and bulbs have no place yet.**

## Identity

Data East, January 30, 1992, model 500-5519-01, 6,705 units (IPDB #1233). The CPU is Data East's Version 3 board, the display a 128x16 dot matrix.

PinMAME has nine sets for it: `hook_408` (4.08, the parent), `hook_404`, `hook_e406`, `hook_401` with two other display ROMs in `hook_400` and `hook_f401` (French), `hook_401p` with the sound ROMs of a prototype, and two owners' modifications, `hook_500` of 2016 and `hook_501` of 2018. All run on the same machine. The service tests of 4.08, 4.04 and 4.01 name every address the same way, and the same scripted games fire the same coils.

Early machines have a spinning disc behind the hologram on the backglass, a full tree with six layers in the circular ramp, or both. Later ones have a tree with two layers, because the tall one hid the bumpers. The playfield and its addresses are the same.

## Addresses

- **Switches and lamps.** Both matrices are numbered by column: address = (column - 1) x 8 + row. That is the printed number.
- **Flipper buttons.** Write 84 (left) and 82 (right). PinMAME copies them to 15 and 16 at every update, so a write to 15 or 16 is lost. The matrix calls 15 and 16 EOS, the switch list calls them cabinet switches; the flipper board closes them with the buttons.
- **Diagnostic buttons.** -7 is the STEP button, pressed for a moment. -6 is the FORWARD/REVERSE button, which stays where it is put: 0 is FORWARD, button up, contact closed; 1 is REVERSE, button down, contact open. Step opens the audits in FORWARD and the diagnostics in REVERSE. Without balls on 11, 12 and 13 the diagnostics stop at a TECH ALERT about a missing pinball.
- **Drives 1 to 8** serve two loads each. While relay K1, output 10, is off they work the coils, side A, at 1 to 8. While it is on they light flash lamps, side B, which PinMAME publishes at 25 to 32. Side A of 7 is an optional ticket dispenser.
- **Flash lamps 9, 12, 13 and 14** have drives of their own, but their power comes through the same relay. The ROM turns output 10 on for them too.
- **Special coils.** The public numbers 17 to 22 are those of the manual's table of auxiliary solenoids and of the ROM's coil test. The wiring diagram calls the same coils SP1 to SP6 in another order:

| Public | Coil | Diagram | Wire | Transistor |
| ---: | --- | --- | --- | --- |
| 17 | left bumper | SP4 | BLU-BRN | Q11 |
| 18 | center bumper | SP2 | BLU-RED | Q9 |
| 19 | right bumper | SP1 | BLU-ORN | Q8 |
| 20 | left slingshot | SP3 | BLU-YEL | Q10 |
| 21 | right slingshot | SP5 | BLU-GRN | Q12 |
| 22 | ramp diverter | SP6 | BLU-BLK | Q13 |

- **Chase lights.** 51, 52 and 53 are the three circuits of the red tube along the circular ramp. 37, 38 and 39 are the same three lines at the PIA; bind only one of the two sets.
- **40 to 44** are the other lines of that port. Nothing is connected. 44 pulses after coins, for a coin meter that the machine does not have.
- **General illumination** hangs on relay output 11, and the sense is reversed: 11 on means dark. All strings switch together.
- **23** is game-on: flippers and special coils work only while it is on. 45 to 48 are flipper states that PinMAME makes from the buttons.
- **Unused although named.** The ROM has a ticket dispenser at switch 8 and output 7. 16 has no coil, though the ROM's test pulses it.
- **Jumper J8** is installed, value 0.

## Lamps whose value the manual has wrong

The inserts and the ROM's lamp test agree with each other and not with the manual's tables: 48 is the SKULL 20 MIL arrow and 61 SKULL 20 MIL (the tables have 10 million), 58 is 5 MIL (2 million), and 62 is MAX X (Light Extra Ball).

## Mechanisms

- **Trough.** Three balls on 11, 12 and 13. The outhole is 10, with coil 1; 2 ejects a ball into the shooter lane, 14.
- **Skill shot.** The plunged ball rolls up a ramp beside the shooter lane with three holes and falls through one of them into a groove in the board: onto 29 at the rear, 30 in the middle, 31 at the front. SKILL SHOT signs, 30, 28 and 26, show the lit hole for the first ball; MULTIBALL signs, 29, 27 and 25, show the lit holes on the way to multiball. The ball rolls down the groove and rests on 32, and 4, the Big Kick, sends it back up into play.
- **Clock Shop**, the hole at the left rear corner, 51: the lock. Without a lock 3 lifts the ball out after about 0.35 seconds.
- **Skull and scoop.** A ball can roll into the scoop from the front, or fall through the skull's mouth into a chute below the board that leads past 47 to the same scoop. It rests on 48, and 6 kicks it out.
- **Pirate Town.** Four drop targets, 25 at the rear to 28 at the front. 5 lifts them when all four are down.
- **Laser kick**, 15: the kickback in the left outlane, 23, while lamp 20 is lit.
- **Diverter**, 22: a flat gate on a shaft between the scoop and the right return lane. The ROM uses it rarely. In the runs it fires once: in two-ball play, with one ball locked again, when the other ball has crossed the left ramp, 37. The retained table uses it to send the ball of a ramp to the shooter lane's side.
- **Ramps.** The Windcoaster at the left, with a gate switch 36 at its entrance and 37 behind its curve, and the clock ramp at the right, with 39 and 40.
- **Target banks** of three stand-up targets, with no coil: 41 to 43 and 33 to 35 on the two sides of the skull, 44 to 46 beside the left bumper. Each target lights the lamp of its number.
- **Single target** 20, a **10 point wall** 49 and the **upper right rollover** 50.
- **Bumpers** 54 to 56 and **slingshots** 52 and 53.
- **Knocker**, 8, on the floor of the cabinet.

The retained table pulses 33, 35 and 34 for its bumpers, which are the targets beside the skull, and it has the skull's eyes, lamps 38 and 39, swapped. Its callback for 24 never runs.

## Play, as the ROM ran it

1. About 2.8 seconds after Start 23 comes on and 2 serves a ball. 28 blinks: the middle hole is lit for the skill shot.
2. Nine targets light the lock. A ball on 51 then stays there, and about 2.3 seconds later 2 serves the second ball. 25 and 27 blink: two holes are lit.
3. If the second ball falls through a lit hole, 2 serves the third ball half a second after 31. If it misses, 3 releases the locked ball about a second later, and two balls are in play.
4. For the third ball the ROM lights one hole, the rear one in four runs and the middle one in two. If the ball makes it, three-ball multiball starts, and 3 releases the locked ball 6.6 seconds after 31. If it misses, 3 releases the locked ball after 0.4 seconds. By the manual the two ramps take turns for the jackpot in three-ball multiball, the left one first.
5. In two-ball play a ball can be locked on 51 again. When the other one crosses the left ramp, 37, the diverter 22 fires, and 25, 27 and 29 blink: all three holes are lit. In the runs the ball then crossed the right ramp, 40, instead, and 3 released the locked one.
6. In single-ball play without a lock, and in three-ball play, 3 lifts a ball on 51 out after about 0.35 seconds.
7. The coins pulse 44 and fire no coil.

The manual's rules are in `evidence/excerpts/data-east.hook.1992/rules.md`.

## Placement

The frame is the playfield picture of the retained table, a photograph of a bare board. Four more photographs of bare boards and two undersides are fitted to it. The parts above the board come from 22 photographs of whole machines through cameras. The spatial report names the basis of every place.

- The flash lamps of 9, 12 and 32 stand in pairs below the six round windows at the right ramp: red, 32, at the rear, then amber, 9, then blue, 12. Those of 27 and 28 stand below the four round windows at the left ramp: 28 the first and third from the rear, 27 the second and fourth.
- The general illumination has 20 placed sockets below holes of the board.

## Why it stays partial

No retained source settles these places. The spatial report says for each what would.

- The outhole, the trough and the shooter lane: switches 10, 11 and 14 and the coils 1 and 2 have none; 12 and 13 are only observed, and so are the left outlane's switch 23 and the laser kick 15.
- The switches 31, 37, 39 and 40 in the groove and on the ramps.
- The bulbs in the tube of the chase lights, 51 to 53.
- The bulbs inside the skull: three of flash 13 and two of lamp 40.
- Flash lamps: both of 25 on Pirate Town, both of 30 below the oval window behind the bumpers, one or two of 29, and the one of 31 at the right ramp.
- The second bulb of lamp 21, at the left return lane.
- The lamps 17 to 19 in the back panel.
- The bulbs of the general illumination above the board and the sockets that no hole explains.
