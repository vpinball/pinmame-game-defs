# Count-Down (Gottlieb, 1979) - recreation knowledge

Gottlieb model 422, April 1979, System 1, four players, 9,900 made (IPDB 573). Design by Ed Krynski,
art by Gordon Morison. The electromechanical two-player version is *Space Walk*. PinMAME has one
driver, `countdwn` (game PROM `422.cpu`, 3-tone sound), and there is one physical edition.

One ball, four flippers, one pop bumper, sixteen drop targets in four banks, one kick-out hole, two star
rollovers, six rollover lanes, ten passive 10-point contacts. There are no slingshots: the triangles above
the lower flippers hold plain rubber with a scoring contact.

## Sources and how far they go

The factory manual and schematic are not publicly available. Names, wires and connectors come from
Inkochnito's technical chart, which was redrawn from the factory documents. Each part of it has been
tested against something else:

- the PinRepair guide reproduces a few of Gottlieb's own drawings. Count-Down's playfield coil circuit and the
  driver board schematic agree with the chart in every shared row: all 44 outputs with transistor and pin, and
  the wires and part numbers of eight coils and relays. So do the pins of all 13 switch lines on the control
  board schematic, which has one more for the tilt strobe;
- the ROM's own switch test shows every fitted matrix switch under the chart's number, except the test button (00)
  and the tilt (04), which the runs show by what they do; its solenoid test fires outputs 1-12 in order;
- Gottlieb's common System 1 drawings of the bottom board and the light box give the same wire numbers as the chart
  for the coils' supply, the flippers, the lighting and the backglass legends, and add the connector pins;
- 91 harness runs show what each switch scores, which lamps the ROM lights for it and which coil it fires;
- photographs of the underside show the chart's wire colours on the drop targets and on lamps 35 and 36;
- two known-working tables use the same addresses (one descends from the other, so they count once).

The wire colours of the other lamps and of the switches rest on the chart alone.

The ROM runs need the shared System 1 chip A1752CF. The only available copy had one wrong bit; it was
corrected to the image PinMAME pins, as the runtime evidence states.

## Driving the game through PinMAME

- **Switches** are numbered as printed: tens digit = return, units digit = strobe. 1 means closed, except at
  **76**, the slam circuit. It is normally closed and PinMAME complements it: write 0 at rest and 1 for a
  slam.
- **Outhole (66)** must read 1 while the ball lies there, also at power-up. The ROM does not check it before
  a start: with the outhole empty the game starts anyway and pulses the kicker once.
- **Flippers**: write the buttons at 84 (left) and 82 (right). PinMAME answers with solenoid 48 for the left pair
  and 46 for the right pair while solenoid 17 is on. Both flippers of a side move together. 47 and 45 are copies.
  The ROM never sees the buttons.
- **Solenoid 17** is computed by PinMAME from the two relays: a game is on and not tilted. Gate the flippers
  and the bumper with it.
- **Pop bumper**: fire it from the table when the ball touches it while solenoid 17 is on, and pulse switch 51. No
  output reports it.
- **Lamps 1, 2, 17 and 18 are not lamps.** 1 and 2 are the Q and T relays; 17 and 18 raise the yellow and the
  blue bank. The other two banks are on solenoids 7 (green) and 8 (red). In play all four resets are short
  pulses of 0.1 to 0.3 s, while the lamp test holds 17 and 18 for five seconds: act on the rising edge. In the
  runs the ROM fired them only while solenoid 17 was on; at any other time they would have no power.
- **Solenoids 3, 4 and 5** are the 10, 100 and 1,000 point tones.
- **Lamp 37** is on while the multiplier is 1X. It has no bulb and no driver.
- **During a tilt** the T relay cuts the supply of all controlled playfield lamps, but PinMAME goes on
  publishing the lamps the ROM wants lit. Darken them all while lamp 2 is on. The two controlled legends of the
  backglass, High Game to Date (3) and Shoot Again (4), keep their supply.
- **General illumination** has no address. The playfield circuit, 18 lamps, goes out with the T relay (lamp 2) as well.
  The backbox circuit and the two lamps of the coin chutes stay on.
- **Four legends of the backglass** have no address either. Ball in Play is lit while lamp 1 is on, Game Over and
  Number to Match while it is off, Tilt while lamp 2 is on.
- **Displays**: 0-3 are the players' six digits, 4 the ball in play and the match number, 5 the credits.

## Rules in the ROM

Scores below are for one switch closure. They are the same with three and with five balls a game (S9), except
for completing a bank.

| Shot | Unlit | Lit | Lit when |
| --- | ---: | ---: | --- |
| Drop target | 500 + bonus step | 5,000 + bonus step | its bank has been completed in this ball |
| Completing a bank, three balls a game | 5,000 extra | 5,000 extra | |
| Completing a bank, five balls a game | nothing extra | nothing extra | |
| Bottom lane | 1,000 | 5,000 | the bank of its colour has been completed in this ball |
| Star rollover | 100 | 1,000 | lamps 11 and 12 take turns |
| Hole | 500 | 5,000 | lamp 13, together with lamp 11 |
| Upper left lane | 500 + bonus step | also an extra ball | lamp 16 |
| Upper right lane | 500 + bonus step | also the special | lamp 14 |
| Pop bumper | 1,000 | | |
| 10-point contact | 10 | | |

- **Alternating lamps.** A ball starts with the right star button (11) and the hole (13) lit. Each 10-point
  contact swaps them with the left star button (12).
- **Bonus.** Starts at 1,000 and climbs in steps of 1,000 to 20,000. Lamps 23-31 are 1,000 to 9,000, 32 is
  10,000 and 33 is 20,000; from 11,000 to 19,000 lamp 32 burns together with the lamp for the rest. It is
  counted out times the multiplier when the ball reaches the outhole.
- **Count-down hole.** At 20,000 lamp 15 lights. The hole then pays its own value plus the bonus times the
  multiplier and puts the bonus back to 1,000. The multiplier stays.
- **Multiplier.** Green gives 2X, then yellow 3X, red 4X and blue 5X. The ROM counts how far this chain is
  complete without a gap. The order in which the banks fall does not matter: red and blue first change
  nothing, and yellow after red and green ends at 4X (3X flashes up on the way). The card calls this "sequential order".
- **Extra ball and special.** With five balls a game the lanes light after two and three completed banks, as
  the instruction card says. With three balls they light after one and two. One extra ball per ball in play.
- **New ball.** When the outhole switch opens, all four banks are raised and the bank lamps, lanes and
  multiplier go out. A game started with the outhole already empty sets up ball 1 at once.
- **Ball without a score.** A ball that reaches the outhole before anything has scored does not count: the
  kicker serves it again and the ball number stays. A tilted ball does count, with or without a score.
- **Players.** The replay button adds players 2 to 4 during the first ball. Players alternate ball by ball.
- **Tilt** ends the ball (or the game, option S12): relay T pulls in, nothing scores and no bonus is counted.
  If the tilt costs only the ball, the outhole kicker still works, and T lets go when the kicked ball opens the
  outhole switch, a tenth of a second before the banks are raised. If it costs the game, T and Q drop at once
  and the ball stays in the outhole until the next game. A slam ends the game too: the
  knocker sounds four times and Q drops about a second and a half after the contact opens.

## Mechanisms

- **Drop targets.** Numbering follows the wires: red front to rear, blue rear to front, green and yellow left
  to right. Each bank has one reset coil (A-18318) that lifts all four. All four coils hang on the pop bumper's supply
  wire, behind the contacts of the T and Q relays. The yellow and blue coils are switched
  by 2N5875 transistors under the rear of the playfield, which the lamp drivers Q17 and Q18 control. A switch
  stays closed until its target is up again.
- **Hole.** Top centre, between the green and the yellow bank. The kicker (A-16570, solenoid 6) fires after
  the points and any bonus have been counted, which takes several seconds with a full bonus. A ball that stays
  in the hole scores again.
- **Outhole.** The kicker (A-16570, solenoid 1) throws the ball right into the shooter lane. It fires once for
  each ball it serves and is pulsed again while the switch stays closed. After the last ball of a game it stays
  quiet until the next game starts. The plunger is manual and the lane has no
  switch.
- **Pop bumper.** A-1496 coil. One stack of contacts stands behind it: the skirt closes the contact that fires the
  coil, and the moving coil closes the one that scores (switch 51).
- **Flippers.** Four A-17875 coils, 2.8 ohms to pull and 40 ohms to hold. A normally closed contact at each flipper
  bridges the hold winding until the end of the stroke. The short upper flippers stand at the lower ends of the upper
  side lanes.
- **Playfield lighting.** Sixteen lamps under the plastics, one in the bumper's cap, and one behind the hole that lights
  it from inside. Neither of the two retained tables has the last one.
- **10-point contacts.** Ten leaf switches in parallel, behind rubber: two at each top bank, one next to each
  upper side lane, one behind each side bank, one in each lower triangle.
- **Tilt.** A pendulum in the cabinet and a weighted contact under the playfield beside the left lower
  flipper, both normally open. The ball-roll tilt is on
  the slam circuit instead and is normally closed.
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

| Switch | Off | On |
| --- | --- | --- |
| S9 | 5 balls | 3 balls, with 5,000 for each completed bank |
| S10 | no match | match |
| S11 | special gives an extra ball | special gives a replay |
| S12 | tilt ends the game | tilt ends the ball |
| S13 | credits hidden | credits shown |
| S14 | silent start | start tune |
| S17, S18 | both off: 5 credits at most | both on: 15; S17 only: 10; S18 only: 8 |
| S19 | chute 2 has its own price | chute 2 costs the same as chute 1 |
| S20 | no scoring tones | scoring tones |
| S21 | high score hidden, and no award for beating it | high score shown between games |
| S22 | no award | three credits for beating the high score, if S21 is on |
| S23 | silent coins | coin tune |

S15, S16 and S24 have no function. From empty memory PinMAME presets S9-S14, S17, S18 and S20-S23 on.

## Service

The test button inside the coin door steps through: 0 coins in chute 1, 1 coins in chute 2, 2 plays, 3
replays, 4 slam tilts, 5 extra balls, 6 tilts, 7-9 replay levels, 10 high score, 11 displays of players 1 and
3, 12 displays of players 2 and 4, 13 lamps, then solenoids, then switches. The button on the CPU board
(switch 56) is there to clear the bookkeeping figure on display. Held for three seconds at step 0 it did, but
the figure was back when the test was entered again; a short press did nothing. The other steps were not tried.

## Traps in the available tables

- The chart gives lamps 7 and 35 one name and 8 and 36 another. 7 and 8 stand beside the blue and yellow
  banks, 35 and 36 above the lanes: photographs show the wires of L35 and L36 at the lane inserts, and both
  tables agree.
- The shared ROM code reacts to some positions the machine does not wire (12, 15, 22, 42, 54, 62, 72). Leave
  them open.
- VPW's table has the red targets in the opposite order, #1 at the rear. The wires at the switches show #4 at
  the rear in two photographs, as in JPSalas's table.
