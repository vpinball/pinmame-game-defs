# Eight Ball (Bally 1977)

Coverage: **author ready**. Every playfield device has a validated position, from the retained table and the manual's drawing or measured on photographs (see *Spatial placement*).

Bally game #1118-E, manufactured September 1977 (project date January 17, 1977), IPDB 760, OPDB `GrN7J-MJ78q`. Four players, 20,230 units, design by George Christian, art by Paul Faris. MPU AS-2518-17. The game has no sound board: four chimes in the cabinet make all its sound.

## Sources and how they are weighed

- **ROM behaviour** (pinned LibPinMAME harness at PinMAME `46e1a01a`, `evidence/runtime/by35/eight-ball-1977-harness.json`) decides every public address and the game's logic: the solenoid and switch tests, and one-, two- and four-player games with a tilt, an extra ball and a super bonus.
- **The manual, the schematics and the service bulletin** (IPDB scans) decide construction, wiring, printed names and what is fitted. Bally's bulletin of October 1, 1977 corrects some of the schematics' errors; the others are listed below.
- **The known-working script** (JPSalas, version 6.0.0, pinned in `vpxtable_scripts`) decides runtime bindings.
- **The retained table** (32assassin, version 1.0) gives the coordinates of the switches, bumpers, targets and flippers, and the frame the photographs are fitted to. It is a different table from the script's: the two name their bumpers the other way round, so never carry an object name from one to the other.
- **Pinned PinMAME** decides the controller: `GEN_BY17`, `dispBy6`, `FLIP_SW(FLIP_L)`, no sound board.

There are no open conflicts.

## Solenoids: printed numbers are test order, not addresses

The manual's solenoid table and the squares of Figure V number fourteen loads in the order the ROM's solenoid test fires them. Three presses of the self-test button start that test, which shows the number of each load on the player displays:

| printed | load | public | driver | connector (wire) |
| ---: | --- | ---: | --- | --- |
| 01 | Outhole kicker | 7 | Q4 | A3J1-5 (63) |
| 02 | Knocker | 6 | Q3 | A3J3-4 (83) |
| 03 | Side return kicker (left) | 8 | Q8 | A3J5-10 (74) |
| 04 | Chime 10 | 2 | Q1 | A3J2-9 (58) |
| 05 | Chime 100 | 3 | Q5 | A3J2-10 (57) |
| 06 | Chime 1000 | 4 | Q6 | A3J2-11 (56) |
| 07 | Chime extra | 5 | Q7 | A3J2-12 (54) |
| 08 | Left thumper bumper | 9 | Q13 | A3J5-12 (75) |
| 09 | Right thumper bumper | 10 | Q14 | A3J5-11 (78) |
| 10 | Bottom thumper bumper | 11 | Q9 | A3J5-9 (71) |
| 11 | Left slingshot | 12 | Q10 | A3J5-15 (85) |
| 12 | Right slingshot | 14 | Q11 | A3J5-14 (83) |
| 13 | Coin lockout door | 18 | Q19 | A3J2-8 (36) |
| 14 | K1 relay (flipper enable) | 19 | Q15 | on the A3 board |

Public 1, 13, 15, 17 and 20 drive nothing. The playfield sheet still draws coils on A3J5-13 (public 13) and A3J5-8 (public 15) and marks both N/U.

18 and 19 are continuous outputs. The ROM pulses 17 to 20 together at power-on. About eight seconds later it raises the coin lockout (18), pulses 19 once and plays the power-up tune. It then holds 19 from game start to game over, and drops it at a tilt.

The playfield coils and both flippers take +43 VDC from A2J1-6. From game serial #1907 on there is a 1 A slow-blow fuse (E-133-44) in that line, after the flippers and before every other playfield coil. The supply wire is then 60 up to the fuse and 30 after it; earlier games have wire 30 throughout.

## Where the sheets disagree

| point | sheets | settled by |
| --- | --- | --- |
| Left and right thumper bumper pins | The playfield sheet and the bulletin's drawing put LEFT BUMPER on A3J5-11 and RIGHT on A3J5-12; the solenoid driver and back box sheets say the reverse. | The ROM: public 9 (A3J5-12) is test 08, left, and answers the left bumper's switch 40. |
| Same player shoots again and credit indicator | The lamp driver and back box sheets exchange A5J3-3 and A5J3-13. | The bulletin, the playfield sheet and the ROM: 54 is shoots again, 59 is credit. |
| A5J1-15 and A5J3-19 | The back box sheet prints ALLEY 2 and 14 BALL. | The other two sheets print ALLEY 5 and 11 BALL, and the ROM lights them so. |
| Chime 10 | The cabinet sheet prints A3J2-4. | The other two sheets print A3J2-9, with the same wire. |
| Left kicker wire | The back box sheet prints 40, the playfield sheet 74. | Not settled; the record follows the playfield sheet. |

## Switches

The displayed switch-test number is the public address. Five columns are fitted: 1-8 and 17-40 on the playfield connector A4J2, and the cabinet's cells of 1-16 on A4J3. 41-48 exist in PinMAME but show nothing in the ROM's switch test. Positions 4, 5, 12-15, 18-24 and 35 have no switch.

- Every contact rests open. The manual asks for a 1/16" gap in the open position, and the sheets draw the switches open.
- 1 is three rebound contacts in parallel: upper left, upper right above the lanes, and right of the bumpers.
- 7 is three tilts in parallel: the panel tilt, the plumb bob and the ball tilt.
- 36 and 37 are two contacts each, in parallel, behind the slingshot rubbers.
- 34 is printed BANK SHOT OUTLANE in the switch table, but it is the left lane the rules call the Break Shot Lane. The Bank Shot Lane is the one at the upper right with the rollover button 3.
- 9, 10 and 11 are the right, left and optional middle coin chutes. The VPinMAME library's names for them (`swCoin3`, `swCoin2`, `swCoin1`) do not follow the manual's Coin III, Coin I and Coin II.
- -7 is the self-test button in the door and -6 the button S33 on the MPU. -5, the sound diagnostic input, reaches nothing here.

The flipper buttons are not in the matrix. PinMAME takes them at 82 (right) and 84 (left) and raises 45/46 and 47/48 while the relay (19) is up.

## Rules as the ROM plays them

**Balls and rack.** Players 1 and 3 collect the solid balls 1 to 7, players 2 and 4 the stripes 9 to 15. Each of seven switches carries one of each:

| switch | solid: light, rack | stripe: light, rack |
| --- | --- | --- |
| 32, top lane 1/9 | 1, 7 | 3, 9 |
| 31, top lane 2/10 | 17, 23 | 19, 25 |
| 30, top lane 3/11 | 33, 39 | 35, 41 |
| 29, top lane 4/12 | 49, 55 | 51, 57 |
| 28, left target 5/13 | 2, 8 | 4, 10 |
| 27, right target 6/14 | 18, 24 | 20, 26 |
| 26, right return lane 7/15 | 34, 40 | 36, 42 |

A lit one scores 500, puts its light out and lights the ball in the rack. The seventh ball lights the 8-ball target (50). Hitting the target (25) then racks the 8 ball (56) and lights the right outlane special (38).

**8-ball target.** Every hit scores 500 and lights the spinner and the left lane (43, one output for both arrows), whether or not the insert is lit.

**Bonus.** At the drain each racked ball scores 3,000 times the multiplier, its lamp going out as it is counted. The rack comes back for that player's next ball. After a completed sequence of eight the rack is cleared instead and SUPER BONUS (12) lights for that player's next ball, whose drain adds 24,000 times the multiplier. The ROM counts the racked balls first, then relights the eight rack lamps and counts them out again for the 24,000.

**Bank shot.** The ladder is 300 (5), 600 and 2X (21), 900 and 3X (37), 1,200 and 5X (53), 1,500 and extra ball (6), and 5,000 (22), which repeats. A closure of the rollover button 3 collects the lit value and lights the next. The manual says 500 points come with it, but in play the button scored the lit value alone. The ladder and the multiplier (60, 44, 28) reset at the drain.

**Arrows.** With all four top lanes made, one of the arrows over the two centre lanes is lit: 52 for lane 31 or 58 for lane 30. That lane then scores 500 plus the bank shot value and steps the ladder. Each closure of a rebound (1) or the spinner (17) moves the light to the other arrow.

**Break shot lane.** With 43 lit, the left lane's switch 34 fires the side return kicker (8), scores 5,000 and puts 43 out. Unlit, it scores 1,000 and fires nothing, and the ball goes on to the outhole.

**Other scores.** Rebounds, slingshots and the unlit spinner score 10, the lit spinner 1,000, thumper bumpers 100, the top left target 500 and the right outlane 1,000. The manual's general page says unlit bumpers score 10; the ROM scores 100, the value printed on the playfield below each bumper.

**Extra ball.** 11 in the back box and 54 on the playfield light together, and the next drain serves the same ball again.

**Tilt.** 7 drops the flipper relay, lights TILT (61) and stops the scoring. The drain gives no bonus. If the tilt is held closed while the ball drains, the ROM does not kick the ball out until it opens. 16 (slam) ends the game and restarts the power-up.

**Chimes.** 10, 100 and 1000 follow the points: chime 100 sounds for every score in hundreds, such as 500, and chime 1000 for the thousands and the bonus count. A coin or a credit sounds EXTRA.

## Option switches

All thirty-two sit on the MPU, and the manual's tables are transcribed in the `manual-game-adjustments` excerpt. S14, S15 and S29 have no description there, and the programs of the two ROM sets that could be examined, `eightbll` and `eightblb`, never read them: `tools/eight_ball_option_switches.py` lists every instruction that names the option bytes and bounds every indexed read, and those three bits are used nowhere. `eightblo` has the same U6 as `eightbll`, which holds the start-up that copies the switches; its U2 and both ROMs of `eightblc` were not available to examine.

The button S33 on the MPU sets the bookkeeping entry the self-test shows to zero. Do not press it in the lamp, display, solenoid and switch tests that come before the first entry: there the program calls $2000, where neither ROM set has a program, and does not come back. The scan of the option switches covers the program up to that call.

The options that change play are:

| switch | ON | OFF |
| --- | --- | --- |
| S16 | 5 balls | 3 balls |
| S22 | outlane special stays lit for the player's remaining turns | lit for one ball |
| S23 | bank shot starts at 600 and 2X | starts at 300 |
| S24 | top lanes 1/9 and 4/12 are made together, and so are 2/10 and 3/11 | each lane alone |
| S30 | outlane special gives a replay | 15,000 points |
| S31 | the bank shot's 1,500 step gives an extra ball | 15,000 points |
| S32 | score levels give a replay | extra ball |

The runs used S16, S22, S23, S24, S30, S31 and S32 off, so the settings in the ON column rest on the manual.

## Mechanisms

- **Outhole.** One ball and no trough. The kicker (7) sends the ball from the outhole to the shooter lane. The table scripts replace this with a ball stack that creates the ball in the shooter lane.
- **Side return kicker.** It stands at the foot of the left lane, just above the way to the outhole, and has no switch. At rest it must let the ball pass: the unlit lane drains. Both scripts use a plunger object for it. The table's stroke ends at the ball, at x 0.046, y 0.821; the coil itself stands nearer the apron, where it is placed.
- **Spinner.** Assembly ASE-2250-49 at the left, with a minipost beside its lower right end.
- **Targets.** Four fixed round targets: three ASE-2911-3 (2, 27, 28) and the 8-ball target ASE-2911-19 (25). There are no drop targets.
- **Gates.** Two ball gates, A-1475-10 on the left and A-1475-9 on the right, with no switch.
- **Posts.** Three movable posts, at the tops of the slingshots and above the right lanes, make the lanes easier or harder to enter.
- **Flippers.** Two, coil AQ-25-500/34-5050. Each coil has two windings, with a contact across the lower one.

## Lamps and general illumination

All sixty lamp circuits are used: forty-six on the playfield, forty-seven bulbs with the second arrow of 43, and fourteen in the back box (11, 13, 14, 15, 27, 29, 30, 31, 45, 46, 47, 61, 62 and 63). Public numbers are 16 times the lamp-data line plus the decoder output plus 1; the definition gives each lamp's SCR, pin and wire. Bulbs are #44 on a 5.4 VDC bus. The sheets list no switched lamp for the thumper bumpers.

The general illumination has no PinMAME output. It is 5.9 VAC straight from the transformer module: the playfield on A2J1-8 and A2J1-5, the back box in two strings of 17 and 12 lamps, and three lamps in the coin door. It is on whenever the game is on.

The sheets draw one symbol for the playfield string, so its sockets are counted on photographs: twenty-five. Four stand along the rear edge under the arch, five under the top lane guides, two behind the upper corners of the top lanes, one in the rear end of the slot of the 8-ball target, one at the right of the bumpers, five down the sides of the middle playfield, four in the outer holes of the slingshots and one inside each thumper bumper. The known-working script switches the general illumination with the presence of a ball, which is that table's own effect.

## Displays

The back box holds five display modules, all AS-2518-15: one for each player, with six digits, and a fifth that shows two numbers of two digits, the credits and the match or ball in play. The definition has six display records because PinMAME gives those two windows of the fifth module separate layouts. The self-tests put their entries in the match and ball in play window. The last digit of a score is always 0: the lowest score is 10 points.

## Variants

| driver | firmware | status |
| --- | --- | --- |
| `eightbll` | production, two 2 KiB ROMs | reference, run |
| `eightblo` | an earlier U2 with the tilt bug | not available to run |
| `eightblb` | Oliver's free play, two 4 KiB ROMs | run |
| `eightblc` | later free play, two 2 KiB ROMs | not available to run |

All four use the same board, displays and playfield. According to the PinMAME source, `eightblo` serves the next ball when a tilt is held closed through the drain, and then ignores the tilt switch until it opens. `eightblb` played the same games as `eightbll`: from the ball leaving the outhole on, the outputs, lamp changes and display values were the same at every step apart from one 32 ms flash of lamp 52. During the coin and credit presses some lamps flash on one set and not on the other. Its author says that S17, S18 and S19 on together give free play. Its 4 KiB ROMs need an MPU set up for them.

## Spatial placement

Table coordinates are the retained table's objects, normalized by its 952 x 1974 bounds. Figure V of the manual confirms every switch and coil placed that way. The rest is measured on photographs of a bare playfield, one from below and one from above, fitted to the table's lane switches and bumpers and to the corners of the board:

- **Lamps.** The table's lights are inserts without bulbs, so each of the forty-seven lamps stands at the opening for its bulb. The table's light lies within 0.012 of it on both photographs.
- **Slingshot switches.** Each slingshot has two contacts, over the two round holes nearer the ball rack. The outer hole of each pair holds a general illumination socket.
- **General illumination.** Photographs of a stripped playfield show which holes hold a socket. Twenty-two are measured at their holes; the three in the bumpers stand at the bumper centres. The hole at the rear right corner is more than twice as wide as the others: on an assembled machine the lit bulb stands at its centre, on the stripped playfield the empty socket leans to the right. An empty hole of the ordinary size stands between the socket above the spinner arrow and that arrow's own.
- **Side return kicker.** It is bolted on top of the board over the slot at the front left. The placement is the coil; the plunger meets the ball about 0.06 farther up the lane.
- **Credit indicator.** Its socket stands in the round hole beside that slot. The window in the apron is about 0.06 to the right of the socket, and Figure V draws a circle about 0.1 to its left.

The spatial report gives the details.
