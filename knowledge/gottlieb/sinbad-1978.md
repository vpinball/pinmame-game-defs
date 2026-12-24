# Sinbad (Gottlieb, 1978, solid state) - recreation knowledge

Gottlieb model 412 SS, February 1978, System 1, four players, 12,000 made (IPDB 2159). Design by Ed Krynski,
art by Gordon Morison. The electromechanical *Sinbad* and its two-player version *Eye Of The Tiger* are other
machines. PinMAME has two drivers for one physical game: `sinbad` (game PROM `412.cpu`) and `sinbadn` (`412no1.cpu`,
Norway), both with chimes.

One ball, four flippers, two pop bumpers, ten drop targets in four colours, one swinging target, two round standup
targets, four star rollover buttons, four top lanes, three side lanes with a rollover, eight passive 10-point contacts.
No hole, no slingshot and no kicking rubber.

## Sources and how far they go

The factory manual is not publicly available; IPDB lists it but withholds it for copyright. Names, wires and connectors
come from Inkochnito's technical chart, which was redrawn from the factory documents. It has been tested against
something else:

- Gottlieb's driver board schematic agrees in all outputs with transistor and pin, and the control board schematic in
  the pins of every switch line;
- the ROM's own switch test names every fitted scoring and coin switch by the chart's number; its solenoid test
  fires outputs 1-12 in order;
- 102 harness runs show what each switch scores, which lamps the ROM lights for it and which coil it fires;
- two versions of the table bind every switch to the same objects, but for one mistake (see Traps);
- photographs show 29 inserts, one for each playfield lamp of the chart, all slots and holes from above, the opening
  behind each insert on the back, and the switches, coils and lamp sockets from below.

The wire colours of the lamps rest on the chart alone.

The ROM runs need the shared System 1 chip A1752CF. The only available copy had one wrong bit; it was
corrected to the image PinMAME pins, as the runtime evidence states.

## Driving the game through PinMAME

- **Switches** are numbered as printed: tens digit = return, units digit = strobe. 1 means closed, except at
  **76**, the slam circuit. It is normally closed and PinMAME complements it: write 0 at rest and 1 for a slam.
- **Outhole (66)** must read 1 while the ball lies there, also at power-up. The ROM does not check it before a
  start: with the outhole empty the game starts anyway and pulses the kicker once.
- **Flippers**: write the buttons at 84 (left) and 82 (right). PinMAME answers with solenoids 47 and 48 for the
  two left flippers and 45 and 46 for the two right ones while solenoid 17 is on. The ROM never sees the buttons.
- **Solenoid 17** is computed by PinMAME from the two relays: Q on and T off. It comes on when the
  first ball leaves the outhole (about a second after the start if the outhole is empty), can drop out for some
  0.02 s at a later serve, and is also on in bookkeeping. Gate the flippers and the bumpers with the live signal,
  not with a game state of your own.
- **Two coil supplies.** Red wire, always on: the outhole kicker, the knocker, the chimes, the three target resets
  (solenoids 1-8), the Q and T relays and the coin lockout. Brown-black wire, through the contacts of T and Q and so
  only while solenoid 17 is on: the four flippers and both bumpers.
- **Pop bumpers**: fire them from the table when the ball touches them, if solenoid 17 is on. No output reports them.
  Pulse switch 14 when the coil has moved the mechanism, not on the touch: without power they do not score.
- **Lamps 1 and 2 are not lamps** but the Q and T relays. At power-up 1, 2 and 3 pulse together for some 0.25 s.
- **Drop target resets**: solenoid 6 raises the white target and the two yellow ones, 7 the three purple ones, 8 the
  four red ones.
- **Solenoids 3, 4 and 5** are the 10, 100 and 1,000 point chimes.
- **Lamp 13** is on while the bonus is above 10,000. It has no bulb.
- **During a tilt** the T relay cuts the supply of all controlled playfield lamps, but PinMAME goes on publishing
  the lamps the ROM wants lit. Darken them all while lamp 2 is on, the playfield bulb of lamp 4 included. The two
  backglass legends High Game to Date (3) and Shoot Again (4) have a direct supply and follow their outputs.
- **General illumination** has no address in PinMAME; the definition lists its three circuits on numbers of
  its own. So it does with the coils and the backglass legends that no output drives.
  The 26 playfield lamps go out with the T relay (lamp 2). The backbox and the two coin chute lamps stay on.
- **Displays**: 0-3 are the players' six digits, 4 the ball in play and the match number, 5 the credits.

## Rules in the ROM

Scores are for one switch closure, with three balls a game (S9 on) and with five. They hold for both ROMs, but the lit purple
and red rollovers pay differently in `sinbadn`; see Norway.

| Shot | Three balls | Five balls | Lit | Lit when |
| --- | ---: | ---: | ---: | --- |
| White, yellow or purple drop target | 3,000 | 500 | | |
| Red drop target | 3,000 | 3,000 | | |
| Yellow rollover | 500 | 500 | 5,000 | both yellow targets are down |
| White rollover, white standup target | 100 | 100 | 1,000 | the white target is down |
| Purple rollover | 1,000 | 1,000 | the same and an extra ball | the three purple targets are down |
| Red rollover | 5,000 | 5,000 | the same and the special | the four red targets are down |
| Swinging target, star button | 100 and an advance | 10 and an advance | | |
| Pop bumper | 100 | 100 | | |
| 10-point contact | 10 | 10 | | |

- **Bonus.** It starts each ball at 1,000 and ends at 15,000. Every drop target adds 1,000. Every fifth advance adds
  1,000 too and scores 1,000 points at once. The green loop (lamps 14-18) shows the advances.
- **Multiplier.** Only one chain counts: white gives 2X, white and yellow 3X, white, yellow and purple 4X, in whatever
  order they fell. Without the white target the bonus stays at 1X until all ten are down. Lamps 22, 20, 21 and 19 show
  2X, 3X, 4X and 5X: 20 is 3X and 21 is 4X.
- **All ten targets** light 5X and count out the bonus at once, five times; from that moment 55,000 for the usual
  11,000. Then all targets come up, the bonus is 1,000 again, and the chain starts over.
  With three balls a game 5X stays lit for the rest of the ball, so that the end of the ball counts five times too. With
  five balls it goes out.
- **Targets come up** only then and whenever a ball is served. A completed colour stays down.
- **Lit rollovers and targets** stay lit when collected, until the ball is over; what lit them can be collected again
  and again. In `sinbad` special and extra ball go out and can be lit once per ball.
- **Five balls: yellow and special.** The yellow bank lights one pair of rollovers only, first the two on the right (lamps
  33 and 34). Every pop bumper hit changes to the top and left pair (7 and 8) or back, and turns the special's lamp (5) off or
  on, once the red targets are down and until the special has been collected. With three balls all four stay lit, and so does the special.
- **Special.** A replay with S11 on. With S11 off it gives an extra ball.
- **Extra ball.** The player shoots again with the same ball number. Lamp 4 goes out at the first score.
- **Norway (`sinbadn`).** The lit special and the lit extra ball score 50,000 points in all, no replay and no extra ball.
  Their lamps stay on, and each further pass pays again. S11 changes nothing in that. This was run with three balls a
  game only.
- **New ball.** When the outhole switch opens, the banks are raised and the lamps start afresh. Solenoids 6, 7 and 8
  always follow in this order within about 0.6 s. The ROM pulses each once or twice, and that differs from ball to
  ball. Raise a bank on every pulse of its own output and do not count on a fixed sequence.
- **Ball without a score.** A ball that reaches the outhole before anything has scored does not count: the
  kicker serves it again and the ball number stays.
- **Players.** The replay button adds players 2 to 4 until the first score, then alternate ball by ball. Pressed
  after a score, with a credit left, it ends the game and starts a new one for one player.
- **Match.** With S10 on, the last two digits of the score matching the number shown after the game give one replay,
  as the card says.
- **Replay levels** are set in bookkeeping, steps 7-9. One photographed card prints 100,000, 170,000 and 240,000, one
  extra ball each; that is one machine's setting. From empty memory all three levels and the high score read zero.
- **Tilt** ends the ball (or the game, option S12): relay T pulls in, nothing scores and no bonus is counted. If
  the tilt costs only the ball, the outhole kicker still works, and T lets go when the kicked ball opens the
  outhole switch, just before the banks are raised. If it costs the game, T and Q drop at once. A slam
  ends the game too: the knocker sounds three times and Q drops about 1.4 s later.

The factory cards for five balls agree with all of this. No card for three balls has been found; those rules come from
the ROM alone.

## Mechanisms

| Switches | Targets | Reset |
| --- | --- | --- |
| 20; 21, 24 | white; yellow, left and right | solenoid 6, A-16570 |
| 30, 31, 34 | purple, from the left | solenoid 7, A-16570 |
| 50, 51, 60, 61 | red, from the front (left) to the rear | solenoid 8, A-17891 |

- **One plate, two coils.** The white, yellow and purple targets hang on one long plate under the playfield. It has
  two shafts: the coil at the left end lifts white and yellow, the one at the right end purple. Each coil is placed where it
  hangs, not at the targets.
- **Outhole.** The kicker (A-16570, solenoid 1) throws the ball right into the shooter lane. It is pulsed again
  while the switch stays closed. The plunger is manual and the lane has no switch.
- **Swinging target.** A plate on a horizontal axle in the middle of the playfield. The ball spins it, and one ball can
  give several closures. The two sides carry a sword at different angles, which look crossed when it spins.
- **Flippers.** Four A-17875 coils; each button moves the lower and the upper flipper of its side together.
- **Pop bumpers.** Two, with A-1496 coils, each fired by a contact of its own under the skirt.
- **Contacts the CPU does not read.** The firing contacts of the bumpers and the normally closed end-of-stroke contacts
  of the flippers. The definition lists them on numbers of its own, without a PinMAME address. Switch 14 only scores.
- **10-point contacts.** Eight leaf switches behind rubber, all in parallel. The spatial report says where each stands.
  Three of them stand in a notch behind a bank of targets.
- **Star buttons.** Their lamps belong to the general illumination and are always lit, although the playfield prints WHEN
  LIT beside them.
- **Tilt.** A pendulum in the cabinet and a weighted contact under the middle of the playfield, both
  normally open. The ball-roll tilt is on the slam circuit instead and is normally closed.
- **Backglass legends without an output.** The Q relay lights Game Over and Match between games, the T relay lights
  Tilt. Follow lamps 1 and 2. Ball in Play is printed on the glass and has no lamp.
- **Coin lockout.** Powered whenever the machine is on; the CPU has no control over it.

## Option switches

PinMAME's DIP numbers 1-8 are S4, S3, S2, S1, S8, S7, S6, S5; 9-24 are S9-S24.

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

In the runs a coin that came 0.92 or 1.02 s after one that counted earned nothing, while coins 1.72 s apart all
counted. Where the limit lies was not measured.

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
| S20 | no scoring chimes | scoring chimes |
| S21 | high score hidden, and no award for beating it | high score shown between games |
| S22 | no award | three credits for beating the high score, if S21 is on |
| S23 | silent coins | coin tune |

S15, S16 and S24 have no function. From empty memory PinMAME presets S9-S14, S17, S18 and S20-S23 on.

## Service

The test button inside the coin door steps through: 0 coins in chute 1, 1 coins in chute 2, 2 plays, 3 replays, 4
slam tilts, 5 extra balls, 6 tilts, 7-9 replay levels, 10 high score, 11 displays of players 1 and 3, 12 displays
of players 2 and 4, 13 lamps, then solenoids, then switches. The button on the CPU board (switch 56) is there to
clear the bookkeeping figure on display; a press of 0.3 s at step 0 changed nothing, and longer ones were not
tried.

## Traps

- One of the two pinned table scripts pulses switch 13 for the right bumper. Both bumpers are on 14; 13 is not wired.
- The table lights Same Player Shoots Again (lamp 4) on the playfield only. The backglass has a SHOOT AGAIN legend
  of its own, on the same output as far as the drawings tell. The factory drawing of the light box gives that legend
  and Game Over a #455 bulb, which flashes by itself; whether this game left the factory with them is not known.
- The table has no light for High Game to Date (lamp 3), a backglass legend.
- The table's walls for the 10-point contacts are the rubbers. The definition places the leaf switches themselves,
  which stand behind them.
- The table lets the light of a star button go out while the ball lies on it. In the machine the lamp stays on.
- The shared ROM code reacts to some positions the machine does not wire (11, 12, 13, 22, 23, 25, 32, 33, 35, 42, 43, 52,
  53, 62, 63, 73); 62, for one, lights most lamps at once. Leave them open.
