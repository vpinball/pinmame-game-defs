# Pool Sharks (Bally, 1990)

Recreation notes for `bally.pool-sharks.1990`, IPDB 1848, model 2014, a game by Midway under the Bally name on Williams System 11 hardware, made from March to June 1990. Sources: the operations manual and the parts and schematics book, the sales
flyer, runs of five game ROMs, the retained table and its script, and photographs. `tools/curate_pool_sharks.py` generates the definition from `tools/pool_sharks_data.py`, and `reports/spatial/bally/pool-sharks-1990.md` lists every measurement.
Every address and position is in the definition; this note explains how the parts work together.

Coverage: **author-ready - every controller address is named, all 147 placements are validated, and the mechanisms and the six ROM revisions are described.**

## ROMs

The root driver is `pool_l7`, the American LA-7, which the retained script runs. `pool_l6` and `pool_l5` are earlier American sets, `pool_le2` is the European one and `pool_p7` the PA-7 prototype. All share the sound ROMs, and the service tests of all five
name every switch, lamp and coil alike. `pool_l7c` is a competition modification of LA-7 from 2019; it was not run, because no archive of it was available.

## Layout

- **Rear.** A wood strip with four bulbs of the general illumination crosses the playfield near the rear. At each rear corner two flasher bulbs stand on brackets beside it. In front of the back panel lies the arch of the plastic bank ramp, with the diverter in its
  middle. Signs over it read SINK 1 BALL, SINK 2 BALLS and SINK 3 BALLS.
- **Left.** The left lane, with the inserts LIGHTS EXTRA BALL LANES (36) and TRICK SHOT (37), leads round the rear to the top eject hole. Beside it are the left ramp entrance, with the inserts Left Bank (24), 8 ball (34) and 9 ball (32), and the captive ball at the rear end
  of the cue stick. Farther to the front is the H-O-T drop target bank.
- **Middle.** The three C-U-E top lanes, the three jet bumpers under a miniature pool table with its own billiard lamp (40), the S-H-O-T drop target bank before the center bumper, and the rack of fifteen numbered inserts.
- **Right.** The HOT SHOT ALLEY with the Jackpot insert and three shark inserts leads to the shark eject hole, under the talking shark. Right of it is the right ramp entrance with the inserts Right Bank (31), 8 ball (35) and 9 ball (33), then the three chalk targets, and the
  shooter lane with the game select rollover (44).
- **Front.** Two slingshots, two flippers, a return lane and a drain lane on each side. All four lanes have an EXTRA BALL insert (13-16). The two wire ramps end in the return lanes. Bonus multipliers (41-44), racks (10-12) and Shoot Again (64) lie in the middle.

## Choosing the game and the break shot

The trough holds two balls, but only one is in play; the second is a spare. After Start, the feeder (2) puts a ball into the shooter lane (41). Each flipper button now switches between 8 ball and 9 ball, shown on the display and by the lamps 38 and 39 behind the backglass. The plunged
ball passes 44, and the ROM locks the choice and puts the illumination out for a moment.

The strength of the plunge decides the first shot. A ball that reaches the top eject hole (34) sinks three balls, one that comes down the left arm of the ramp over 32 sinks one; the sign for the middle, over the diverter, promises two. After that the ordinary rules apply.

## The rack and the sharks

Every drop target sinks the next ball: 1 to 7 and then 9 to 15 in 8 ball, 1 to 7 in 9 ball. The remaining ball needs a bank shot. The ROM closes the diverter and blinks Left Bank, Right Bank and the two 8 ball inserts (24, 31, 34, 35); a half bank shot on either side sinks the 8. In 9 ball the 9 ball
inserts (32, 33) blink next and a second half bank shot sinks the 9. Then the trick shot (37) is lit at the left lane; the top eject hole pays it, up to 3 million, and the rack starts anew.

Three sharks have to be beaten for the jackpot:

- **Great Whitey (46)**: sink all the balls that the drop targets can sink.
- **Tiger Shark (47)**: light C, U and E. This advances the bonus multiplier and lights the extra ball at the left lane.
- **Hammerhead (48)**: hit the three chalk targets. This lights the chalk insert (1), which doubles the next captive ball shot.

With all three beaten the display says GO FOR THE JACKPOT and its value counts down while the marquee flasher (32) blinks. The jackpot is collected at the shark eject hole (31). A finished drop target bank raises the cue stick value by one step, which the captive ball (38) pays.

## The bank ramp and its diverter

The ramp is a U with an entrance on each side (32 left, 24 right) and a gate in its rear middle. Seen by a recreation it has two states:

- **Open (33 = 0).** The ball runs right through and comes down the other entrance, over both entry switches: a full bank shot.
- **Closed (33 = 1).** The gate stops the ball. It falls onto the wire ramp of its own side, over 43 to the left return lane or 42 to the right one: a half bank shot.

The coil (6) turns a flip mechanism, so it does not hold the gate: every pulse moves it to the other side, and the cam changes switch 33. The ROM pulses until 33 has the state it wants, about every 1.75 s. A recreation that leaves 33 unchanged sees the coil fire for ever. In the runs the ROM closed the gate when
only the bank shot balls were left and opened it after the trick shot had been made. With both balls at home it leaves a closed gate alone at power-up.

## Saucers

- **Top eject hole (34, coil 5).** The ROM holds the ball while it pays: 2.9 s for the skill shot, 6.6 s for the trick shot of up to 3 million. The left lane and a full plunge lead to it.
- **Shark eject hole (31, coil 8).** The ROM held the ball 3.7 s while it paid the jackpot, then threw it back down the alley. Above it the plastic shark moves its jaw with short strokes of the coil 13 while the game speaks.

## Drop targets

Both banks use opto boards. The matrix reads 1 while a target is down. The H-O-T bank (17-19) has the reset coil 3, the S-H-O-T bank (20-23) the coil 4. Each falling target flashes its bank: 28 on the left, 27 in the middle. The names are crossed in the numbers only: 03A resets the left bank and 03C flashes the right
one. One pulse raises a bank, 1 s after its last target fell; if that target also beat the Great Whitey, the ROM took 3 s.

## Lamps 62 and 63

The manual prints 62 as Ball 14 and 63 as Ball 15, in the matrix, the list and the drawing, and the retained table follows it. The machine has them the other way round: **62 lights the 15, 63 lights the 14.** All five ROM sets name them so, the ROM lit them in that order as the last
two balls of an 8 ball rack sank, and the copper on a photographed rack board agrees. The rear row of the rack reads 11, 12, 8, 15, 14 from the left.

## Power-up

With both balls in the trough the ROM fires nothing. If one is missing it fires 6, 3, 4, 1, 5 and 8 once each, about 2 to 3 s after the start; if the trough is empty it fires 2 first. A ball in the outhole, the top eject hole or the shark eject hole is kicked out and the kick repeated until the switch opens.

## The backbox

- The insert illumination has its own relay (11) and goes out together with the playfield's (10) during effects.
- Circuit 16 is the **Backglass Tiger**. The manual's Solenoid Table names it, its list and its diagram print Not Used. The ROM names and drives it, and a photographed insert panel has a flasher socket with the red supply of the controlled solenoids, so it is recorded as fitted.
- The same panel carries seven flasher sockets with the orange supply of the C circuits, more than the manual's one for the marquee (08C). Most likely they repeat playfield flashers on the backglass. The photograph does not show which circuit feeds which socket, so the definition counts the manual's
  bulbs only and a recreation may flash the backglass with the playfield flashers.
