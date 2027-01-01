# Bugs Bunny's Birthday Ball (Bally, 1990)

Recreation notes for `bally.bugs-bunny-s-birthday-ball.1990`, IPDB 396, model 20009, a game by Midway under the Bally name on Williams System 11C hardware, made from December 1990 to February 1991. Sources: the
factory manual with its schematics, the Operator's Handbook and the sales flyer, runs of two game ROMs, the retained table and its script, and photographs. `tools/curate_bugs_bunny.py` generates the definition from
`tools/bugs_bunny_data.py`, and `reports/spatial/bally/bugs-bunny-s-birthday-ball-1990.md` lists every measurement. Every address and position is in the definition; this note explains how the parts work together.

Coverage: **partial - only positions are open. 141 of the 162 placements are validated; 21 stay observed, see "What is open". Every controller address is named, and the mechanisms and ROM revisions are described.**

## ROMs

The root driver is `bbnny_l2`, which the retained script runs. `bbnny_lu` is the European and `bbnny_lg` the German game ROM; both change only the chip U27. The tests of LU-2 name every address like those of L-2, and a scripted
game fires the same coils. LG-2 could not be run, because no archive of it was available.

## Layout

- **Rear left.** The skill shot target in the corner, then the three P-O-P rollover lanes. Under and before them lies the mini playfield.
- **Mini playfield.** A second, lower playfield that is the wrong way round: it slopes down to the rear, and its flipper stands at the rear and shoots toward the player.
- **Left edge.** The left ramp, the Tweety Cake Slide, which brings the ball from the mini playfield back to the player.
- **Centre.** The entrance of the curved centre ramp of the Tasmanian Devil, the eject hole, and the birthday cake with twelve candles round the 50 MILLION insert.
- **Rear right.** Three jet bumpers inside the curve of the ramp.
- **Right side.** The top kicker, the bank of three drop targets, the spinner, the T-U-N-E-S targets and the shooter lane.
- **Front.** Bugs Bunny's head with eleven arrows round it, six for LOONEY and five for TUNES, two slingshots and two flippers.
- **Back panel.** Four windows with the skill shot values (lamps 5-8) and five with the Shopping Spree packages (lamps 9-13).

## Balls and trough

The game holds two balls and plays one at a time; a third one is captive. The outhole kicker (1) throws a drained ball into the trough, where the balls lie on 11 (right, next to be served) and 12 (left). The feeder (2) puts the ball on
11 into the shooter lane (14). A recreation must start with 11 and 12 closed. At power-up the ROM fires the eject hole, the top launch kicker and the outhole kicker once each to free balls, and repeats the coil whose switch stays closed.

## Plunger skill shot

The plunged ball runs round the right side and along the rear to the target in the rear left corner (17). It scores the value that is lit in the back panel at that moment: 10K, 50K, 100K or 500K with a step of the bonus multiplier. The
ROM moves the light and the player times the shot. For the rest of the ball each turn of the spinner moves the light. All three P-O-P lanes advance the bonus multiplier; the flipper buttons shift their lights.

## Top launch and the mini playfield

1. A ball through the top lanes ends in a channel at the rear of the mini playfield and closes 18.
2. The ROM switches the playfield illumination off (10 on) and the flippers off (23 off) about 1.4 s later.
3. The kicker (13) throws the ball forward over the mini playfield, 2.5 s after the closure in the gameplay run. About 0.6 s later the flippers work again.
4. The ball rolls back to the rear, to the upper flipper.

The upper flipper hangs on the **right** flipper button, together with the lower right flipper. PinMAME publishes no output of its own for it: move it with 45/46 or with the button at 82. Its shots, from left to right as the player sees them:

- two round targets at the left edge (44 and 45). When they flash they light the captive ball ("Big Score").
- the left ramp (15), which pays the Tweety Bonus and returns the ball to the left return lane (47).
- the rear end of the captive ball's lane (39).
- three square targets (62 left, 61 middle, 60 right) with an arrow each (17, 18, 19). One arrow is lit and wanders 17-18-19-18-17, about 0.77 s each. Only the lit target counts; it lights the Tweety Bonus and raises it, from 50K up to 1 Million.

The lamp drawing of the manual prints 17 and 19 the wrong way round, and so does the retained table. The ROM settles the pairs: 17 goes with 62 and 19 with 60.

## Captive ball

The Daffy Duck captive ball lies in a short lane that joins the front right corner of the mini playfield to the main playfield. It can be hit from both sides, by the upper flipper at the rear end (39) and by the lower flippers at the
front end (40), and it may come to rest at either end. It scores 500K while its insert (63) flashes, and every hit arms the kickback again (lamp 24).

## LOONEY TUNES

Eleven round targets with a lamp each spell the two words: L-O-O at the left before the mini playfield and N-E-Y along its right side (25-30), T-U-N-E-S at the right edge (31-35). A complete word makes its arrows round Bugs Bunny's head
blink; the ROM pulses a relay for each word, 9 for LOONEY and 16 for TUNES. Both words light the Million: one of two square targets, by the L (24) or by the drop targets (19), blinks with its flasher (26 or 29) and scores 1 Million.

The matrix table of the manual calls lamps 27 and 28 letters of LOONEY and 33 and 34 letters of TUNES. That is a misprint: 25-29 are T-U-N-E-S and 30-35 L-O-O-N-E-Y.

## Drop targets

Three drop targets at the right (20 left, 21 middle, 22 right). All three down in time spot a letter, and the ROM raises the bank with 6, 1.1 s after the third target fell in the gameplay run. The names of the manual for 20 and 22 are the wrong way
round against its own drawing and the ROM.

## Birthday cake and eject hole

A ball in the eject hole (16) makes Bugs blow: both illuminations blink, a random number of the twelve candles (41-52) goes out for 10K each, and the kicker (5) returns the ball about 3.6 s later. On the last ball, when all candles are out, a
timed second shot into the hole is worth 50 Million.

## Centre ramp and the Shopping Spree

The ramp starts in the middle (41), climbs to the rear (42) and curves round the jet bumpers. A complete shot collects the lit package: 50K, 100K, 250K, 500K or a lit extra ball. The manual's 200K is a misprint for lamp 11. After it
every hit in the jet bumpers advances the playfield bonus until the ball leaves them.

## Lanes and kickback

At the left are three lanes: the outer one (51) with the kickback (14), a second drain lane without a kicker (46, the manual's "Right Outlane", lamp 38 "Middle Outlane") and the return lane (47), which lights the spinner for a time. At the
right is a return lane only (48). The ROM fires the kickback within 0.02 s after 51. By the factory setting it is armed on the first ball only; the captive ball arms it again.

## End of the game

Instead of a match the game gives each player a Surprise Package as the last ball drains. The left flipper button keeps it, the right one passes it to the next player, and without a press it is kept. The ROM reads the buttons
through 57 and 58.

## Displays

Two rows of sixteen alphanumeric characters behind the backglass. The upper row holds the scores of players 1 and 2, the lower one those of players 3 and 4; messages run over the whole row.

## Illumination and flashers

- Output 10 turns the general illumination of the playfield **off** while it is on, output 11 that of the backbox. PinMAME types both as reversed bulb outputs, so the modulated level is already the brightness. After a tilt the ROM holds both on.
- Twenty-six bulbs of the general illumination are on the playfield, six of them round the mini playfield. The three jet bumper caps are matrix lamps (2-4).
- Outputs 26 to 32 each flash one lamp on the playfield and one behind the backglass. Output 25 flashes two on the playfield, one under the left ramp and one at the rear of the mini playfield.
- The retained script lights the bulb under the left ramp with 26 instead of 25 and has no light for 30.

## Flippers and slingshots

The flippers are fired by the cabinet buttons through the flipper circuits, not by the ROM. A consumer writes the buttons at public 82 (right) and 84 (left); PinMAME copies them to the lane-change switches 57 and 58 and publishes its own flipper
outputs 45 to 48 while the game-on enable (23) is set.

The top kicker (15) answers switch 49. Of the two lower slingshots one is switch 55 with coil 18 and the other 56 with 20. The manual calls the first pair left, but its drawings and the retained script put it at the right. In play this makes no difference,
because each slingshot fires its own coil and both score the same.

## Coin switches

The cabinet has the right chute at 4 and the left one at 6, in the matrix, the switch list and the ROM's own names alike. A domestic game has no centre chute (5).

## What is open

These positions are recorded as observed, each at the best place the sources give:

- the two lower slingshots, because of the contradiction above. Stepping the Coil Test of a real machine to 18 and watching which one fires settles it;
- the trough switches 11 and 12, the feeder (2) and the shooter lane switch (14): a photograph of the underside that shows the whole front right corner straight on would do;
- the window of the 500K skill shot (lamp 8) and the two flashers behind the back panel (31, 32): a photograph of the panel in the Single Lamps and the Coil Test, or from behind;
- the second bulb of the Left Ramp Flashers (25): a photograph under the upper flipper;
- three sockets of the general illumination at the edges of the board and the six holders round the mini playfield: a straight photograph of the underside with the mini playfield in place.
