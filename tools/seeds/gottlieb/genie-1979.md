# Genie (Gottlieb, 1979) - recreation knowledge

Gottlieb model 435, October 1979, System 1 with the multi-mode sound board, four players, 6,800 made, a wide body (IPDB 997).
Design by Ed Krynski, art by Gordon Morison. PinMAME has one driver for it, `genie` (game PROM `435.cpu`, sound PROM `435.snd`).
*L'Hexagone* runs the same game PROM in another machine.

One ball, five flippers, three pop bumpers, one kicking rubber, a bank of seven and a bank of four drop targets, four round standup
targets, a spinning target, a kickout hole, five star rollover buttons, fifteen wire rollovers, ten passive 10-point contacts.

## Sources and how far they go

The factory manual is on Scribd (document 223468180); IPDB lists it but withholds it for copyright. Names, wires and connectors come from
Inkochnito's technical chart, which was redrawn from the factory documents, and are checked:

- the manual's switch matrix (C-19273), playboard solenoids (C-19271) and playboard illumination (C-19272) agree with the chart in every wire and pin but two, and correct three of its names (see Traps);
- the manual's location drawing has all 31 lamps, the rollovers, buttons, bumpers and drop targets where this record places those numbers;
- Gottlieb's driver board schematic agrees in all outputs with transistor and pin, and the control board schematic in the
  pins of every switch line;
- the ROM's own switch test names every fitted scoring and coin switch by the chart's number; its solenoid test
  fires outputs 1-12 in order;
- 90 harness runs show what each switch scores, which lamps the ROM lights for it and which coil it fires;
- two tables bind the switches and the lamps to the same parts, but for one mistake (see Traps);
- photographs show 31 inserts, one for each playfield lamp of the chart, every slot and hole from above, and the switches, coils and
  lamp sockets from below.

The ROM runs need the shared System 1 chip A1752CF. The only available copy had one wrong bit; it was
corrected to the image PinMAME pins, as the runtime evidence states.

## Driving the game through PinMAME

- **Switches** are numbered as printed: tens digit = return, units digit = strobe. 1 means closed, except at
  **76**, the slam circuit. It is normally closed and PinMAME complements it: write 0 at rest and 1 for a slam.
- **Outhole (66)** must read 1 while the ball lies there, also at power-up. The ROM does not check it before a
  start: with the outhole empty the game starts anyway and fires the kicker once.
- **Flippers**: write the buttons at 84 (left) and 82 (right). PinMAME answers with solenoids 47 and 48 for the
  two left flippers and 45 and 46 for the three right ones while solenoid 17 is on. The ROM never sees the buttons.
- **Solenoid 17** is computed by PinMAME from the two relays: Q on and T off. It comes on when the
  first ball leaves the outhole (about a second after the start if the outhole is empty) and is also on in bookkeeping. Gate the
  flippers, the bumpers and the kicking rubber with the live signal, not with a game state of your own.
- **Two coil supplies.** Always on: the outhole kicker, the knocker, the kickout hole, the two bank resets, the Q and T relays and
  the coin lockout. Through the contacts of T and Q, and so only while solenoid 17 is on: the five flippers, the three bumpers and the
  kicking rubber.
- **Pop bumpers**: fire them from the table when the ball touches them, if solenoid 17 is on. No output reports them.
  Pulse switch 53 (the two top ones) or 43 (the bottom one) when the coil has moved the mechanism, not on the touch: without
  power they do not score.
- **Kicking rubber**: fire it from the table too. It does not score.
- **Lamps 1 and 2 are not lamps** but the Q and T relays. At power-up 1, 2 and 3 pulse together for some 0.25 s.
- **Drop target resets**: solenoid 7 raises the four yellow targets, 8 all seven red and white ones.
- **Solenoids 3, 4 and 5** are commands to the sound board for 10, 100 and 1,000 points, not chimes. PinMAME makes the sound itself.
- **Lamps 37 to 44** have no bulb. The ROM keeps its 1X state (37) and the number of red (38-41) and white (42-44) targets that are
  down there.
- **During a tilt** the T relay cuts the supply of the controlled playfield lamps, but PinMAME goes on publishing
  most of the lamps the ROM wants lit. Darken them while lamp 2 is on, except Same Player Shoots Again (4): Genie's own sheet feeds that one ahead of the
  relay. High Game to Date (3), a backglass legend, has a direct supply too.
- **General illumination** has no address in PinMAME; the definition lists its three circuits on numbers of
  its own. So it does with the coils, the contacts and the backglass legends that no output drives.
  The playfield's lamps go out with the T relay (lamp 2). The backbox and the two coin chute lamps stay on.
- **Displays**: 0-3 are the players' six digits, 4 the ball in play and the match number, 5 the credits.

## Rules in the ROM

Scores are for one switch closure, with three balls a game (S9 on) and with five.

| Shot | Three balls | Five balls | Bonus |
| --- | ---: | ---: | ---: |
| 10-point contact | 10 | 10 | |
| Spinning target, each turn | 100 | 100 | 1,000 if lamp 5 is lit |
| Bottom pop bumper | 2,000 | 2,000 | |
| Top pop bumpers, three top star buttons | 2,000 | 200 | |
| Two front star buttons | 500 | 500 | 1,000 |
| A, B, C, D rollover, lit | 5,000 | 5,000 | 1,000 |
| A, B, C, D rollover, unlit | 2,000 | 500 | 1,000 |
| 500-point rollovers, center target | 500 | 500 | 1,000 |
| Special target, both extra ball targets | 500 | 500 | 1,000 |
| 3,000-point rollovers | 3,000 | 3,000 | |
| Outside rollovers | 10,000 | 10,000 | |
| Kickout hole | 10,000 | 5,000 | |
| Yellow target | 2,000 | 2,000 | 1,000, or the next multiplier |
| Red target | 2,000 | 2,000 | 1,000 |
| White target | 2,000 | 2,000 | 1,000 |
| White target with lamp 12 lit | 5,000 | 5,000 | 3,000 |
| All four yellow targets | +5,000 | +5,000 | |
| All four red, or all three white targets | +10,000 | +5,000 | |

- **Lanes.** Each letter has a top and a left lane and a lamp at each. Either lane puts out both lamps. When all four letters are made, in
  any order, lamp 11 comes on. Hitting the left extra ball target then lights all eight lanes again and gives an extra ball. The set can be made
  again in the same ball, but it gives no second extra ball.
- **Seven targets.** Red and white are two sets in one bank. Completing either raises all seven, so that the other set starts afresh. Red lights the
  special (17), white the right extra ball target (36), unless the ball has given its extra ball. Either lights lamp 12 until the ball is over.
- **Four yellow targets and the multiplier.** Every hit of a pop bumper or of a top star button turns lamp 6 on or off. A yellow target that drops
  while it is lit raises the multiplier by one, up to 5X, and adds no bonus; otherwise it adds 1,000 bonus. Lamps 21, 22, 20 and 19 show 2X, 3X, 4X and 5X: 21 is 2X
  and 20 is 4X.
- **Spinning target.** Either front star button lights it (5). In the runs a 10-point contact, a pop bumper or top button, a 500-point rollover, the special
  target, either extra ball target or the A rollover put it out. The target's own turns, the 3,000-point rollovers, the outside rollovers and the front buttons leave it lit.
- **Bonus.** It starts each ball at 1,000 and ends at 29,000. Lamps 23-31 show 1,000 to 9,000, 32 and 33 add 10,000 and 20,000. At the end of the ball it
  is counted out times the multiplier.
- **Kickout hole.** At 20,000 bonus lamp 18 comes on. The hole then counts out the bonus times the multiplier at once and the bonus starts
  again at 1,000. The ball is kicked out when that is done.
- **Special.** A replay with S11 on, once a ball. With S11 off it gives an extra ball.
- **Extra ball.** The player shoots again with the same ball number. Lamp 4 goes out at the first score. One extra ball for each ball in play.
- **New ball.** When the outhole switch opens, the banks are raised and the lamps start afresh. Solenoids 8, 7 and 6 follow in this order within
  a second, each once or twice. Targets that were down do not count for the next ball. Solenoid 6 also fires when a ball comes home, with the hole empty.
- **Ball without a score.** A ball that reaches the outhole before anything has scored does not count: the
  kicker serves it again and the ball number stays.
- **Players.** The replay button adds players 2 to 4 until the first score. Pressed
  after a score, with a credit left, it ends the game and starts a new one for one player.
- **Match.** With S10 on, a number is drawn after the game; matching the last two digits of the score gives a replay, as the card says.
- **Tilt** ends the ball (or the game, option S12): relay T pulls in, nothing scores and no bonus is counted, but the kickout hole still kicks the ball
  out. If the tilt costs only the ball, the outhole kicker works, and T lets go when the kicked ball opens the
  outhole switch, just before the banks are raised. If it costs the game, T and Q drop at once. A slam
  ends the game too: the knocker sounds three times and Q drops about 1.3 s later. The manual says coins and the replay button stay dead for three seconds.

The factory cards for three and for five balls agree with this table. They give "rollover buttons" 2,000 or 200 points; that is true of the
three at the upper left, while the two in front score 500, as the playfield prints.

## Mechanisms

| Switches, from the left | Targets | Reset |
| --- | --- | --- |
| 20, 21, 23, 24 | yellow | solenoid 7, A-18318 |
| 30, 70, 31, 71, 60, 74, 61 | red, white, red, white, red, white, red | solenoid 8, two A-18102 |

- **Resets.** The seven-target bank has a coil at each end, both on solenoid 8. The four-target bank has one at its right end.
- **Outhole.** The kicker (A-16570, solenoid 1) throws the ball right into the shooter lane. It is pulsed again
  while the switch stays closed. The plunger is manual and the lane has no switch.
- **Kickout hole.** At the upper right, A-16570. In the runs it fires about 1.5 s after the ball fell in, or when the bonus has been counted.
- **Flippers.** Five A-17875 coils. The left button works the bottom left flipper, and a contact on that one the top left flipper. The right button works two
  flippers at the right side, and a contact on the front one the top right flipper, which stands left of the middle, opposite the top left one. The top
  flippers so follow a moment after the bottom ones.
- **Pop bumpers.** The two at the top have A-1496 coils, the one at the left side the weaker A-5194. Each is fired by a contact of its own under the skirt.
- **Kicking rubber.** One, at the lower left, A-5194, with two contacts in parallel behind the rubber.
- **Spinning target.** A stem goes from the right end of its axle through a hole in the playfield to the switch.
- **10-point contacts.** Ten leaf switches behind rubber, all in parallel: seven in round holes, three in notches behind the two target banks. The
  spatial report says where each stands.
- **Star buttons.** Their lamps belong to the general illumination and are always lit.
- **Tilt.** A contact in the cabinet and a weighted one under the playfield, both
  normally open and alive only while the Q relay is on. The ball-roll tilt is on the slam circuit instead and is normally closed.
- **Backglass legends without an output.** The Q relay lights Ball in Play during a game and Game Over and Number to Match between games, the T relay lights
  Tilt. Follow lamps 1 and 2.
- **Coin lockout.** Powered whenever the machine is on; the CPU has no control over it.

- **Flippers' bats.** The two upper ones are small (C-11241), the three lower ones long (C-13150).
- **Gates.** A one-way ball gate (A-3290) stands where the shooter lane comes out at the upper right; a hanging wire gate (A-17299) closes the gap between the seven-target bank and the top lanes.
- **Movable posts.** The factory drilled a liberal and a conservative position for the posts at the right of the left lanes, along the right plastic, at the two right targets
  and above the right return lane. The excerpt of the manual lists rubbers, posts, guides and caps.

## Option switches

PinMAME's DIP numbers 1-8 are S4, S3, S2, S1, S8, S7, S6, S5; 9-24 are S9-S24. 29 and 32 are the two switches of the sound board.

Chute 1 adds S1 = 1, S2 = 2, S3 = 4 and S4 = 8; chute 2 does the same with S5-S8.

| Setting | Credits | Setting | Credits |
| ---: | --- | ---: | --- |
| 0 | 1 per coin | 8 | 2 per coin |
| 1 | 9 per coin | 9 | 1 on every second coin |
| 2 | 5 per coin | 10 | 6 per coin |
| 3 | 4 on every second coin | 11 | 5 on every second coin |
| 4 | 3 per coin | 12 | 4 per coin |
| 5 | 2 on every second coin | 13 | 3 on every second coin |
| 6 | 7 per coin | 14 | 8 per coin |
| 7 | 1 and 2 in turn | 15 | 1 on the third coin |

| Switch | Off | On |
| --- | --- | --- |
| S9 | 5 balls | 3 balls |
| S10 | no match | match |
| S11 | special gives an extra ball | special gives a replay |
| S12 | tilt ends the game | tilt ends the ball |
| S13 | credits hidden | credits shown |
| S14 | silent start | start tune |
| S17, S18 | both off: 5 credits at most | both on: 15; S17 only: 10; S18 only: 8 |
| S19 | chute 2 has its own price | chute 2 costs the same as chute 1 |
| S20 | no scoring sounds | scoring sounds |
| S21 | high score hidden, and no award for beating it | high score shown between games |
| S22 | no award | three credits for beating the high score, if S21 is on |
| S23 | silent coins | coin tune |

S15, S16 and S24 have no function.

The two switches of the sound board read the other way round in PinMAME. On the board a closed switch pulls its line to ground; PinMAME passes the DIP's value on
as the level of the line.

| Switch on the board | Off | On | PinMAME |
| --- | --- | --- | --- |
| S1 | sounds | tones | DIP 32: 1 = sounds, 0 = tones |
| S2 | a tune every six minutes between games | no tune | DIP 29: 1 = tune, 0 = no tune |

Set DIP 32 to 1 for the game's own sounds. The option dialogs of both tables call that value "tones". This rests on the manual, the board's schematic,
PinMAME's source and the program of the sound chip (`6530sys1.bin`), which at 0D56 reads the port, masks bit 4 and skips the idle timer when it is 0. Nobody listened to it.

## Service

The test button inside the coin door steps through: 0 coins in chute 1, 1 coins in chute 2, 2 plays, 3 replays, 4
slam tilts, 5 extra balls, 6 tilts, 7-9 replay levels, 10 high score, 11 displays of players 1 and 3, 12 displays
of players 2 and 4, 13 lamps, then solenoids, then switches. The button on the CPU board (switch 56) sets the
bookkeeping figure on display to zero, and the next press of the test button enters the zero. Replay scores and the high score are set
the same way: clear them, raise them in steps of 10,000 with the replay button, go on with the test button. In a run a short press at step 0 changed nothing. The sound board has a
test button of its own (switch -1), which plays all its tunes and sounds.

## Traps

- The chart prints "C" Rollover for 14 too, "#5 White" for 74 and wire 366 for the spinning target. The factory's sheet has D, #6 and 866.
- Chart and switch sheet give three outside rollovers (73). The manual's location drawing has two, and so have the boards.
- The factory's illumination sheet prints 36 playboard lights besides three in the bumpers and one in the hole. The photographs show 36 in all.
- In one table the hit handlers of the last two targets of the seven are swapped: 61 and 74 report each other. 61 is the last one on the right.
- The same table has two slingshots that score 10 points. The machine has one kicking rubber, which does not score.
- The manual's light box sheet has a Shoot Again light on lamp 4. Photographs of the backglass show no legend for it.
- The shared ROM code reacts to some positions the machine does not wire (12, 15, 22, 25, 32, 34, 35, 42, 52, 62, 72). Leave them open.
