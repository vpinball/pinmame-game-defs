# Batman (Data East, 1991)

Coverage: **author ready. Every switch, lamp and solenoid address is identified from the manual and from the ROM's own tests, with wiring, polarity and mechanism. All {placed} placements are validated, four of them by the manual's drawing of the ramp alone.**

## Identity

Data East, July 1991 (IPDB #195). The CPU is Data East's Version 3 board, the display a 128x16 dot matrix. `batmanf` is Batman Forever, Sega 1995, another machine.

PinMAME has five sets for it: `btmn_103` (1.03, the parent), `btmn_101`, `btmn_106`, `btmn_f13` (French) and `btmn_g13` (German). They share the driver data and the sound ROMs. The service tests of 1.01, 1.03 and 1.06 name every address the same way, and one scripted game fires the same coils in these three and in the German set. The French set was not run.

## Addresses

- **Switches and lamps.** Both matrices are numbered by column: address = (column - 1) x 8 + row. That is the printed number.
- **Flipper buttons.** Write 84 (left) and 82 (right). PinMAME copies them to 15 and 16 at every update, so a write to 15 or 16 is lost. The matrix calls 15 and 16 EOS, the switch list calls them cabinet switches, and the cabinet switch is the part that is fitted.
- **Diagnostic buttons.** -7 is the STEP button, pressed for a moment. -6 is the FORWARD/REVERSE button, which stays where it is put: 0 is FORWARD, button up, contact closed; 1 is REVERSE, button down, contact open. Step opens the audits in FORWARD and the diagnostics in REVERSE.
- **Drives 1 to 8** serve two loads each. While relay K1, output 10, is off they work the coils, side A, at 1 to 8. While it is on they light flash lamps, side B, which PinMAME publishes at 25 to 32. Side A of 5 and 7 has no coil; the ROM still pulses 7 when a ball reaches the shooter lane.
- **Flash lamps 9, 12, 13 and 14** have drives of their own, but their power comes through the same relay. The ROM turns output 10 on for them too.
- **Special coils.** The public numbers 17 to 22 are those of the manual's table of auxiliary solenoids and of the ROM's coil test. The wiring diagram numbers the same coils SP1 to SP6 in another order, and the table prints the wires in that other order, so that its rows 17, 19 and 20 name the wrong wire, pin and transistor:

| Public | Coil | Diagram | Wire | Transistor |
| ---: | --- | --- | --- | --- |
| 17 | left bumper | SP4 | BLU-BRN | Q11 |
| 18 | center bumper | SP2 | BLU-RED | Q9 |
| 19 | right bumper | SP1 | BLU-ORN | Q8 |
| 20 | left slingshot | SP3 | BLU-YEL | Q10 |
| 21 | right slingshot | SP5 | BLU-GRN | Q12 |
| 22 | ramp diverter | SP6 | BLU-BLK | Q13 |

- **22 is the ramp diverter, 16 the motor of the bar.** The auxiliary table prints "Motor Circuit" at 22. That is the text of Teenage Mutant Ninja Turtles, the game before. The wiring diagram has a gate there, and the ROM calls it RAMP DIVERTER.
- **General illumination** hangs on relay output 11, and the sense is reversed: 11 on means dark. All strings switch together.
- **23** is game-on: flippers and special coils work only while it is on. 45 to 48 are flipper states that PinMAME makes from the buttons.
- **Unused although named.** The ROM has a ticket dispenser at switch 8 and output 15. The machine has neither.
- **Jumper J8** is installed, value 0.

## Where the manual's pages are wrong

- **52 and 53.** The switch list prints the top switch of the museum's kicker at 52 and the bottom one at 53. The ROM has 52 at the bottom, where the ball rests, and the wires on photographs agree with the ROM.
- **50 and 51.** The location drawing has the two limit switches of the bar's motor the wrong way round. Seen from above, 50 (up) is to the right of the cam and 51 (down) to the left.
- **The flash lamps' bulbs.** Three pages disagree on how many stand behind the backglass. The PPB board of the backbox wiring diagram agrees with the ROM's coil test and with the sockets on photographs.
- **The PPB connectors.** The coil wires of side A leave on J2, the flash lamps' on J9. The solenoid table has them the other way round.

## Mechanisms

- **Trough.** Three balls on 11, 12 and 13. The outhole is 10, with coil 1; 2 ejects a ball into the shooter lane, 14.
- **Ball launcher**, 4, at the front end of the shooter lane. The player shoots the first ball with the plunger; in multiball the ROM fires the kicker by itself.
- **Flugelheim Museum and the bat bar.** A wide target plate, 49, stands on a bar in front of the museum's opening. Output 16 runs a motor below the board whose cam moves the bar up and down; 50 closes when it is up, 51 when it is down. The ROM turns 16 off when the switch of the wanted end closes. Behind the bar a ball drops onto 52, and 6 kicks it back up past 53.
- **Joker.** The ball falls through his left eye 36, his right eye 37 or his mouth 38 and rolls through a chute below the board to the vertical kicker at the left edge, 39 and coil 3.
- **Clear ramp.** The entrance, 28, is in the middle on the Bat Cave; the exit, 29, is at the right rear. At rest the diverter sends the ball down the left channel into the right return lane. While 22 is on, the ball runs into the shooter lane, for another plunge.
- **Skill shot.** The plunged ball comes up the same part at the right edge and falls through one of three openings above the top lanes 17, 18 and 19.
- **Two banks** of three stand-up targets: Young Jack 33 to 35, Old Jack 41 to 43. Each target lights the lamp of its number.
- **Bumpers** 54 left, 55 in front, 56 right, with coils 17, 18 and 19. The retained table has the contacts of the second and the third crossed.
- **Slingshots** 47 and 48. **Knocker** 8, which is not on the playfield.

## Play, as the ROM ran it

1. Start turns 23 on, and 2 serves a ball.
2. Each hit of the bar's target gives a letter of BATMAN, lamps 57 to 62, and awards can give letters too. With the word complete 16 runs the bar down until 51 closes.
3. A ball in the museum closes 52. In six of the eight runs 16 then runs the bar up until 50 closes, 2 serves the second ball, and 4 launches it as soon as it rests on 14.
4. The ROM starts the motor again to lower the bar, and 6 kicks the first ball up: two balls are in play.
5. In multiball, in the same six runs, 6 answers 52 at once and tries again about every 1.6 seconds while 52 stays closed.
6. A ball on 39 waits about 2.6 seconds before 3 kicks it up.
7. Each ball that drains onto 10 goes into the trough with 1. With the last one home the bonus counts and 2 serves the next ball.
8. The third closure of the tilt switch turns 11 on and 23 off. When the ball is home, 23 comes on again, the next ball is served and 11 goes off.

In five of the eight runs the fifth and the sixth ramp shot fired 22 for 0.9 seconds each. What lights the diverter was not worked out further.

The manual's rules are in `evidence/excerpts/data-east.batman.1991/rules.md`.

## Placement

The frame is a scan of a bare board that the retained table draws. Photographs of three other boards and of undersides confirm the holes and windows on it. The parts above the board and on the back panel come from photographs of whole machines through cameras. The exit gate of the ramp and the three flash lamps below it come from the manual's drawing of the ramp, which thirteen photographed parts lay over the board; these four rest on that one drawing. The spatial report names the basis of every place.

- The general illumination has 24 sockets below holes of the board.
- 9 has a flash lamp below the round window of lamp 32 and one below the floor of the ramp. 26 has one below the moon and two below the ramp.
- 25 has two flash lamps below Batman's head and one below his chest. 27 and 28 have both below the round windows of the two banks, lamps 40 and 48.
- 29 stands in four holes along the left edge, 30 in three below the Joker's ramp, 31 below the three starbursts. Two bulbs of 32 stand behind the bat emblem on the museum's roof.
- The bar's target 49 and the motor take the middle of the opening in which the bar moves. The museum's two switches and its coil share the opening behind it.
