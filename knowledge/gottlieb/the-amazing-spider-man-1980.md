# The Amazing Spider-Man (Gottlieb, 1980) - recreation knowledge

Gottlieb model 653, May 1980, System 80 with the sound-only board, four players, 7,625 made, a wide body (IPDB 2285). Design by Ed Krynski, art by
Gordon Morison. PinMAME has two drivers: `spidermn`, the production game with six-digit score displays, and `spiderm7`, a
conversion of 2008 for seven-digit ones. The conversion keeps the game and sound PROMs and replaces the two system ROMs; in the runs made with both, it
behaved like the original.

One ball, four flippers, two pop bumpers, two kicking rubbers, a bank of five and a bank of three drop targets, two standup targets, a spinning
target, three kick-out holes, one star-shaped rollover button, eight wire rollovers.

## Sources and how far they go

- The factory manual, as page images: operation, option switches, connector lists, location drawing and the schematics of both playboard sheets, the
  switch matrix, the driver board, the bottom board and the front door. The sheets agree with each other on every pin and wire except for the
  two lamp numbers named under Traps.
- 56 harness runs. A small model of the rules below plays each game along with the ROM and has to show the same score, lamps, credits and
  ball number after each step.
- Three table scripts, which bind the switches, lamps and solenoids to the same parts.
- Photographs of two stripped boards from above and two complete undersides, two factory instruction cards, the backglass and the lamp panel.

## Driving the game through PinMAME

- **Switches** are numbered as printed: tens digit = strobe, units digit = return. 1 means closed. The exception is **-1**, the slam line: it is
  normally closed, and PinMAME publishes 1 when it is open. Hold it at 0.
- **Outhole (67)** must read 1 while the ball lies there, also at power-up. The ROM fires the kicker until the switch opens, about every two seconds.
- **Flippers**: write the buttons at 112 (right) and 114 (left). PinMAME answers with solenoids 45 and 46 for the right pair and 47 and 48 for
  the left pair while solenoid 10 is on. The ROM never sees the buttons.
- **Solenoid 10** is computed by PinMAME: relay Q (lamp 0) on and relay T (lamp 1) off, that is a game without a tilt. Gate the flippers, the pop
  bumpers and the kicking rubbers with it.
- **Two coil supplies.** Always on: the hole kickers, the bank resets, the outhole, the knocker and the coin lockout. Through the contacts of T and
  Q, and so only while solenoid 10 is on: the flippers, the pop bumpers and the kicking rubbers.
- **Pop bumpers and kicking rubbers**: fire them from the table when the ball touches them, if solenoid 10 is on. No output reports them. Pulse switch 72
  for a bumper and 42 for a kicking rubber.
- **Lamps 0, 1 and 2 are not lamps** but the relays Q and T and the coin lockout. T pulses at power-up.
- **Lamp 48** is the inverse of lamp 44 and has no bulb. Lamps 49 to 51 are made the same way, as the inverse of 45 to 47, and do have bulbs: the
  A, the B and the rollover button light are lit when the lamp they lead to is not.
- **During a tilt** relay T cuts the supply of the controlled playfield lamps and of the general illumination. PinMAME goes on publishing what the
  ROM wants lit, so darken lamps 12 to 47 and 49 to 51 and the playfield's illumination while lamp 1 is on. Shoot Again (3), the backglass
  lamps and the coin chute lights stay on.
- **General illumination** is the reverse of lamp 1. PinMAME publishes it at G.I. address 0 in its physical output mode only, so follow lamp 1.
- **Displays**: 0 to 3 are the players' scores, 4 and 5 the credits, 6 and 7 the ball in play and, after the game, the match number.

## Rules in the ROM

Scores are for one switch closure, with three balls a game (S17 on) and with five.

| Shot | Three balls | Five balls | Bonus |
| --- | ---: | ---: | ---: |
| 10-point contact | 10 | 10 | |
| 50-point contact, kicking rubber | 50 | 50 | |
| Pop bumper, unlit / lit (47) | 100 / 1,000 | 100 / 1,000 | |
| Spinning target, each turn, unlit / lit (28) | 100 / 1,000 | 100 / 1,000 | 0 / 1,000 |
| Rollover button, first hit of the game / later | 1,000 / 100 | 1,000 / 100 | |
| A or B rollover, lit (49, 50) / unlit | 5,000 / 500 | 5,000 / 500 | with lamp 25 lit 5,000 (three balls) or 3,000 (five) |
| Return and outside rollovers, lit (45, 46) | 5,000 and the next multiplier | the same | 1,000 |
| Return and outside rollovers, unlit | 500 | 500 | 1,000 |
| Drop target | 3,000 | 500 | 1,000 |
| Right target with its spot lit (15-19) | 10,000 and the next multiplier | the same | |
| Completing the left bank | +5,000 | +5,000 | |
| Hole, lit (12-14) / unlit | 5,000 / 500 | 5,000 / 500 | 1,000 |
| Top target | 500 | 500 | |
| Side target, unlit / lit (23) | 500 / 5,000 and the special | the same | 1,000 |

- **Holes.** Making 1, 2 and 3 in any order lights the three hole lamps again, adds one lit spot at the right bank and lights lamp 44. Hole 2 then counts
  out the bonus times the multiplier; the bonus starts again at 1,000 and lamp 44 goes out. A bonus of 20,000 lights lamp 44 too. The
  ball is kicked out when the count is done.
- **Right bank.** One of the five spots is lit at the start of a game. Every pop bumper hit moves the lit spots on by one target, from the last back to
  the first. Completing the bank lights the spinning target (28) for the rest of the ball and the left extra ball (27), and raises both banks.
- **Left bank.** Completing it gives the extra ball with lamp 27 lit and the next multiplier with lamp 24 lit.
- **Right extra ball.** Lamp 26 is lit while both A and B have been made and the spot of the middle target (17) is lit. The middle target then gives the extra ball.
- **Extra ball.** One for each ball in play. With five balls a game lamp 27 goes off and on with each pop bumper hit.
- **Top target.** The first hit of a ball lights the multi-bonus (25), the second the left bank's multiplier (24), the third the special (23). Lamps 20, 21
  and 22 show which comes next. All start afresh with the next ball.
- **Lanes.** A lit A rollover puts out both A lamps (49) and lights lamp 45; B does the same with 50 and 46. Lamps 45 and 46 stay lit until the
  ball is over, and the lanes they belong to raise the multiplier every time.
- **Rollover button.** Its first hit lights the pop bumpers for the rest of the game.
- **Multiplier.** 1X at the start of each ball, up to 5X (lamps 29 to 32 for 2X to 5X).
- **Bonus.** Starts each ball at 1,000. The highest is 29,000 with three balls a game and 20,000 with five; lamp 25 goes out there. At the end of the ball it is
  counted out times the multiplier.
- **Special.** With S21 and S22 off a replay, with either on an extra ball. In novelty mode (S20 on) 50,000 points and five knocks.
- **What stays from ball to ball**: the hole lamps, the lit spots and the lit bumpers. Everything else starts afresh.
- **New ball.** The kicker (9) serves the ball. When the outhole switch opens, solenoids 5 and 6 raise the banks.
- **Ball without a score.** It is served again and the ball number stays.
- **Players.** The replay button adds players 2 to 4 during the first ball. The players take turns.
- **End of the game.** The ball stays in the outhole. With S18 on a match number is shown.
- **Tilt** with S29 on: T pulls in, nothing scores and no bonus is counted, but the holes still kick the ball out. When the ball closes the outhole
  switch T lets go, and the next ball is served. With S29 off the game is over at once, and the ball is kicked out only when a new game starts.
- **Slam** ends the game for all players. The score stays on the display, and coins work again a few seconds later.

The instruction cards for three balls agree with this table.

## Mechanisms

| Switches | Targets | Reset |
| --- | --- | --- |
| 00, 10, 20, 30, 40 | right bank, from the rear | solenoid 6, one coil at the rear end |
| 01, 11, 21 | left bank, from the left | solenoid 5, one coil at the right end |

- **Holes.** Hole 2 has solenoid 1. Holes 1 and 3 share solenoid 2, so both kickers move together.
- **Outhole.** The kicker throws the ball right into the shooter lane. The plunger is manual and the lane has no switch.
- **Flippers.** Two a side, all A-17875 and all worked at once by the side's button. The second left one is at the left side in front of the side target's lane,
  the second right one a little behind it at the right.
- **Pop bumpers.** Each has a driver board of its own under the rear right of the playfield, which a contact at the skirt sets off.
- **Kicking rubbers.** The left one has two firing contacts, the right one has one. A further contact at each kicker arm does the scoring.
- **Spinning target.** A wire runs from its axle through a hole beside the lane to the switch.
- **Tilt.** A plumb bob in the cabinet and a weighted leaf switch under the playfield, both normally open, in parallel.
- **Slam.** The anti-cheat switch on the front door and the ball roll switch in the cabinet, both normally closed, in series.
- **Backglass.** Four score windows and one small double window at the right, credits on the left and ball or match number on the right. Shoot Again follows
  lamp 3, Game Over lamp 11. The relays light the rest: Q lights Ball in Play during a game and Number to Match between games, T lights Tilt.

## Option switches

PinMAME's DIP numbers 1 to 32 are S1 to S32 of the control board; 41 and 42 are S1 and S2 of the sound board. 33 to 40 belong to a later sound and speech
board that this game does not have.

S1 to S4 set the left chute, S5 to S8 the right, S9 to S12 the center one. In games for Germany S5 to S8 set the center and S9 to S12 the right one. The
setting is written in the order of the four switches, 1 for on.

| Setting | Credits | Setting | Credits |
| --- | --- | --- | --- |
| 0000 | 1 per coin | 1000 | 9 per coin |
| 0001 | 2 per coin | 1001 | 1 on every second coin |
| 0010 | 3 per coin | 1010 | 2 on every second coin |
| 0011 | 4 per coin | 1011 | 3 on every second coin |
| 0100 | 5 per coin | 1100 | 4 on every second coin |
| 0101 | 6 per coin | 1101 | 5 on every second coin |
| 0110 | 7 per coin | 1110 | 1 on the first, 2 on the second coin |
| 0111 | 8 per coin | 1111 | 1 on the third coin |

| Switch | Off | On |
| --- | --- | --- |
| S13 | no effect | nine credits more for a coin in the center chute |
| S14 | each side chute has its own price | the right chute works like the left one |
| S15, S16 | both off: 8 credits at most | both on: 25; S15 only: 15; S16 only: 10 |
| S17 | 5 balls | 3 balls |
| S18 | no match | match |
| S19 | no limit | one replay for each player and game |
| S20 | normal | novelty: 50,000 points for the special and for the extra ball, no other awards |
| S21 | replay mode | extra ball mode |
| S22 | special gives a replay | special gives an extra ball |
| S23, S24 | both off: high game not shown, no award | both on: three replays; S23 only: two; S24 only: shown, no award |
| S25 | no scoring sounds | scoring sounds |
| S26 | no tune | tune for the replay button |
| S27 | no tune | tune for a coin |
| S28 | credits hidden | credits shown |
| S29 | tilt ends the game | tilt ends the ball |
| S30 | playfield dark between games | lamps run between games |
| Sound board S1 (41) | sounds | tones |
| Sound board S2 (42) | no tune between games | a tune every six minutes |

S31 and S32 have no function. Tried in runs: three coin settings, S13, S14, S17, S18, S20 to S30, with S23 and S24 only together. For S25 to S27 the
commands to the sound board were followed: 5 for a coin, 4 for the replay button. The rest is from the manual, and nothing was listened to.

## Service

The test button inside the coin door (07) steps through 00, the coins of the three chutes (01 to 03), plays (04), replays (05), game percentage (06), extra balls (07),
tilts (08), slams (09), times the high game was beaten (10), the three replay levels (11 to 13), high game to date (14) and average game time (15). The replay button sets
a total back, and in step 00 it goes on to the self test: lamps (16), solenoids (17), switches (18), displays (19) and memory (20). The solenoid test
fires 1, 2, 5, 6, 8 and 9 and leaves the coin counters out. The switch test shows the number of a closed switch.

## Traps

- The light box sheet prints L10 for Game Over and L11 for High Game to Date. The lamp list, the driver board and the ROM have it the other way round: 10 is
  High Game to Date and 11 is Game Over.
- Switch 42 is eight contacts: six behind rubber, two of them at the ends of the drop target banks, and one at each kicking rubber.
- Switches 31, 41, 51 and 61 each belong to two lanes far apart. 51 is the left outside and the right return lane, 61 the left return and the right outside lane.
- The retained table has a light for lamp 48 on its apron. The machine has no such lamp.
- The positions 03 to 06 and so on up to 76, 52 and 62 are drawn in the matrix without a switch. Leave them open, and 77 too.
