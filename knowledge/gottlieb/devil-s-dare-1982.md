# Devil's Dare (Gottlieb, 1982)

Coverage: **author-ready**. Identity, the three drivers, every controller address with its wiring, the displays, the mechanisms, the ROM's behaviour and the position of every playfield device are settled.

The physical authority is the game's own instruction manual, "FINAL EDITION", game #670. The harness runs on `dvlsdre` and `dvlsdre2` supply the ROM's behaviour. A retained VPX table supplies the bindings and the geometry; it was not run. The transcriptions are in [the evidence directory](../../evidence/excerpts/gottlieb.devil-s-dare.1982/).

## Identity and drivers

IPDB 673 lists Devil's Dare as model 670, August 1982, 3,832 units, four players, and notes it as the first System 80A game. It has three flippers, three pop bumpers, five kicking rubbers, two spinners, three drop target banks and three-ball multiball.

| driver | build |
| --- | --- |
| `dvlsdre` | Speech build with the Votrax sound/speech board, as in the manual. |
| `dvlsdrea` | Another control ROM for the same speech build. The ROM library does not hold it, so it was not run. |
| `dvlsdre2` | Sound-only board and ROM, no speech. It gave the same switch, lamp and solenoid responses as `dvlsdre`. |

All three share the playfield, the addresses and the display layout.

## Controller contract

Use the [System 80 profile](../../controllers/pinmame/gts80.json). Switch numbers are strobe digit then return digit, and public 1 means closed.

- Every playfield switch is normally open. The slam switch (-1) is normally closed on the machine, and PinMAME publishes 1 when it opens. Hold it at 0.
- Start with three balls: switches 50 and 51 closed, 55 open.
- Solenoid 7 and lamp 8 have no load. Only the ROM's service tests drive them.
- Three lamp outputs are not lamps: 2 is the coin lockout coil, 9 is the fifth sound command bit, and **12 is the ball release coil**. A table that only listens to solenoids never gets a ball.
- Lamp 0 is relay Q (game on) and lamp 1 is relay T (tilt). The flippers, pop bumpers, kicking rubbers and ball saver get their +24 V through both.
- The flipper buttons drive the coils directly. PinMAME's solenoids 45 to 48 only repeat the buttons while a game is on.

### Numbers that sources exchange

- **Lamps 6 and 7.** Closing right bottom target #3 (switch 23) lights public lamp 6, and #4 (switch 33) lights lamp 7. The manual's lamp list agrees, but its location drawing prints L7 on the third insert and L6 on the fourth, and the table follows the drawing. The drawing uses the playfield sheet's numbers, which are exchanged against the driver board's for these two pins, so by pin it gives the same result. Use the ROM's order: 6 is the third insert from the rear, 7 the fourth.
- **Lamps 10 and 11.** 10 is High Game to Date and 11 is Game Over. The general driver board sheet prints them the other way round.
- **Switches 53 and 54.** 53 is the outer right return lane and 54 the inner one. The retained table has them exchanged, so its lanes light the wrong feature.

## Mechanisms and rules

**Trough.** A drained ball rests in the corner under the apron, where it closes 55, and solenoid 9 lifts it into the trough. Switch 50 senses the first position and 51 the third, so 51 is closed only when all three balls are home. Lamp output 12 lets one ball into the shooter lane, and the player plunges it by hand.

**Drop targets.** Each bank has one reset coil: solenoid 1 for the top three (04, 14, 24), 5 for the left five (00 to 40) and 6 for the right five (01 to 41). The manual's rules call the right bank "center" or "middle". A target keeps its switch closed until the bank rises. Its lamp flashes while the target is still to be hit and stays on after the hit; the four right bottom targets work the same way. Completing any bank also arms the ball saver with solenoid 4.

**Multiball.**

1. Completing the right bank flashes lamp 34. The next ball in the Captive Cave (switch 06, lower hole at the left wall) stays there, and the ROM serves another ball.
2. Completing the left bank then flashes lamp 35. The next ball in the Captive Pit (switch 05, upper hole behind the left spinner) stays there too, and the third ball is served.
3. The third ball's first switch makes the ROM fire solenoids 2 and 3, which release both balls.

The pit does not capture before the cave: solenoid 2 ejects the ball. Unlit holes eject after about 1.2 seconds. The outer return lanes give two-ball play. With lamp 41 lit the left one (43) lights lamp 42; with lamp 17 lit the right one (53) lights lamp 33. While either lamp is on, a ball in the Captive Cave stays there and the ROM serves another. The next switch fires solenoid 3 and starts two-ball play. After the left lane, only the rollunder's lamp 42 shows that the cave will hold the ball.

**Ball saver.** This is a kickback in the left outlane that the player fires with a green button on the left side of the cabinet, next to the red flipper button. Solenoid 4 only arms it by pulsing relay B, which latches itself and lights the two outlane lamps. While B is on, the button fires the kicker coil. The kick opens a normally closed contact that releases B, so each arming gives one kick. Tilt and game over also release it. PinMAME has no address for the button, the coil, the contact or the two lamps, so a recreation has to build them:

- set "armed" on solenoid 4, light both lamps, clear it on tilt or game over;
- on the green button while armed, fire the kicker and clear "armed".

The retained table lights the lamps but never fires its kicker.

**Lanes.** With lamp 40 lit (top bank completed), the left inside lane (44) lights the right spinner, lamp 32, and the right inside lane (54) lights the left spinner, lamp 31. The left bottom targets light the outer lanes: the upper one (45) lights lamp 17 on the right, the lower one (46) lights lamp 41 on the left. With 41 lit, the left outer return lane (43) lights the rollunder, lamp 42, and arms the cave (see Multiball).

**Awards.** Completing the four top left targets twice lights Special, lamp 15, on the right outlane. Completing the four right bottom targets once with 3 balls, or twice with 5, lights Extra Ball, lamp 43, on the rollunder. One bank of five plus the top bank gives 2X, all three banks give 3X.

**Multi-ball bonus.** The ordinary bonus counts on the left backglass display. In multiball the right one, captioned Multi-Ball Bonus and Multi-Mode Timer, collects 1,000 points times the balls in play for each drop target and each of the eight targets in the two banks of four. Reaching 50,000 with two balls or 70,000 with three earns multi-mode, a timed round shown on the same display. When it runs out, the playfield goes dead until the balls drain.

**Direct devices.** Three pop bumpers share scoring switch 34 and five kicking rubbers share 52. Their own contacts fire the coils without the CPU.

## Displays

Four seven-digit scores (index 0 to 3), credits (4, 5), ball and match (6, 7), the six-digit Bonus display at the left (8) and the six-digit Multi-Ball Bonus and Multi-Mode Timer display at the right (9). Lamps 13 and 14 light the two captions above display 9. All are in the backbox.

## Lighting

- Lamps 3 to 7 and 15 to 47 are #44 bulbs on +6 V DC in the playfield. A tilt cuts that supply for all of them except lamp 3. PinMAME does not model the cut, so darken them when lamp 1 comes on. The lightbox lamps (3, 10, 11, 13, 14) have their own unswitched supply: leave them to the ROM.
- Lamp 3 lights the insert between the flippers and the Shoot Again light in the backbox.
- The playfield illumination is on whenever relay T is released, also between games. It has 27 bulbs: 24 under the plastics and at the edges, and one in each pop bumper, which has a second bulb on lamp 16. The manual leaves the bulb count blank; the holes of the bare board give it.
- Two more lamps sit under the red arrows of the left outlane, about (0.04, 0.65) and (0.04, 0.76). Relay B lights them while the ball saver is armed.
- The lightbox's Match, Ball in Play and Tilt lights follow relays Q and T.

## Sound

The sound/speech board's switch SB1-6 is printed NOT USED, but the game's sound ROM reads it. With it OFF the ROM drops seven commands, as many as the manual lists speech phrases. Leave public DIP 38 ON for speech. DIPs 41 and 42 belong to the sound-only board of `dvlsdre2`.

## Placement

A check against the manual's two location drawings validates 46 of the 47 table placements it covers. Every callout was read independently of the table, each page was fitted on its own control points, and a placement validates only when its callout lands within 0.07 normalized twice: under that control fit, and under a fit of the page's other callouts (`tools/seeds/gottlieb/devil-s-dare-1982-callouts.json`).

Three photographs check the rest. Two show boards without parts and one a complete playfield from below; each was fitted to the table on its lamp inserts and checked point by point. They confirm the place of every insert and supply what the table lacks or puts elsewhere: the illumination bulbs, the two outlane lamps, the outhole and ball release coils, the two trough switches, the rollunder switch, a ten point contact and the playfield tilt. The table's own illumination bulbs are up to 0.04 off, and `GI_8` stands where the board has no hole, so do not copy them. Details are in [the spatial report](../../reports/spatial/gottlieb/devil-s-dare-1982.md).
