# Evel Knievel (Bally 1977)

Coverage: **author ready**. Every address, mechanism and playfield position is validated, and no conflict is open.

Bally game #1094-E, project date July 06, 1976, manufactured June 1977, IPDB 4499, OPDB `G59wx-MLnZ3`. Four players, 14,000 units, design by Gary Gayton, art by Paul Faris. A one-ball, six-digit, chime-equipped game on the AS-2518-17 MPU. A standard-width Bally of the period: the retained table's playfield is 952 x 1974 units.

Bally also built an electromechanical Evel Knievel in 1977. This record covers the solid-state game only.

## Sources and how they are weighed

- **ROM behaviour** (pinned LibPinMAME harness at PinMAME `46e1a01a`, `evidence/runtime/by17/evel-knievel-1977-harness.json`) decides public addresses and runtime semantics. The solenoid test pairs each printed number with a public output, the switch test shows each closed address, and gameplay, S-U-P-E-R, C-Y-C-L-E, drop target, game-end, four-player and tilt probes tie switches to coils, scores and lamps. Every run kept PinMAME's default option switches: S20 (credit display) and S21 (match) on, all others off. That is a 3-ball game in which S-U-P-E-R, the drop targets and a lit outlane award no credit or extra ball. The match still awards a credit.
- **The manual** (FO-541, IPDB scan, 49 pages with the schematics) decides printed names, wiring and what is fitted: the identification tables (PDF 20), Figure V (PDF 21), Figure II and the parts list, the adjustments, and the sheets for the lamp driver (36-37), the solenoid driver (38-39), the back box (44-45), the playfield (46-47) and the cabinet (48-49).
- **The retained table** (HauntFreaks and 32assassin's version 4.0.1, `evelknie`) decides runtime bindings and gives the playfield frame. What it gets wrong is listed under *Table differences*.
- **Photographs** of a bare board from both sides and of a wired underside (IPDB), and of a stripped playfield (Pinside), decide where the lamp sockets, the slingshot switches, the panel tilt, the outhole and the ends of the drop target bank are.
- **Pinned PinMAME** (`src/wpc/by35games.c`, `by35.c`, `core.c`) decides controller topology: `GEN_BY17`, `dispBy6`, `FLIP_SW(FLIP_L)`, no sound board.

## Solenoids: printed numbers are test order, not addresses

The manual numbers fifteen loads 01-15, and Figure V prints those numbers in squares. They are the order of the ROM's solenoid test. Pairing each pulse with the number on the displays gives, identically on both drivers run:

| printed | load | public | connector (wire) |
| ---: | --- | ---: | --- |
| 01 | Outhole kicker | 7 | A3J1-5 (63) |
| 02 | Knocker, in the back box | 6 | A3J3-4 (83) |
| 03 | Saucer kicker | 8 | A3J5-10 (74) |
| 04 | 10 point chime | 2 | A3J2-9 (58) |
| 05 | 100 point chime | 3 | A3J2-10 (57) |
| 06 | 1000 point chime | 4 | A3J2-11 (56) |
| 07 | Extra chime | 5 | A3J2-12 (54) |
| 08 | Top thumper bumper | 9 | A3J5-12 (75) |
| 09 | Middle thumper bumper | 10 | A3J5-11 (78) |
| 10 | Bottom thumper bumper | 11 | A3J5-9 (71) |
| 11 | Left slingshot | 12 | A3J5-15 (85) |
| 12 | Right slingshot | 14 | A3J5-14 (83) |
| 13 | Drop target reset, two coils | 13 | A3J5-13 (80) |
| 14 | Coin lockout | 18 | A3J2-8 (36) |
| 15 | K1 relay (flipper enable) | 19 | on the A3 board |

Public 1 and 15 have a transistor and pins but no load. The playfield coils take +43 VDC on A2J1-6 (wire 30). The sheets disagree on the wires of A3J5-10, -11 and -12 (the back box diagram prints 40, 70 and 65), and the cabinet sheet prints the 10 point chime's pin as A3J2-4; the devices are not in doubt.

## Continuous outputs

- **18, the coin lockout** (CONT. 4, Q19). Held energized in attract mode and play. While the outhole bonus counts down the ROM drops and raises it.
- **19, the K1 flipper-enable relay** (CONT. 1, Q15). Raised from game start to game over; a tilt drops it.
- **17 and 20** (CONT. 2 and 3) have no load. They assert only in the pulse that drives all four continuous outputs together at power-up and after a slam.

## Switches

The printed switch numbers are public addresses: Bally numbers the five-column matrix sequentially, and the ROM's switch test shows every number from 01 to 40 when that address closes. The manual prints 12-15, 27, 28 and 33-35 with no description, so they are unused; 41-48 do not exist on this game.

- 1-5 are the drop targets A to E, A at the rear and E at the front.
- 7 carries three parallel tilt contacts. The panel tilt is a weighted blade switch on the underside of the playfield, right of the centre; the plumb bob and the ball tilt are on the left cabinet side near the front door.
- 16 is the slam switch on the coin door. The factory fitted that one; the manual lets the operator add more, and the cabinet sheet draws a second position in the cabinet in parallel on the same address.
- 25, 26 and 32 each join a left and a right part: the two E.K. bumpers, the two red targets in front of them, and the two flipper feeder lanes.
- 36 and 37, the slingshots, each carry two leaf switches, one near each end of the rubber, although Figure V prints each number once.
- The coins are 10 = Coin I (left), 11 = Coin II (if used) and 9 = Coin III (right). The VPinMAME Bally library numbers them differently, and calls public 2 a ball-roll tilt, which on this game is drop target B.

Every contact is a leaf that rests open. The playfield sheet draws a capacitor across only three playfield cells: the center target (22), the middle bumper (39) and the top bumper (40).

## Flippers

Two flippers, AQ-25-500/34-5050. The buttons are not matrix switches: they go to the solenoid driver (A3J2-1 right, A3J2-2 left) and reach the coils only through a K1 contact, so the flippers work only while the ROM holds 19. A contact bypasses each hold winding until the end of the stroke. PinMAME publishes the buttons as synthetic outputs: 84 (left) raises 47 and 48, 82 (right) raises 45 and 46. Use 48 and 46; 45 and 47 repeat them and report no winding.

## Lamps

Fifty-five circuits are used; public 6, 21, 24, 35 and 58 have an SCR and a pin but no lamp. Each address is `16 * d + a + 1` for lamp data line `d` and decoder address `a`.

- **Back box (18):** shoot again 11, ball in play 13, match 27, high score to date 29, game over 45, tilt 61, the number of players 14, 30, 46 and 62, the player up 15, 31, 47 and 63, and the jump lamps 12, 28, 44 and 60, which chase without a pause.
- **Playfield (37):** bonus ladder 1K-10K (1, 17, 33, 49, 2, 18, 34, 50, 3, 19); double bonus (51); the five arrow outputs S, U, P, E, R (4, 20, 36, 52, 5), each with two bulbs, one behind a letter in the sprocket wheel at the rear and one in the arrow above the letter row; the letters S, U, P, E, R (7, 23, 39, 55, 8); C-Y-C-L-E (9 top C, 25 top Y, 10, 26 and 42 at the targets); drop target awards double bonus (54), extra ball (38) and special (22); spinners (56 left, 40 right); outlane specials (57 left, 41 right); the caps of the top and middle bumper together (53) and of the bottom bumper (37); same player shoots again (43); and the credit window in the apron (59).

Two traps in the sheets. Both E lamps are printed "E": 55 belongs to S-U-P-E-R and 42 to C-Y-C-L-E. The letter R (8) is printed as not used on the lamp driver and back box sheets, but the playfield sheet names it and the ROM lights it.

Public 58 stays lit in attract mode and play although nothing is connected to it: the ROM writes it together with 10, 26 and 42, which share its decoder address. A recreation should ignore it.

Shoot again (11 in the back box, 43 on the playfield) blinks with the other lamps in the self-test's lamp test and stayed dark in play, because no option awarded an extra ball. Both identities rest on the sheets; 43 also has the insert's printed legend and the table script, which comments out its line for 11.

## General illumination

No PinMAME output switches it: a recreation keeps it on while the machine is on. The record has one device for each string, bound to the controller profile's own numbers 1-4 instead of an output address. The strings run on 5.9 VAC: the playfield (1) through A2J1-5 and A2J1-8, with no bulb count printed; the back box with 14 (2) and 13 bulbs (3); and three bulbs on the coin door (4). All bulbs are #44.

The playfield has 18 of them, each measured at its drilled hole in a bare board and confirmed on another photograph. Every hole of lamp size in the bare board is accounted for. `reports/spatial/bally/evel-knievel-1977.md` lists the offsets.

| Where | Sockets (x, y) |
| --- | --- |
| Rear left corner | (0.180, 0.035), (0.100, 0.072) |
| Rear right corner | (0.817, 0.036), (0.901, 0.070) |
| Beside the top C lane | (0.159, 0.181), (0.267, 0.181) |
| Beside the top Y lane | (0.637, 0.181), (0.745, 0.180) |
| Under the long guide on the right, rear and front | (0.752, 0.248), (0.736, 0.341) |
| Right wall behind the C-L-E targets, rear and front | (0.852, 0.445), (0.865, 0.530) |
| Left wall behind the drop targets, rear and front | (0.044, 0.425), (0.059, 0.527) |
| Left slingshot | (0.181, 0.714), (0.223, 0.759) |
| Right slingshot | (0.726, 0.718), (0.683, 0.763) |

The two E.K. bumpers have no bulb. The caps of the three thumper bumpers are lit by the controlled lamps 53 and 37.

## Mechanisms and rules a recreation needs

The scores below come from the retained runs unless the manual is named.

- **Outhole.** One ball, no trough. The ball rests on switch 8; the kicker (7) serves it to the shooter alley at game start and after each bonus count. Before each ball the ROM also resets the drop targets (13) and pulses the saucer kicker (8). The last drain of a game fires none of the three, and the ball stays in the outhole.
- **Scoring switches move the lamps.** Each closure worth 10 points moves the lit S-U-P-E-R arrow one place, toggles the upper bumpers' caps (53) and moves a lit outlane special to the other side. Each 500-point closure advances the bonus one step and moves the lit spinner to the other side. The saucer and the center target (3,000) move the arrow and the bonus, but neither the caps nor the spinner light. A closure worth 100 or 1,000 changes none of them. The switch does this, not the points: after a tilt the left slingshot scored nothing and fired no coil, and still moved the arrow and lit 53.
- **Drop targets** (1-5, reset 13). 500 and a bonus step each. The fifth fires the reset. The first set scores 5,000 and lights DOUBLE BONUS; the lit award then moves from 54 to 38 and after the second set to 22, where it stays. S27 and S28 set the second award, S29 and S30 the third and later ones. A new ball starts at 54 again.
- **S-U-P-E-R.** The top saucer (29) and the center target (22) do the same thing: 3,000 points, the letter of the lit arrow, the next arrow, and a bonus step. The arrow runs S, U, P, E, R and round again. The fifth letter clears all five and gives the award of S25 and S26. A new ball starts without letters.
- **C-Y-C-L-E.** Two top lanes (21 C, 20 Y) and three targets on the right wall (19 C, 18 L, 17 E, rear to front), 500 and a bonus step each. Their lamps start lit and go out when made. The three targets light the bottom bumper for 1,000. All five letters light the outlane special; a second set on the same ball lights nothing more. The manual says that the three targets alone also light the outlane special, which the ROM did not do.
- **Outlanes** (24 left, 23 right). 1,000 while unlit. A lit one gives the award of S31 and S32 instead of the points: with both off it scored nothing and struck no chime. With S24 off one side is lit, first the left, and each 10-point score moves it; with S24 on the manual lights both.
- **Feeder lanes** (32). 500 and a bonus step.
- **Spinners** (31 left, 30 right). 1,000 a turn when lit and 10 when not. In a 3-ball game the right one is lit at the start of a ball. The manual says that in a 5-ball game both score 10 until all drop targets have been knocked down.
- **Thumper bumpers.** 40 fires 9 (top, right of the centre), 39 fires 10 (middle, left) and 38 fires 11 (bottom, centre). The upper two score 10, or 100 while 53 is lit. The bottom one scores 10, or 1,000 while 37 is lit.
- **E.K. bumpers** (25). Two passive bumpers behind the saucer, 10 points; they have a skirt switch and no coil.
- **Top red targets** (26). 100 points.
- **Slingshots.** 37 fires 12, 36 fires 14; 10 points.
- **Bonus.** 1,000 to 15,000, one lamp up to 10K and two above. It counts down at the drain with a stroke of the 1000 chime for each 1,000, twice as many when doubled. A tilt loses it.
- **Match.** At the end of a game the ROM shows a two-digit number. In one retained run it equalled the last two digits of the score, and the knocker fired once and a credit was added.
- **Tilt and slam.** A tilt drops the flipper relay and lights TILT (61). Coils and scores stay dead until the ball drains, though the left slingshot still moved the arrow and lit 53. The bonus is not counted, and the next ball plays normally. A slam ends the game: the lamps go out, and about six seconds later the power-up sequence runs and GAME OVER lights.
- **Passive parts.** One-way ball gates stand at both ends of the arch (A-1475-10 left, A-1475-9 right), and a wire gate (AS-2250-24) closes the shooter lane. The table models them as `Gate2`, `Gate`, and `Gate1` and `Gate3` in the shooter lane. Four posts, one at the front end of each side wall and one at the top of each slingshot, can be set to conservative, medium or liberal.
- **Sound.** Four chimes in the cabinet. A tune plays at power-up. The manual gives S8 as the switch for the melodies (ON plays them); with S8 off both ROMs run still played the power-up tune.

Two printed details disagree inside the manual. Its feature page gives one credit for S-U-P-E-R as the recommended 3-ball award, its adjustment page underlines two. The option table is what the ROM reads, so both can be set.

## Table differences

A recreation that starts from the retained table should know that:

- its drop targets are numbered from the front, `SW1` to `SW5`, while the manual numbers them from the rear: switch 1 belongs at `SW5`;
- its insert lights are overlays and mark no socket, and `L59` lies beside the credit window lamp's hole;
- `GI_Bumper_4` and `GI_Bumper_5` light the two E.K. bumpers, which have no bulb;
- it has no panel tilt and one wall per slingshot;
- its option-switch form leaves out the coin options and S7.

## Variants

Three drivers, one physical machine.

- `evelknie`: the 1977 production ROMs and the reference.
- `evelknib` (Bally/Oliver, free play): 4 KiB replacement ROMs (2732) for the same machine, in place of the original 2 KiB 2716s. Its `info.txt` says to burn a 2732, so the MPU board has to be configured for 2732s. It also says that free play is on when S17, S18 and S19 are all on, that credits then never fall below 01, and that player 1's display shows the version number after power-on. The runs show that version as 02, in turn with 00, until the start of the first game clears the display, where `evelknie` shows only 00. With free play off it answered the retained service tests and gameplay probes like `evelknie`.
- `evelknic` (2019, free play+): replacement ROMs of the original sizes. It was not run, because its ROM was not available. PinMAME gives it the same hardware definition and notes that it removes a tilt exploit.

## Displays

Four six-digit player displays (controller indices 0-3, segment starts 2, 10, 18, 26), a two-digit credit display (index 4, start 35) and a two-digit match and ball-in-play display (index 5, start 38). Scores end in 0, so the highest is 999,990.

## Option switches

S1-S5, S9-S13, S22 and S23 set the coin chutes, S6 the high score feature award, S8 the melodies, S14 and S15 the high score to date award, S16 three or five balls, S17-S19 the maximum credits, S20 the credit display, S21 the match, S24 the C-Y-C-L-E outlanes, S25 and S26 S-U-P-E-R, S27-S30 the drop targets and S31 and S32 the outlanes. S7 has no function: the manual gives none and the ROM never reads it.

## Spatial placement

Every playfield device has a validated position; `reports/spatial/bally/evel-knievel-1977.md` lists the fits and offsets.

- **Lamps and general illumination.** Each socket was measured at its hole or insert in the bare board seen from above, fitted to the table frame, and checked on the board's other face and on the other photographs.
- **The three bumper cap lamps** are at the bumpers' centres, the table's own points, confirmed by the cut-outs in the bare board.
- **The slingshot switches, the panel tilt, the outhole and the two drop target reset coils** were measured the same way, because the table has no object for them.
- **Other switches and coils** use the table's objects, each confirmed by its numbered callout on Figure V or its part on Figure II.
- **The saucer, the bumpers and the flippers** use the table's points, confirmed by the openings and holes of the bare board.

## Legacy aliases

The record keeps the `pinmame.solenoid` alias of output 13 from the record it replaces; the numeric aliases are its own.
