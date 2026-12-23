# Strikes and Spares (Bally 1978)

Coverage: **author ready**. Every address, mechanism and playfield position is validated, and no conflict is open.

Bally game #1135-E, project date August 11, 1977, manufactured June 1978, IPDB 2406, OPDB `GrleW-MYeod`. Four players, 12,820 units, design by Gary Gayton, art by Kevin O'Connor. A one-ball, six-digit, chime-equipped game on the AS-2518-17 MPU. A standard-width Bally of the period: the retained table's playfield is 952 x 1974 units.

## Sources and how they are weighed

- **ROM behaviour** (pinned LibPinMAME harness at PinMAME `46e1a01a`, `evidence/runtime/by17/strikes-and-spares-1978-harness.json`) decides public addresses and runtime semantics. The solenoid test pairs each printed number with a public output, the switch test shows each closed address, and gameplay, rack, S-P-A-R-E, lane, award, four-player and tilt probes tie switches to coils, scores and lamps. Every run kept PinMAME's default option switches: S20 (credit display) and S21 (match) on, all others off. S14 and S15 off is novelty mode: specials score 50,000 and extra balls 20,000.
- **The manual** (IPDB scan with schematics, 50 pages) decides printed names and what is fitted: the identification tables (PDF 20), Figure V (PDF 21), the features, adjustments, parts and assembly pages. **The schematic sheets** decide wiring: lamp driver W-1182-8c, solenoid driver W-1183-8c, plug connectors W-1187-4c, cabinet W-1186-4c and playfield W-1192-4c.
- **The retained table** (32assassin's VPX version 1.1, `stk_sprs`) decides runtime bindings and gives the playfield frame. It has defects, listed under *Table defects*.
- **Photographs** of a bare playfield (the table's own rectified playfield picture) and of two machines' wired undersides (Pinside gallery) decide where the lamp sockets, the rebound and slingshot switches and the outhole are.
- **Pinned PinMAME** (`src/wpc/by35games.c`, `by35.c`, `core.c`) decides controller topology: `GEN_BY17`, `dispBy6`, `FLIP_SW(FLIP_L)`, no sound board.

## Solenoids: printed numbers are test order, not addresses

The manual numbers fourteen loads 01-14, and Figure V prints those numbers in squares. They are the order of the ROM's solenoid test. Three presses of the self-test button start it; pairing each pulse with the number on the displays gives, identically on both drivers run:

| printed | load | public | connector (wire) |
| ---: | --- | ---: | --- |
| 01 | Outhole kicker | 7 | A3J1-5 (95) |
| 02 | Knocker, in the back box | 6 | A3J3-4 (83) |
| 03 | Saucer kicker | 8 | A3J5-10 (74) |
| 04 | 10 point chime | 2 | A3J2-9 (58) |
| 05 | 100 point chime | 3 | A3J2-10 (57) |
| 06 | 1000 point chime | 4 | A3J2-11 (56) |
| 07 | Extra chime (10,000) | 5 | A3J2-12 (54) |
| 08 | Left thumper bumper | 9 | A3J5-12 (75) |
| 09 | Right thumper bumper | 10 | A3J5-11 (78) |
| 10 | Bottom thumper bumper | 11 | A3J5-9 (71) |
| 11 | Left slingshot | 12 | A3J5-15 (85) |
| 12 | Right slingshot | 14 | A3J5-14 (83) |
| 13 | Coin lockout door | 18 | A3J2-8 (36) |
| 14 | K1 relay (flipper enable) | 19 | on the A3 board |

Public 1, 13 and 15 have a transistor and a pin but no load. The playfield sheet still draws unlabelled coil symbols on the pins of 13 and 15, which the plug-connector sheet prints N/U. The playfield coils take +43 VDC on wire 60; all but the flippers take it through the 1 A slow-blow playfield fuse (wire 30).

## Continuous outputs

- **18, the coin lockout** (CONT. 4, Q19). Held energized in attract mode and play. While the outhole bonus counts down the ROM drops and raises it several times.
- **19, the K1 flipper-enable relay** (CONT. 1, Q15). Raised from game start to game over; a tilt drops it.
- **17 and 20** (CONT. 2 and 3) have no load. They assert only in the pulse that drives all four continuous outputs together at power-up and after a slam.

## Switches

The printed switch numbers are public addresses: Bally numbers the five-column matrix sequentially, and the ROM's switch test shows every number from 01 to 40 when that address closes. The manual prints 15 with no description and no sheet names it, so it is unused; 41-48 do not exist on this game.

- 7 carries three parallel tilt contacts. The panel tilt is a weighted blade switch on the underside of the playfield, at the front left; the plumb bob and the ball tilt are on the left cabinet side near the front door.
- 16 is the slam switch on the coin door. The factory fitted that one; the manual lets the operator add more. The switch table's (2) and the cabinet sheet include a second, optional position in the cabinet, in parallel on the same address.
- 36 and 37, the slingshots, each carry two leaf switches, one near each end of the rubber, although Figure V prints each number once.
- The coins are 10 = Coin I (left), 11 = Coin II (middle) and 9 = Coin III (right). The VPinMAME Bally library numbers them differently, and calls public 2 a ball-roll tilt, which on this game is the top "C" lane.

Every contact is a leaf that rests open. The playfield sheet draws a capacitor across the quick ones: the top lanes, the pins, the stand-up targets and the bumpers.

## Flippers

Two flippers, AQ-25-500/34-5050. The buttons are not matrix switches: they go to the solenoid driver (A3J2-1 right, A3J2-2 left) and reach the coils only through a K1 contact, so the flippers work only while the ROM holds 19. A normally closed end-of-stroke contact bypasses each hold winding. PinMAME publishes the buttons as synthetic outputs: 84 (left) raises 47 and 48, 82 (right) raises 45 and 46. Use 48 and 46; 45 and 47 repeat them and report no winding.

## Lamps

Sixty circuits, all used: public 1-15, 17-31, 33-47 and 49-63. Each is `16 * d + a + 1` for lamp data line `d` and decoder address `a`.

- **Back box (10):** shoot again 11, ball in play 13, match 27, high game to date 29, game over 45, tilt 61, and the player-up lamps 15, 31, 47 and 63.
- **Playfield (50):** bonus ladder 1K-10K (1, 17, 33, 49, 2, 18, 34, 50, 3, 19) and 20K (35); 2X, 3X, 5X (56, 40, 44); pins 1-10 (6, 22, 38, 54, 7, 23, 39, 55, 8, 24); S-P-A-R-E (52, 36, 20, 4, 5) and its special (28); A, B, C (53, 21, 37), A-B-C 5,000 (60) and special (12); strike value 5,000 to special (9, 25, 41, 57, 10, 26); auto strike (58); spinner (51); return-lane extra balls (46 left, 62 right); outlane specials (14 left, 30 right); the bottom bumper's cap (42); same player shoots again (43); and the credit window in the apron (59).

The return-lane and outlane lamps leave the driver board on the connector marked TO BACKBOX but are routed back down to the playfield. The sheets disagree on two wire numbers (34 and 35 swap between the outlanes) and print A5J2-22 both as N/U and as BALL IN PLAY; the devices and pins are not in doubt.

Shoot again (11 in the back box, 43 on the playfield) blinks with the other lamps in the self-test's lamp test and stayed dark in play, because no extra ball is awarded in novelty mode. Both identities rest on the sheets; 43 also has the insert's printed legend and the table script, which comments out its line for 11.

## General illumination

No PinMAME output switches it: a recreation keeps it on while the machine is on. The record has one device for each string, bound to the controller profile's own numbers 1-4 instead of an output address. The strings run on 5.9 VAC: the playfield (1) through A2J1-5 and A2J1-8, with no bulb count printed; the back box with 11 (2) and 14 bulbs (3); and three bulbs on the coin door (4). The caps of the two upper bumpers have no controlled lamp. All bulbs are #44.

The playfield has 26 of them. Twenty-four sockets are measured on photographs: at their drilled holes in a bare playfield, or for the three target sockets on a wired underside. Each is confirmed on an underside photograph, and every hole of lamp size in the bare playfield is accounted for. `reports/spatial/bally/strikes-and-spares-1978.md` lists the offsets.

| Where | Sockets (x, y) |
| --- | --- |
| Rear left corner | (0.182, 0.036), (0.100, 0.072) |
| Rear right corner | (0.817, 0.036), (0.901, 0.071), (0.790, 0.124) |
| Beside the top lanes, left to right | (0.296, 0.137), (0.402, 0.137), (0.501, 0.137), (0.607, 0.137) |
| Left of the left bumper, rear and front | (0.200, 0.177), (0.170, 0.272) |
| Right of the right bumper | (0.675, 0.204) |
| Caps of the two upper bumpers | (0.283, 0.237), (0.614, 0.240) |
| Right edge, rear to front | (0.877, 0.206), (0.875, 0.301) |
| On the brackets of the S, A and E targets | (0.848, 0.375), (0.840, 0.472), (0.831, 0.571) |
| Left edge, rear to front | (0.053, 0.412), (0.060, 0.464), (0.065, 0.592) |
| Left slingshot | (0.179, 0.702), (0.223, 0.747) |
| Right slingshot | (0.725, 0.707), (0.683, 0.751) |

The two cap bulbs were not seen from below, because the coils hide them; photographs of a powered game show both glowing while the bottom bumper's controlled cap is dark. The table's own lights miss the socket right of the right bumper, and its GI_31 and GI_33 on the right wall mark no socket: use the three target brackets instead.

## Mechanisms and rules a recreation needs

- **Outhole.** One ball, no trough. The ball rests on switch 8; the kicker (7) serves it to the shooter alley at game start and after each bonus count, which strikes the 1000 chime once per step. After the last ball of a game it stays in the outhole.
- **Bowling rack.** Ten star rollover buttons, pin 1 nearest the player: switches 17-24, 26 and 27. Nothing moves. A lit pin scores 1,000 and goes out; the manual gives 100 for an unlit one. The tenth pin scores the lit strike value, advances it and relights the rack; with none lit it scores 500 and lights the 5,000. Standing pins are remembered from ball to ball. S29 ties 1-3, 2-5 and 8-9.
- **Strike value.** 5,000, 10,000, 15,000, 20,000, 30,000, special. S23 starts it at 5,000 instead of nothing. After the special scored in the retained run, 30,000 was lit again and stayed lit while the saucer and the B lane each scored it. The tenth pin and the B lane with AUTO STRIKE lit advance the value.
- **Top saucer** (switch 32, kicker 8). Scores the strike value (500 with none lit), advances the bonus three steps and kicks the ball out. The manual says the strike value then advances. In the retained runs it did not: two visits in a row scored the lit 10,000 and left its lamp lit. The ROM also fires the kicker once at power-up.
- **A-B-C lanes** (3, 1, 2). 500 and a bonus step each. With S30 off the sets give 2X, 3X, 5X with the 5,000 lite, then 5,000 and the special lite, then the special. B also lights the spinner for 1,000 and, while AUTO STRIKE (58) is lit, scores the strike value (500 with none lit, which lights the 5,000); S31 keeps 58 lit.
- **S-P-A-R-E targets** (33, 31, 30, 29, 28, rear to front). 500 and a bonus step each. The first set lights an extra-ball return lane, the second an outlane special and the spare special, and later sets score the special.
- **Alternation.** Every 10-point closure toggles 58 and moves the lit return lane and outlane to the other side: rebound 13, both slingshots, and the spinner while it is unlit. The bottom bumper (38) toggles 58 with every closure, lit or unlit, but leaves the lanes alone. Nothing else alternates: not the lit spinner, the upper bumpers (39, 40), the 50-point rebound (14), the side target or the pins. S24 and S32 light both sides instead.
- **Return lanes and outlanes** (5, 4 and 35, 34). A return lane scores 500 and a bonus step, an outlane 1,000. A lit return lane gives an extra ball and a lit outlane a special, which S14 and S15 make a replay, an extra ball or points. In novelty mode they score 20,000 and 50,000. The manual gives the same points in extra-ball mode while SAME PLAYER SHOOTS AGAIN (43) is lit.
- **Spinner** (25). 10 a spin, 1,000 when lit. Unlit spins alternate the lamps as above.
- **Bumpers.** 39 fires 9, 40 fires 10, 38 fires 11. They score 100 in the ROM, though the manual's general page says 10 unlit. The bottom one scores 1,000 once its cap is lit, by the first A-B-C set in the retained run.
- **Slingshots.** 37 fires 12, 36 fires 14; 10 points.
- **Bonus.** 1,000 to 29,000, times the multiplier; a tilt loses it. S22 remembers the multiplier.
- **Tilt and slam.** A tilt drops the flipper relay and lights TILT (61) until the ball drains. A slam ends the game: the manual says the feature lights go out and the game stays dead for a while, then GAME OVER lights and the power-up tune plays.
- **Passive parts.** One-way ball gates stand at both ends of the arch (A-1475-10 left, A-1475-9 right); the table models them as `Gate`, `Gate1` and the shooter lane's `BallReleaseGate`. The rear post of each slingshot can be set to conservative, medium or liberal, which changes the outlane opening.
- **Sound.** Four chimes in the cabinet. The power-up tune is the horse-racing "Call to the Post". The manual gives S8 as the switch for the tunes (ON plays them). With S8 off both ROMs run still played the power-up tune.

## Table defects

A recreation that starts from the retained table should correct these:

- `Bumper1_Hit` (left) pulses 38, `Bumper2_Hit` (right) 39 and `Bumper3_Hit` (bottom) 40. The right numbers are 39, 40 and 38. The corpus 2.0 script pulses 40, 39 and 38 from `Bumper1`, `Bumper2` and `Bumper3`; its geometry is not retained, so whether that swaps the upper two is not known.
- Lights `l4` (R) and `l5` (E) lie on each other's inserts.
- The handlers `sw13_hit` and `sw14_hit` have no object, so the two rebounds never score.
- The option-switch form tests S30 with the mask of S26.

## Variants

Three drivers, one physical machine.

- `stk_sprs`: the 1978 production ROMs and the reference. Pinned `driver.c` notes that Bell's The Hunter used the same ROMs; that machine is not part of this record.
- `stk_sprb` (Bally/Oliver, free play): larger replacement ROMs for the same boards, needing a jumper change. Its `info.txt` says that free play is on when S17, S18 and S19 are all on, that credits then never fall below 01, and that player 1's display shows the version number after power-on. The runs show that version as 02, in turn with 00, until the start of the first game clears the display, where `stk_sprs` shows only 00. With free play off it answered the retained service tests and gameplay probes like `stk_sprs`.
- `stk_sprc` (2018, free play+): replacement ROMs of the original sizes. It was not run, because its ROM was not available; PinMAME gives it the same hardware definition.

## Displays

Four six-digit player displays (controller indices 0-3, segment starts 2, 10, 18, 26), a two-digit credit display (index 4, start 35) and a two-digit match and ball-in-play display (index 5, start 38). Scores end in 0, so the highest is 999,990.

## Spatial placement

Every playfield device has a validated position; `reports/spatial/bally/strikes-and-spares-1978.md` lists the fits and offsets.

- **Lamps.** The table's insert lights are overlays with no bulb. Each socket was therefore measured on photographs: the sockets of the wired underside, fitted to the table frame, each checked against its insert or hole in the bare playfield.
- **The bottom bumper's cap lamp** is the table's own bulb, confirmed by Figure V.
- **Rebounds, slingshot switches, the panel tilt and the outhole** were measured the same way, because the table has no object for them.
- **Other switches and coils** use the table's objects, each confirmed by its numbered callout on Figure V.
- **The saucer, the left bumper and the flippers** use the table's points, confirmed by the kick-out hole and the bumper cut-out of the bare playfield and by the shafts on the underside.

## Legacy aliases

The record keeps the `pinmame.solenoid` alias of output 8 from the record it replaces; the numeric aliases are its own.
