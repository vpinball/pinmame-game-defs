# Joker Poker (Gottlieb, 1978, solid state) - recreation knowledge

Gottlieb model 417 SS, June 1978, System 1, four players, 9,280 made (IPDB 1306). Design by Ed Krynski,
art by Gordon Morison. The electromechanical *Joker Poker* of the same year is another machine. PinMAME has
one driver, `jokrpokr` (game PROM `417.cpu`, chimes), and there is one physical solid-state edition.
PinMAME's source comment dates it August 1978; IPDB corrected that to June from Gottlieb documents.

One ball, three flippers, two pop bumpers, one kicking rubber, fifteen drop targets, one standup target, eight
rollover lanes, ten passive 10-point contacts. No hole and no spinner.

## Sources and how far they go

The factory manual is not publicly available. Names, wires and connectors come from Inkochnito's technical
chart, which was redrawn from the factory documents. It has been tested against something else:

- the PinRepair guide reproduces the switch matrix sheet of the Joker Poker manual. All 27 fitted switches agree
  with the chart in name, wire and pins. The chart leaves out one pin, A1J6-7 for strobe 4;
- Gottlieb's driver board schematic agrees in all 44 outputs with transistor and pin, and the control board
  schematic in the pins of every switch line;
- the ROM's own switch test names every fitted scoring and coin switch by the chart's number; its solenoid test
  fires outputs 1-12 in order;
- 97 harness runs show what each switch scores, which lamps the ROM lights for it and which coil it fires;
- photographs of a bare playfield show 21 inserts, one for each playfield lamp of the chart, and all the slots and
  holes; its back shows the opening behind each insert, where the lamps are placed; one from below shows the
  switches, the coils and all lamp sockets but one in place.

The wire colours of the lamps rest on the chart alone.

The ROM runs need the shared System 1 chip A1752CF. The only available copy had one wrong bit; it was
corrected to the image PinMAME pins, as the runtime evidence states.

## Driving the game through PinMAME

- **Switches** are numbered as printed: tens digit = return, units digit = strobe. 1 means closed, except at
  **76**, the slam circuit. It is normally closed and PinMAME complements it: write 0 at rest and 1 for a slam.
- **Outhole (66)** must read 1 while the ball lies there, also at power-up. The ROM does not check it before a
  start: with the outhole empty the game starts anyway and pulses the kicker once.
- **Flippers**: write the buttons at 84 (left) and 82 (right). PinMAME answers with solenoids 47 and 48 for the
  left flipper and 45 and 46 for the two right ones while solenoid 17 is on. The ROM never sees the buttons.
- **Solenoid 17** is computed by PinMAME from the two relays: Q on and T off. It comes on when the
  first ball leaves the outhole (about a second after the start if the outhole is empty), can drop out for some
  0.02 s at a later serve, and is also on in bookkeeping. Gate the flippers, the bumpers, the kicking rubber and the
  reset of the kings with the live signal, not with a game state of your own.
- **Two coil supplies.** Red wire, always on: the outhole kicker, the knocker, the chimes, the resets of the ten and
  jacks, queens and aces (solenoids 1-8), the Q and T relays and the coin lockout. Brown-black wire, through the
  contacts of T and Q and so only while solenoid 17 is on: the three flippers, both bumpers, the kicking rubber and
  the reset of the kings.
- **Pop bumpers and kicking rubber**: fire them from the table when the ball touches them, if solenoid 17 is on. No
  output reports them. Pulse switch 10 or 40 when the coil has moved the mechanism, not on the touch: without power
  they do not score. The ten passive contacts at 40 close by the ball alone.
- **Lamps 1, 2 and 17 are not lamps.** 1 and 2 are the Q and T relays; 17 raises the kings. In play it is a
  short pulse, while the lamp test holds it for seconds: act on the rising edge, if solenoid 17 is on. The coil
  has the supply of the flippers and bumpers, behind the Q and T relays; the ROM never fires it without. At
  power-up 1, 2 and 3 pulse together for some 0.27 s. The other banks are on solenoids 6 (ten and jacks), 7
  (queens) and 8 (aces and joker).
- **Solenoids 3, 4 and 5** are the 10, 100 and 1,000 point chimes.
- **Lamps 29-33** tell which rank the ball spots: aces, kings, queens, jacks, ten. They have no bulb.
- **During a tilt** the T relay cuts the supply of all controlled playfield lamps, but PinMAME goes on publishing
  the lamps the ROM wants lit. Darken them all while lamp 2 is on, the playfield bulb of lamp 4 included. The two
  backglass legends High Game to Date (3) and Shoot Again (4) have a direct supply and follow their outputs.
- **General illumination** has no address in PinMAME; the definition lists its three circuits on numbers of
  its own. So it does with the coils and the backglass legends that no output drives.
  The 19 playfield lamps go out with the T relay (lamp 2). The backbox and the two coin chute lamps stay on.
- **Displays**: 0-3 are the players' six digits, 4 the ball in play and the match number, 5 the credits.

## Rules in the ROM

Scores are for one switch closure, with three balls a game (S9 on) and with five.

| Shot | Unlit | Lit | Lit when |
| --- | ---: | ---: | --- |
| Drop target | 500 | 5,000 | the bonus lamp of its rank is lit |
| Completing ten and jacks, queens, kings, or aces and joker | 5,000 extra | 5,000 extra | |
| Lane A, B or C, top or bottom | 500 | 5,000 | no ball has passed a lane of that letter in this ball |
| Extra ball target | 500 | 500 and an extra ball | lamp 20 |
| Special rollover | 500 | 500 and the special | lamp 19 |
| Pop bumper, three balls | 1,000 | | |
| Pop bumper, five balls | 100 | | |
| 10-point contact | 10 | | |

- **Ranks and bonus.** Each rank has a bonus lamp: ten 1,000, jacks 2,000, queens 3,000, kings 4,000, aces 5,000.
  Dropping all targets of a rank lights it for the rest of the ball. The ten and the jacks count as two ranks but
  as one reset group: they come up when all three are down.
- **Spotted rank.** Every ball starts with one bonus lamp lit as a gift. With three balls: ten, queens, aces. With
  five: ten, jacks, queens, kings, aces.
- **5X bonus.** Lamp 28 lights when the spotted rank itself is completed. Completing others does not help.
- **Counting out.** In the outhole the lit ranks are added up, five times with lamp 28; the yellow arrows (18,
  16, 15, 13, 14 for 1,000 to 5,000) flash along.
- **Lanes.** A ball through any lane of a letter puts out all lamps of that letter: A 23 and 27, B 21, 25 and 26,
  C 22 and 24.
- **Extra ball and special.** Completing the aces, or all three letters, lights both lamps with three balls a game.
  With five balls it lights the extra ball only, and the special also needs the kings. Each can be lit once per
  ball: completing the aces again does not bring it back, the next ball does.
- **Special.** A replay with S11 on. With S11 off it gives an extra ball.
- **New ball.** When the outhole switch opens, all four groups are raised, the lane lamps come on, and bonus, 5X
  and uncollected awards are gone. The coils follow one another over about a second, always in the order kings,
  aces, ten and jacks, queens. The ROM pulses each of the last three once or twice, and that differs from ball
  to ball: in the run `gameplay` the first serve pulses the aces twice, in `spotted-groups-3-balls` the second
  serve pulses the queens twice instead. Raise a bank on every pulse of its own output and do not count on a
  fixed sequence. A game started with the outhole already empty goes through the same sequence without waiting
  for the switch: one kick a second after the button, then relay Q and the resets.
- **Ball without a score.** A ball that reaches the outhole before anything has scored does not count: the
  kicker serves it again and the ball number stays. A tilted ball does count, with or without a score.
- **Players.** The replay button adds players 2 to 4 until the first score, then alternate ball by ball. Pressed
  after a score, with a credit left, it ends the game and starts a new one for one player; without a credit it
  does nothing.
- **Match.** With S10 on, the last two digits of the score matching the number shown after the game give one replay,
  as the card says.
- **Replay levels** are set in bookkeeping, steps 7-9. The photographed card prints 180,000, 250,000 and 310,000,
  one replay each; that is one machine's setting. From empty memory all three levels and the high score read zero.
- **Tilt** ends the ball (or the game, option S12): relay T pulls in, nothing scores and no bonus is counted. If
  the tilt costs only the ball, the outhole kicker still works, and T lets go when the kicked ball opens the
  outhole switch, just before the banks are raised. If it costs the game, T and Q drop at once. A slam
  ends the game too: the knocker sounds four times and Q drops about a second and a half later.

The card for three balls agrees with all of this. No card for five balls has been found; those rules come from the
ROM alone.

## Mechanisms

Drop targets are numbered from the left as the player sees them, the kings from the rear:

| Switches | Cards | Reset |
| --- | --- | --- |
| 21; 22, 23 | ten of hearts; jacks of spades, hearts | solenoid 6, A-18102 |
| 31, 32, 33 | queens of diamonds, spades, hearts | solenoid 7, A-18102 |
| 41, 42, 43, 44 | kings of spades, diamonds, clubs, hearts | lamp 17, A-18318 |
| 50, 51, 52, 53, 54 | ace of diamonds, spades, joker, ace of clubs, hearts | solenoid 8, A-17891 |

- **Reset coils.** Each hangs under the playfield beside its targets and is placed there, not at the targets.
- **Drop targets.** The ten stands alone at the left side, away from the jacks, but one plate and one coil lift all
  three. The coil of the kings is switched by a 2N5875 transistor under the playfield, which lamp driver Q17
  controls; its supply passes the Q and T relays. A switch stays closed until its target is up again.
- **Outhole.** The kicker (A-5195, solenoid 1) throws the ball right into the shooter lane. It is pulsed again
  while the switch stays closed. The plunger is manual and the lane has no switch.
- **Pop bumpers.** Two, with A-1496 coils, each fired by a contact of its own under the skirt.
- **Kicking rubber.** Only the left triangle has one (A-5194), fired by two leaf switches behind the rubber. The
  right triangle has plain rubber with a 10-point contact.
- **Contacts the CPU does not read.** The firing contacts of the bumpers and of the kicking rubber and the normally
  closed end-of-stroke contacts of the flippers. The definition lists them on numbers of its own, without a PinMAME
  address. Switches 10 and 40 only score.
- **Flippers.** Three A-17875 coils. The short upper flipper moves with the lower right one.
- **10-point contacts.** Ten leaf switches behind rubber, and an eleventh that the kicking rubber's arm closes, all in
  parallel. The spatial report says where each stands. Four of them stand in a notch behind a bank of targets.
- **Tilt.** A pendulum in the cabinet and a weighted contact under the playfield behind the left flipper, both
  normally open. The ball-roll tilt is on the slam circuit instead and is normally closed.
- **Backglass legends without an output.** The Q relay lights Ball in Play during a game, and Game Over and Match
  between games. The T relay lights Tilt. Follow lamps 1 and 2.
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

In the runs a second coin 0.9 s after the first earned nothing, while coins 1.7 s apart all counted. Where the
limit lies was not measured.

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

- The table lights Same Player Shoots Again (lamp 4) on the playfield only. The backglass has a SHOOT AGAIN legend
  of its own, on the same output as far as the drawings tell. The factory drawing of the light box gives that legend
  and Game Over a #455 bulb, which flashes by itself; whether this game left the factory with them is not known.
- The table has no light for High Game to Date (lamp 3), a backglass legend.
- The table's walls for the 10-point contacts are the rubbers. The definition places the leaf switches themselves,
  which stand behind them: up to 0.03 of the playfield away behind the four banks, less than 0.01 elsewhere.
- Some IDs still say `unresolved`, because an ID never changes once tables can bind to it. Nothing is open about
  them: `availability` and the notes say what the address does.
- The shared ROM code reacts to some positions the machine does not wire (15, 24, 25, 34, 35, 62, 63, 64, 72, 73,
  74): 72, for one, acts like a completed bank, and 62 lights most lamps at once. Leave them open.
