# Eight Ball Deluxe (Bally 1981)

Coverage: **author ready**. Every address, mechanism and playfield position is validated, and no conflict is open.

Bally game #1220, project date September 15, 1980, manufactured April 1981, IPDB 762, OPDB `G5KXk-MLB9V`. Four players, 8,250 units, design by George Christian, art by Margaret Hudson. A one-ball game on the AS-2518-35 MPU with seven-digit displays, an auxiliary lamp driver, a solenoid expander and the Squawk & Talk speech board. The retained table's playfield is 952 x 1974 units.

The year is 1981. The retained table's file name says 1980, the year the project began. Bally built the game again in 1984 as Model 0B87, which is why a manual with a 1984 copyright circulates; this record uses the original manual of game #1220.

## Sources and how they are weighed

- **ROM behaviour** (pinned LibPinMAME at PinMAME `46e1a01a`, `evidence/runtime/by35/eight-ball-deluxe-1981-harness.json`) decides public addresses and runtime semantics. Six runs of `eballdlx` cover the solenoid and switch self tests, the flippers and the tilt, a game to the extra ball, a two-player game and a game played to its end. Option switches S20 and S21 were on, all others off.
- **The manual** (IPDB scan with schematics, 54 pages) decides printed names, options and what is fitted. **The schematic sheets** decide wiring: cabinet W-1186-9c, playfield W-1192-28c, back box W-1187-28c, solenoid driver W-1183-32c, lamp driver W-1182-32c, auxiliary lamp driver W-1207-6c and solenoid expander W-1251 b.
- **The retained table** (bord's version 1.0.1, `eballdlx`) decides runtime bindings and gives the playfield frame.
- **Photographs** of a bare playfield (the table's own playfield picture is a flat scan of one) and of three machines' wired undersides (Pinside) decide where the general illumination, the lane strobe lamps, the slingshot and rebound contacts and the panel tilt are.
- **Pinned PinMAME** (`src/wpc/by35games.c`, `by35.c`, `core.c`) decides controller topology: `GEN_BY35`, `dispBy7`, `FLIP_SW(FLIP_L)`, eight extra lamp columns, `SNDBRD_BY61`.

## One lamp output switches a relay: read this first

Public lamp **52** is not a playfield light. Its driver works the solenoid expander (and a hidden load lamp beside the board), a relay that moves the +43 V between two groups of coils. Three solenoid addresses therefore have two meanings:

| Public | 52 off (relay at rest) | 52 on (relay pulled in) |
| ---: | --- | --- |
| 8 | raise the seven-target bank | kick the ball out of the saucer |
| 9 | knock down target 1, 9 | serve the ball from the outhole |
| 10 | knock down target 2, 10 | raise the four in-line targets |

The ROM turns 52 on before it fires a coil of the second group and off again after it. A recreation has to read lamp 52 at the moment 8, 9 or 10 comes on; the retained script does exactly that. The playfield sheet draws the relay contact resting on the wrong wire (67). The expander's own sheet draws it on 91, and the solenoid test confirms that: numbers 08, 09 and 15 fire with 52 off.

## Solenoids: printed numbers are test order, not addresses

The manual numbers twenty loads 01-20, and Figure V prints those numbers in squares. They are the order of the ROM's solenoid test, which pairs them with the public outputs:

| printed | load | public | connector (wire) |
| ---: | --- | ---: | --- |
| 01 | Left slingshot | 4 | A3J2-11 (91) |
| 02 | Right slingshot | 5 | A3J2-12 (81) |
| 03 | Knocker, in the cabinet | 6 | A3J2-5 (85) |
| 04 | Left thumper bumper | 3 | A3J2-10 (71) |
| 05 | Right thumper bumper | 2 | A3J2-9 (78) |
| 06 | Bottom thumper bumper | 1 | A3J2-4 (74) |
| 07 | Single drop target reset | 7 | A3J1-5 (95) |
| 08 | Knock down target 1, 9 | 9, 52 off | A3J5-12 (80) |
| 09 | Knock down target 2, 10 | 10, 52 off | A3J5-11 (78) |
| 10 | Knock down target 3, 11 | 11 | A3J5-9 (71) |
| 11 | Knock down target 4, 12 | 12 | A3J5-15 (74) |
| 12 | Knock down target 5, 13 | 13 | A3J5-13 (67) |
| 13 | Knock down target 6, 14 | 14 | A3J5-14 (83) |
| 14 | Knock down target 7, 15 | 15 | A3J5-8 (18) |
| 15 | Raise the seven targets | 8, 52 off | A3J5-10 (85) |
| 16 | Raise the four in-line targets | 10, 52 on | A3J5-11 (78) |
| 17 | Saucer kicker | 8, 52 on | A3J5-10 (85) |
| 18 | Outhole kicker | 9, 52 on | A3J5-12 (80) |
| 19 | Coin lockout door | 18 | A3J2-8 (36) |
| 20 | K1 relay (flipper enable) | 19 | on the A3 board |

Public 17 and 20 have no load. The solenoid decoder's last output is open, so there is no public 16. The ROM holds the coin lockout (18) energized and drops it for a moment while it counts a bonus or starts a game. It holds K1 (19) from the start of a game to its end; a tilt drops it.

## Switches

The printed switch numbers are public addresses: the ROM's switch test shows every number from 1 to 40 while that address is closed. 41-48 do not exist on this game. Every contact is a leaf that rests open.

- 7 carries three parallel tilt contacts: the plumb bob, the ball tilt (roll cage) and a weighted blade stack under the front right of the playfield panel.
- 16 carries two slam switches, one on the coin door and one in the cabinet.
- 24 carries two rebound contacts behind the upper right plastic.
- 36 and 37, the slingshots, each carry two contacts, one near each end of the rubber.
- The coins are 10 = Coin I (left), 11 = Coin II (middle) and 9 = Coin III (right).
- The flipper buttons are not in the matrix. PinMAME reads them at 82 (right) and 84 (left).

## Flippers

Three flippers, AQ-25-500/34-4500. The buttons reach the coils only through the contacts of K1, so the flippers work only while the ROM holds 19. The upper left flipper has no button and no output of its own: its coil hangs on the lower left flipper's line behind a normally open contact that the lower left flipper closes. PinMAME raises 45 and 46 for the right button and 47 and 48 for the left. Use 46 and 48, and move both left flippers from 48; 45 and 47 repeat them and report no winding.

## Lamps

- **Lamp driver A5** drives public 1-15, 17-31, 33-47 and 49-63, each `16 * d + a + 1` for data line `d` and decoder address `a`. 52 is the relay above and 56 is not fitted.
- **Auxiliary lamp driver A9** drives public 65-71, 81-87, 97-103 and 113-119. 72, 88, 104 and 120 are open decoder outputs. The ROM parks the decoder on them, so PinMAME shows them on; they mean nothing.
- **Back box:** shoot again 11, ball in play 13, match 27, high score to date 29, game over 45, tilt 61, and the letters D 14, first E 30, L 46, U 62, X 15 and second E 31.
- **Pool table:** racks 1-7 are 1, 17, 33, 49, 2, 18, 34; rack 8 is 50; racks 9-15 are 3, 19, 35, 51, 4, 20, 36. The light before each target has the rack light's number plus 4.
- **Bonus:** 2X, 3X, 4X, 5X are 12, 28, 44, 60; 56,000 is 71, 112,000 is 87 and the 8-ball special 103. Both sheets print 60 as a second "4X BONUS". The insert reads 5X and the ROM lights it for the fourth in-line target.
- **Lanes:** A, B, C, D are 9, 25, 41, 57; the two 25,000 arrows 10 and 26; outlane specials 58 left and 42 right.
- **Left lane ladder:** 10,000 to 70,000, extra ball and special are 65, 81, 97, 113, 66 and 82 in the order in which the button lights them.
- **Right lane:** 20,000, 40,000, 60,000 and special are 67, 83, 99, 115. The driver sheet calls them saucer lights.
- **DELUXE:** playfield letters 68, 84, 100, 116, 69, 85; awards 50,000 (47) and special (63); bank shot 50,000 (98) and special (114); 8 ball 54.
- **Bumpers:** left 70, right 86, bottom 102.
- **Lane strobes:** 101, 117, 118 and 119, front to rear. Each output has two bulbs, one beside the left lane and one beside the right lane.
- **Shoot again:** 43 is the insert between the flippers, 11 the back box. They agree in play. In attract mode only 43 flashes.
- **Credit indicator:** 59, behind the credit window at the front left of the apron.

## General illumination

No PinMAME output switches it: a recreation keeps it on while the machine is on. The record has one device for each string, bound to the controller profile's own numbers instead of an output address: the playfield (1), the back box with 30 bulbs (2) and the coin door with three (4). They run on 5.9 VAC.

The playfield string has 24 sockets, all measured on photographs and listed with their offsets in `reports/spatial/bally/eight-ball-deluxe-1981.md`. The playfield sheet prints "(23)". Each of the 24 is a drilled hole in a bare playfield and has a part in it on a wired one; which one the sheet leaves out is not known. The parts list gives #44 bulbs. IPDB says this was Bally's first production game with wedge sockets and #555 bulbs; the two have the same voltage.

## Mechanisms and rules a recreation needs

- **Outhole.** One ball, no trough. It rests on switch 8 and coil 9 serves it to the shooter lane with 52 on. After the last ball of a game it stays in the outhole.
- **Seven-target bank** (17-23, rear to front). Players 1 and 3 shoot balls 1-7 with it, players 2 and 4 balls 9-15. A fallen target puts out its light and lights its rack light. Coil 8 raises all seven. **Coils 9-15 knock single targets down; they raise nothing.** The ROM uses them at a change of player, after it has raised the bank, to restore the targets the next player had already made, and to award a target for A-B-C-D. A recreation must drop the target and close its switch when the coil fires.
- **8 ball.** With all seven targets down, the light in front of the single drop target (54, printed "8 SAUCER") flashes. Knocking that target (33) down completes 8-ball: 54 goes out, rack light 50 comes on and the six DELUXE lights flash. The saucer alone does not do it, and the seven targets stay down.
- **DELUXE targets** (25-30, rear to front). Six fixed targets behind the seven drop targets, reached over fallen ones. They count once 8-ball is made, and each puts out its light. The last one raises the seven-target bank at once with S23 off, as in the run; with S23 on the manual keeps the bank down until the outhole. Completing DELUXE pays 50,000 or the special, in the order set by S6 and S24, and advances the back box letters (S22).
- **In-line bank** (1-4, front to rear). One behind the other, so the ball takes them in order for 5,000, 10,000, 15,000 and 20,000 with 2X to 5X. Coil 10 with 52 on raises them at the end of the ball. The fixed bank shot target (5) stands behind them.
- **Single drop target** (33). It stands in the right lane before the saucer. It scores the lit lane value, 500 without one, and lights the next. It stays down until the ball has left the saucer and rolled over lane A or B; then coil 7 raises it.
- **Saucer** (34). It does not make 8-ball. It scores the rack and the bonus, times the multiplier with S16 on. The ROM counts for some seconds before it kicks, so hold 34 closed until coil 8 comes on with 52 on.
- **Lanes.** A and B are the top lanes (12, 13), C the left and D the right return lane (14, 15). A and B made start the two 25,000 arrows. All four knock down one target, or two with S8 on, light the 20,000 of the right lane and set a bumper flashing for 3,000: the left first, then the right, then the bottom.
- **Left lane button** (35). It scores the lit value and lights the next one. S14 sets the order.
- **Outlanes** (32 left, 31 right). Once the right lane reaches its special, one of the two outlane specials is lit, and they alternate.
- **Slingshots and bumpers.** The ROM fires each coil on its own switch: 37 fires 4, 36 fires 5, 38 fires 3, 39 fires 2, 40 fires 1. They also answer in the switch test.
- **Tilt.** A tilt drops K1, lights TILT (61) and ends the ball.
- **Bonus of players 2 and 4.** The revision 15 ROM has a known fault there. `eballdld` is a set that only fixes it.

## Option switches

S1-S32 are four blocks of eight on the MPU. The record gives what each one does. S31 on alone gives five balls and both S31 and S32 off give three, as in the retained runs. The manual prints "SW. 14 OFF" for both settings of the left lane sequence. The first one, the liberal setting, must be ON: every other option prints ON there, and the recommended settings list it ON.

## Table defects

A recreation that starts from the retained table should correct these:

- The playfield shoot-again insert (`l11`, `l11b`) is bound to 11. It should follow 43; otherwise it stays dark in attract mode.
- `GI_12`, at the star rollover, stands where no photograph shows a socket.

## Variants

Six drivers, one physical machine, all declared with the same hardware in PinMAME: `eballdlx` (revision 15, the reference), `eballd14` (revision 14), `eballdla` (free play, 2004), `eballdlb` and `eballdlc` (modified rules, 2007) and `eballdld` (2019, the bonus fix). Only `eballdlx` was run. A comment in pinned `driver.c` says the 1982 Limited Edition used the same ROMs; that machine is not part of this record. Eight Ball (1977) and Eight Ball Champ (1985) are other games.

## Displays

Four seven-digit player displays (controller indices 0-3), a two-digit credit display (index 4) and a two-digit ball-in-play and match display (index 5).

## Spatial placement

Every playfield device has a validated position; `reports/spatial/bally/eight-ball-deluxe-1981.md` lists the checks and offsets.

- **Inserts, rollovers, targets, bumpers, saucer and outhole** use the table's objects. Each was compared with the same part on a scan of a bare playfield, measured without the table data.
- **Slingshot and rebound contacts, the panel tilt, the lane strobe sockets, the credit lamp and the general illumination** were measured on photographs, and each was confirmed on a second page.
- **Drop target coils** are placed at the targets they move. The two reset coils of the seven-target bank are placed under its ends, read on a photograph and good to about 0.04, because they hang below the wood.
