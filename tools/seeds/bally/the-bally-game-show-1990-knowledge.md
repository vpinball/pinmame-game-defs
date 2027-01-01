# The Bally Game Show (Bally, 1990)

Recreation notes for `bally.the-bally-game-show.1990`, IPDB 985, model 2003, a game by Midway under the Bally name on Williams System 11 hardware, made from January to April 1990. Sources: the factory manual with its
schematics, the sales flyer, runs of two game ROMs, the retained table and its script, and photographs. `tools/curate_game_show.py` generates the definition from `tools/game_show_data.py`, and
`reports/spatial/bally/the-bally-game-show-1990.md` lists every measurement. Every address and position is in the definition; this note explains how the parts work together.

Coverage: **partial - only positions are open. 129 of the 142 placements are validated; 13 stay observed, see "What is open". Every controller address is named, and the mechanisms and ROM revisions are described.**

## ROMs

The root driver is `gs_lu4`, the European LU-4. Its two game chips are the ones of the older set name `gs_l4`, which the retained script asks for and pinned PinMAME no longer has. `gs_la3` is the American LA-3: its tests name every address like
those of LU-4, and the scripted game fires the same coils, with one difference in the multiball start (see below). `gs_lu3` (European) and `gs_lg6` (German) were not run, because no archive of them was available.

## Layout

- **Rear.** A plastic channel runs across the whole rear, above the board. Under it lie the three top lanes, and behind it the back panel with three $ windows, the CAR window, two yellow domes and a row of chase lights.
- **Rear left.** The car drop target with the Big Bucks hole behind it, the T-R-U-C-K targets, and a red dome over the corner of the channel.
- **Left edge.** A lane that comes down from the channel to the left lockup, with the ball locker at its end.
- **Centre.** The entrance of the centre ramp with the T-V targets at its left, and below it the prize wheel, sixteen lamps in a circle.
- **Rear right.** Three jet bumpers, the spinner, the right ramp, the ball popper in the corner, and the T-R-I-P targets.
- **Front.** The bonus lamps, two slingshots, two flippers, an outlane and a return lane on each side.

## Balls and trough

The game holds two balls. The outhole kicker (1) throws a drained ball into the trough, where the balls lie on 11 (right, next to be served) and 12 (left). The feeder (2) puts the ball on 11 into the shooter lane (14). A recreation must start
with 11 and 12 closed: with both balls there, or one of them in the shooter lane, the ROM fires nothing at power-up. Otherwise it fires the ball locker (5), the popper (14) and the outhole kicker (1) once each, and it repeats the coil whose switch stays closed.

When no switch closes during play, the ROM searches for the ball about 14 s after the last one, with 1 and 14. With a ball in the lockup and the second one in play, LA-3 then starts
the multiball at once; LU-4 searches again 12 s later with 5, 1 and 14.

## Plunger and top lanes

The plunged ball climbs a plastic ramp at the right edge and runs along the channel over the rear. At its left end stands the top ramp gate (10). Closed, it stops the ball, which drops through one of three cut-outs into the left (17), middle (18)
or right (19) top lane. The middle lane advances the bonus multiplier while its light flashes: that is the skill shot. All three lanes lit advance it as well. The multiplier goes 1X, 2X, 4X, 8X; the lamp list of the manual prints 5X for the third
step, its matrix and the ROM 4X.

## Prize letters

The prizes are a TV, a trip, a truck and a car. T-V (27, 28) stand at the left of the centre ramp, T-R-I-P (29-32) at the right edge and T-R-U-C-K (33-37) at the left; each target has its lamp, and a hit lights it. The car is the single drop target (39).
A ball that travels round the rear through the left or the right lane passes the gate 43 and gets a letter as a present while "Spot Letter" (50 or 53) is lit. Each prize that is complete lights its Collect lamp (59-62) in the row before the right ramp. Three
letters within 18 seconds light the 4 Million of the wheel.

## Collecting, locking and the Grand Prize

1. As soon as the first prize is complete, the ROM opens the top ramp gate (10 on) and keeps it open.
2. A shot up the right ramp (20) joins the channel over the rear. With the gate open the ball runs on round the rear left corner and down the left edge to the lockup, where it closes 23. Only this switch pays; 20 alone scores nothing.
3. In the runs all four prizes were lit when the ball arrived. The ROM closed the gate 0.5 s later and showed the prizes one after the other (25,000 TV, 50,000 trip, 100,000 truck, 200,000 car), then "SHOWCASE BONANZA". The ball stays in the lockup.
4. About 15 s after it was locked the ROM raises the car target (8) and serves the second ball (2).
5. When that ball closes its first switch on the playfield, the ROM opens the gate again, and the ball locker (5) throws the first ball back. Multiball begins.
6. Lamp 58 offers the Grand Prize of 3 Million, which counts down to 1 Million after a few seconds. The next ball in the lockup (23) collects it, with the bell (13), and the locker throws that ball back 9 s later.
7. When one ball is lost, the Grand Prize times out after about five seconds.

The ball locker has to clear the lane: while 23 stays closed in play, the ROM repeats 5 about every 2 s.

## The prize wheel

The wheel has no moving part. Ten lamps (17-26) show 5,000 to 50,000, five more stand outside them: 250,000 (38), Hold Bonus (39), 1 Million (40), 4 Million (46) and Extra Ball (47). In the centre is "Next 5X Spin" (2). The ROM runs the light round
and draws the same wheel on the displays.

The centre ramp starts over 26, which flashes the bulb under it (11). At its top the ball passes the gate 41, and that spins the wheel; then it crosses over the jet bumpers onto the left ramp, passes the gate 25 ("Easy Spin", 10,000 points) and comes down in the left
return lane (46). The lamps 7 and 8 at the ramp show what the next pass does:

- **Spin** (7): the wheel runs fast and stops somewhere.
- **Nudge** (8), lit by the left return lane: the wheel moves by one place clockwise. So a player who repeats the ramp can walk the light to the prize.

The right return lane (47) lights 5X for the next spin. Both return lanes light the spinner (42) for 3,000 points a turn.

## Big Bucks

The car target, when down, uncovers a hole behind it. A ball that falls in rolls along the Bottom Ramp under the playfield from the left to the right and closes 16 on the way. It scores the Big Bucks, which start at 100,000 and grow up to 1 Million; the amount is kept from ball to ball. The
bell rings, and the APPLAUSE sign blinks. At the right end the ball rests in the popper (21), which lifts it with 14 onto wire ramps down the right side to the right return lane (47). In the gameplay run the popper fired 1.16 s after 21 closed.

## Tilt

On the third closure of the plumb bob the ROM turns both illuminations off (9 and 15 on), drops the game-on enable (23), fires the ball locker and shows "BANKRUPT".

## Displays

Two rows of sixteen alphanumeric characters behind the backglass. The ROM uses the comma segment inside a score.

## Illumination and flashers

- Output 9 turns the general illumination of the playfield **off** while it is on, output 15 that of the backbox. PinMAME types both as reversed bulb outputs, so the modulated level is already the brightness.
- Twenty-two bulbs of the general illumination are on the playfield: fifteen sockets in the board, one at the left end of the top lanes, three in the jet bumpers and three behind the $ windows of the back panel.
- Outputs 25 to 28 and 30 each flash one bulb on the playfield and one behind the backglass. 25 is behind the middle $ window, 27 and 28 at the two edges, 26 and 30 behind the yellow domes at the right end of the back panel, and 29 under the red dome.
- 31 and 32 flash the APPLAUSE sign in the speaker panel. The ROM alternates them, mostly when a word grows or a prize is paid.
- The retained script has no light for 25, 30, 31 and 32. It lights its only yellow dome with 26; the wires on the back of the panel show that the upper dome, where the table has it, belongs to 30.
- The table lights the three $ windows with the lamps 55 to 57 of the top lanes. The back of the panel shows general illumination and the flasher 25 there instead.

## Chase lights

The row of small bulbs along the back panel and round the speaker panel is not in the lamp matrix. A Sound Overlay Lamp Assembly (C-13286) between the CPU board and the sound board takes the sound commands below 0x20 for itself: the lower five bits drive five strings, and a 0 bit
switches a string on. During play the ROM sends 0x12, 0x09, 0x03 and 0x06 in turn, every 60 to 90 ms, which makes the light run. Pinned PinMAME does not declare the board for this game (no `S11_SNDOVERLAY`), so nothing is published at 37 to 41. The retained
table runs the chase from a timer.

## Flippers

The two flippers are fired by the cabinet buttons through the flipper circuits, not by the ROM. A second contact on each button, the lane change switch, reports it to the ROM at 57 (right) and 58 (left). A consumer writes the buttons at public 82 (right) and 84 (left);
PinMAME copies them to 57 and 58 and publishes its own flipper outputs 45 to 48 while the game-on enable (23) is set.

## Coin switches

The cabinet has the right chute at 4 and the left one at 6, in the matrix, the switch list and the ROM's own names alike. A domestic game has no centre chute (5).

## What is open

These positions are recorded as observed, each at the best place the sources give:

- the outhole (1 and 10), the trough switches 11 and 12 and the feeder (2): a straight photograph of the front of the underside, with the trough in place, would do;
- the Big Bucks switch (16): a photograph of the Bottom Ramp under the rear left of the board;
- the top ramp gate (10), the lower yellow dome (26), the two bulbs of the CAR window (44) and the right $ window: a straight photograph of the back panel and the channel from above or from the front;
- two sockets of the general illumination, one before the left flipper and one at the left end of the top lanes: a straight photograph of a wired underside.
