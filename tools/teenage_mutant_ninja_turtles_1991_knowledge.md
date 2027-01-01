# Teenage Mutant Ninja Turtles (Data East, 1991)

Coverage: **author ready. Every switch, lamp and solenoid address is identified from the manual and from the ROM's own tests, with wiring, polarity and mechanism. All {placed} placements are measured on photographs and confirmed by a second source.**

## Identity

Data East, May 1991, model 500-5517-01, 3,750 units (IPDB #2509). The CPU is Data East's Version 3 board, the display a 128x16 dot matrix. Stern's games of 2020 with the same name are other machines.

PinMAME has five sets for it: `tmnt_104` (1.04, the parent), `tmnt_104g` (1.04 in German), `tmnt_103`, `tmnt_101`, and `tmnt_200`, an owner's modification of 2025 that runs on the same machine. They share the driver data and the three sound ROMs. The service tests of 1.04 and 1.03 name every address the same way. 2.00 has other names at seven addresses, and the same scripted game fires the same coils in all three.

`tmnt_a07` is the firmware of a prototype with another playfield. It has its own record, `data-east.teenage-mutant-ninja-turtles-a07-prototype.1991`.

## Addresses

- **Switches and lamps.** Both matrices are numbered by column: address = (column - 1) x 8 + row. That is the printed number.
- **Flipper buttons.** Write 84 (left) and 82 (right). PinMAME copies them to 15 and 16 at every update, so a write to 15 or 16 is lost. The matrix calls 15 and 16 EOS, the switch list calls them cabinet switches, and the cabinet switch is the part that is fitted.
- **Diagnostic buttons.** -7 is the STEP button, pressed for a moment. -6 is the FORWARD/REVERSE button, which stays where it is put: 0 is FORWARD, button up, contact closed; 1 is REVERSE, button down, contact open. Step opens the audits in FORWARD and the diagnostics in REVERSE.
- **Drives 1 to 8** serve two loads each. While relay K1, output 10, is off they work the coils, side A, at 1 to 8. While it is on they light flash lamps, side B, which PinMAME publishes at 25 to 32. Other Data East games have it the other way round. Side A of 3, 5 and 6 has no coil.
- **Flash lamps 9, 12, 13 and 14** have drives of their own, but their power comes through the same relay. The ROM turns output 10 on for them too.
- **Special coils.** The public numbers 17 to 22 are those of the manual's table of auxiliary solenoids and of the ROM's coil test. The wiring diagram numbers the same coils SP1 to SP6 in another order, and the table prints the wires in that other order, so that its rows 17, 19 and 20 name the wrong wire, pin and transistor:

| Public | Coil | Diagram | Wire | Transistor |
| ---: | --- | --- | --- | --- |
| 17 | left bumper | SP4 | BLU-BRN | Q11 |
| 18 | center bumper | SP2 | BLU-RED | Q9 |
| 19 | right bumper | SP1 | BLU-ORN | Q8 |
| 20 | left slingshot | SP3 | BLU-YEL | Q10 |
| 21 | right slingshot | SP5 | BLU-GRN | Q12 |
| 22 | pizza motor, through a relay board | SP6 | BLU-BLK | Q13 |

- **General illumination** hangs on relay output 11, and the sense is reversed: 11 on means dark. All strings switch together.
- **23** is game-on: flippers and special coils work only while it is on. 45 to 48 are flipper states that PinMAME makes from the buttons.
- **Unused although named.** The ROM has a ticket dispenser at switch 8 and output 15. The machine has neither.
- **Jumper J8** is installed, value 0.

## Lamps that the manual's drawing misplaces

The manual's location drawing and the retained table agree with each other and are wrong in two places. The wires of the sockets on photographs of undersides settle both.

- **The turtles' heads.** 7, Leonardo, is the front head with the blue mask; 16, Raphael, the right one with the red mask. The drawing has them swapped. 41, Donatello, is the left head, purple; 42, Michelangelo, the rear one, orange.
- **The captive ball's lane.** 50 lights 20K, 51 lights 30K and 40K together, and 52 lights 50K. The star at the front, 10K, has the switch 50 and no lamp. The drawing starts with lamp 50 at the star, so that all are one window too far to the front.

43 to 48 are on the speaker panel: Mystery X, Instant 3-Ball, Lite Twin Million, Mystery Score, Lite Looping, Lite X Ball. 9 to 15 light the letters of the TURTLES sign above the rear of the playfield. 31, 32, 39 and 40 light the caps of the sign at the ramp entrance, in that order from the left.

## Mechanisms

- **Trough.** Three balls on 11, 12 and 13. The outhole is 10, with coil 1; 2 ejects a ball into the shooter lane, 14.
- **Turbo boost kicker**, 4, at the front end of the shooter lane. The player shoots the first ball with the plunger; in multiball the kicker launches the other two by itself.
- **Sewer and manhole.** A ball in the hole at the rear right rolls through a chute below the playfield to the manhole, where it rests on 41. 16 opens the cover, 7 kicks the ball up about 0.65 seconds later, and the cover falls shut. While 41 stays closed the ROM tries six times, every 1.2 seconds.
- **Spinning pizza**, 22: a motor turns the disc in the middle of the playfield.
- **Ramp.** One entrance, two exits. 32, the left one, leads by the yellow wire ramp to the right return lane; 40, the right one, by the green wire ramp to the left return lane.
- **Captive ball.** A fourth ball, in a lane at the left edge. It rolls over the star 50 to the target 49 and back.
- **Four banks** of three stand-up targets: red 25 to 27, purple 28 to 30, amber 33 to 35, blue 36 to 38. Each target lights the lamp of its number.
- **Save April target** 55, **spinner** 56, **bumpers** 46 to 48, **slingshots** 21 and 22.
- **Knocker**, 8, on the floor of the cabinet beside the speaker.

The walls behind the double targets of the retained table pulse two neighbours at once. Its right slingshot pulses 21 as well as 22; the machine's closes only 22.

## Play, as the ROM ran it

1. Start turns 23 on, and 2 serves a ball.
2. The plunged ball scores the skill shot at either end of the ramp, 32 or 40.
3. Three complete banks light the lock. A ball on 41 then starts multiball: 2 and 4 launch the second ball, 16 and 7 bring up the ball in the manhole, and 2 and 4 launch the third.
4. In multiball the disc turns without a pause. The hole lights both ramps for the jackpots.
5. Each ball that drains onto 10 goes back into the trough with 1. With the last one home the bonus counts and 2 serves the next ball.
6. Outside multiball a ball on 41 comes straight up again.
7. The third closure of the tilt switch turns 11 on and 23 off. When the ball is home, 11 goes off and the next ball is served.

The manual's rules for the later multiballs, for Looping, Twin Million, Save April, the combo and Awesome Scoring are in `evidence/excerpts/data-east.teenage-mutant-ninja-turtles.1991/rules.md`.

## Placement

The frame is the playfield picture of the retained table. Its author redrew it, so every place on it is confirmed on a photograph of a board. Bare boards, a stripped board and three undersides are fitted to it. The parts above the board and on the back panel come from photographs of whole machines through cameras, and the lamp on the ramp from the manual's drawing of the ramp. The spatial report names the basis of every place.

- The general illumination has 22 sockets below holes of the board, one bulb under each bumper cap and one below the arrow on the ramp.
- The flash lamps of 9, 12 and 13 stand in pairs below the three oval windows, those of 14 and 32 beside lamps, and those of 25 to 28 below the eight round windows in front of the ramp: 26 and 28 are the first and third from the rear, 25 and 27 the second and fourth.
- The four bulbs of 30 stand behind the one window in the explosion on the back panel.
