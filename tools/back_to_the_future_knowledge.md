# Back to the Future (Data East, 1990)

Coverage: **partial. Every switch, lamp and solenoid address is identified from the manual and from the ROM's own tests, with wiring, polarity and mechanism. {validated} of {placed} placements are confirmed on a second picture. Only `spatial_placement` is missing: one flash lamp of output 7 has no known place, and six other placements are seen on one picture or outside the measured part of the board.**

## Identity

Data East, June 1990, model 500-5509-01, 3,000 units (IPDB #126). The CPU is Data East's Version 3 board; the display has two rows of 16 characters.

PinMAME has five firmware versions: `bttf_a28` (2.8, the parent), `bttf_a27`, `bttf_a21`, `bttf_a20` and the German `bttf_g27`. All share the driver data and the three sound ROMs. The service tests of all five give every address the same feature, and the coil tests print the same wires. 2.0 shows no text for unused switches.

## Addresses

- **Switches and lamps.** Both matrices are numbered by column: address = (column - 1) x 8 + row. That is the printed number.
- **Flipper buttons.** Write 84 (left) and 82 (right). PinMAME copies them to 15 and 16 at every update, so a write to 15 or 16 is lost. The matrix calls 15 and 16 EOS, the switch list calls them cabinet switches, and the cabinet switch is the part that is fitted.
- **Diagnostic buttons.** -7 is the black STEP button, pressed for a moment. -6 is the green FORWARD/REVERSE button, which stays where it is put: 0 is FORWARD, button up, contact closed; 1 is REVERSE, button down, contact open. Step opens the audits in FORWARD and the diagnostics in REVERSE.
- **Drives 1 to 8** serve two loads each. While relay K1, output 10, is off they light flash lamps at 1 to 8. While it is on they work coils, which PinMAME publishes at 25 to 32. Drive 7 has no coil, so 31 is unused, although the ROM's test fires it as TICKET.
- **Special coils.** The program fires them itself, so follow the outputs instead of kicking on the switch. The manual numbers them three ways; the location drawing and the ROM's coil test agree with PinMAME:

| Public | Coil | Wiring diagram | Coil table | Transistor |
| ---: | --- | --- | ---: | --- |
| 17 | left bumper | SP4 | 21 | Q11 |
| 18 | center bumper | SP2 | 19 | Q9 |
| 19 | right bumper | SP1 | 18 | Q8 |
| 20 | left slingshot | SP3 | 20 | Q10 |
| 21 | right slingshot | SP5 | 22 | Q12 |
| 22 | nothing fitted | SP6 | 23 | Q13 |

- **General illumination** hangs on relay output 11, and the sense is reversed: 11 on means dark. All strings switch together. Read the binary state: for this game PinMAME gives the brightness model of a reversed illumination output to 9, which works flash lamps, and the plain one to 11.
- **23** is game-on: flippers and special coils work only while it is on. 45 to 48 are flipper states that PinMAME makes from the buttons.
- **Unused although named.** The ROM calls switch 8 and output 31 TICKET, for a ticket dispenser that the machine does not have.
- **Jumper J8** is installed, value 0.
- **Two lights below the start button**, a red "Tech Check" and a green "Clean me" light, are described in the manual, but no list gives them an address.

## Lamps

- 25 to 32 spell DeLorean on the panel behind the playfield.
- 15, 56 and 60 stand behind the words of the HILL VALLEY box over the left ramp's mouth: skill shot, 1885 jackpot and million. 46, 47 and 48 are the same at the right ramp, with the 2015 jackpot.
- 34 to 39, the jackpot values, are in the back box.
- 16 and 33 are small bulbs below the two large round windows: Marty on the left, Doc on the right. Each stands between two flash lamps, of output 14 and of output 15.
- 22, 23 and 24 read from front to rear TIME, IN and BACK; they light in the order BACK, IN, TIME. The manual calls 22 "Future".
- The manual's list calls 58 "M"; it is the O of DOC.

## Flash lamps

Every group has four bulbs.

- 1 green, 2 yellow, 3 red: six round windows in a row below each ramp, from the rear red, yellow, green, red, yellow, green.
- 4: the amber dome in front of the ball lock. 5: the amber dome in the rear left corner. 8: the clear dome behind the clock tower. 12: the red dome in the rear right corner. 16: the red dome beside the DOC targets. 13: the round window in front of the spinner. Each of these has one bulb on the playfield and three in the back box.
- 6 and 9: two bulbs under the board in the rear left and the rear right corner, and two on the back panel at the same end.
- 14 and 15: two below the large window, two in the back box.
- 7: three in the back box. The fourth belongs to the middle of the ramp, and its place is not known.

## Mechanisms

- **Trough.** Three balls on 11, 12 and 13. The outhole is 10, with coil 25; 26 ejects a ball into the shooter lane, 14. The player launches with a plunger.
- **Ball lock.** The up-kicker at the left rear, 29, lifts the ball with output 29 onto a wire ramp, which runs down the left edge. The ball passes 40 and 39 and stops at a cam on 38; the next ones stop on 39 and 40. Output 27 turns the cam, and the balls roll to the left return lane.
- **Clock eject.** The hole at the right rear, 45, emptied by output 28.
- **DMC bank**, 41 to 43: three drop targets, raised by 30.
- **DOC targets**, 25 to 27, and **McFly targets**, 33 to 37: stand-up targets.
- **Ramp.** One piece of plastic with two mouths. The left branch passes switch 30 in the rear left corner, the right branch 31 in the rear right corner. They meet in the middle, and one lane leads to the right return lane. So a ball from either ramp comes back at the right, and a ball from the lock at the left.
- **Spinner** 28, **bumpers** 46 to 48, **slingshots** 21 and 22.

## Play, as the ROM ran it

1. Start turns 23 on, and 26 serves a ball.
2. A DOC target flashes 15 and 16, a McFly target 4 and 14.
3. All three DMC targets down: 30 raises the bank and lamp 24 comes on. A ball on 29 is lifted to the lock, and as soon as it rests on 38, 26 serves the next one.
4. The same twice more, with lamps 23 and 22 and switches 39 and 40. The third ball on 40 makes 27 open the lock, and all three balls are in play.
5. In multiball the DMC bank lights the jackpots 47 and 56 at the ramps.
6. A drained ball on 10 is kicked into the trough by 25. After the last ball, 26 serves the next one.

Output 11 is off while the ball rolls and comes on for moments when a feature is made.

## Rules worth knowing

- **Skill shot.** A timer starts while the ball lies in the shooter lane. The left ramp, made in time and without another switch, gives one of four awards: extra ball, 100,000 times the ball in play, double score or the highest score of another player.
- **Skyway.** Ramp shots in a row pay 50,000 to 125,000 and then light the extra ball.
- **DeLorean million.** Each ramp shot spots a letter. With all eight a timer runs, 12 seconds from the factory, and each ramp shot pays 1,000,000.
- **Special** is lit at an outlane at 6X. The flipper buttons and slingshots move it to the other side.

The lock rule has three settings: EASY, the default, takes the DMC targets in any order; FACTORY asks for each ball to be locked before the next one counts; HARD wants the targets in sequence too.

## Placement

The frame is the playfield picture of the retained table, which shows a real board. Two bare boards from above and the undersides of three machines are fitted to it. Parts above the board and the letters of the back panel are placed by eleven photographs of finished machines through cameras. The spatial report names the basis of every place and what would settle the open ones.

The fourth bulb of output 7 was looked for in the manual's drawings and wiring pages, in the table's script, whose line for the output is commented out with the word "center", and on photographs of undersides, of a bare ramp on the bench and of ramps in place. None shows it. An owner can settle it in a minute: in the coil test, which bulb outside the back box flashes while the display reads FLASHER TOP CENT?
