# Fathom (Bally 1981)

Coverage: **author ready**. Every address, mechanism and playfield position is validated, and no conflict is open.

Bally game #1233, project date December 23, 1980, manufactured August 1981, IPDB 829, OPDB `GrPO3-M9Rpx`. Four players, 3,500 units, design by Ward Pemberton, art by Greg Freres. A three-ball game on the AS-2518-35 MPU with seven-digit displays, all six switch columns in use, a solenoid expander, an auxiliary lamp driver and the Squawk & Talk speech board. The retained table's playfield is 952 x 1974 units.

## Sources and how they are weighed

- **ROM behaviour** (pinned LibPinMAME at PinMAME `46e1a01a`, `evidence/runtime/by35/fathom-1981-harness.json`) decides public addresses and runtime semantics. Eight runs of `fathom` cover the solenoid and switch self tests, the flippers and the tilt, the lanes and bumpers, the six-target bank, the middle bank, multiball and a game played to its end. Option switches S20 and S21 were on, all others off.
- **The manual** (40 pages) decides printed names, options and rules. **The schematics** (12 pages) decide wiring: cabinet W-1186-13, playfield W-1192-30, back box W-1187-30, solenoid driver W-1183-34c, lamp driver W-1182-34c, auxiliary lamp driver W-1207-9 and solenoid expander W-1251b.
- **The retained table** ("Fathom vintage" 1.0 by vogliadicane) decides runtime bindings and gives the playfield frame, except where the last sections say otherwise.
- **A scan of a bare playfield and photographs of other boards** place what the table does not show, and settle the wiring of the bumper lamps.

## Layout

The six-target bank stands on the left side. Above it a lane with three star buttons and a spinner at its entrance runs up the left edge and turns right at the rear, past three blue in-line targets, to the top saucer. The three bumpers and the A-B-C lanes are in the upper middle, the three-target middle bank in front of them. On the right a lane runs up past three green in-line targets to the right saucer. The third flipper stands at the right edge in front of that lane, and the right center target faces the middle from the lane's left side.

Each side has two lanes at the bottom. **The outermost lane is the return lane**: it brings the ball back to the flipper. The inner one is the outlane.

## Solenoids: printed numbers are test order, not addresses

The manual numbers its loads 01-21. They are the order of the ROM's solenoid test, which pairs them with the public outputs. "R" means that the solenoid expander relay (public lamp 47) is energized at the same time.

| printed | load | public | connector (wire) |
| ---: | --- | ---: | --- |
| 01 | Knocker, in the cabinet | 6 | A3J2-5 (85) |
| 02 | Top saucer kicker | 13 | A3J5-13 (67) |
| 03 | Right saucer kicker | 14 | A3J5-14 (83) |
| 04 | Left thumper bumper | 8 | A3J5-10 (85) |
| 05 | Bottom thumper bumper | 9 | A3J5-12 (80) |
| 06 | Right thumper bumper | 10 | A3J5-11 (78) |
| 07 | Left slingshot | 11 | A3J5-9 (71) |
| 08 | Right slingshot | 12 | A3J5-15 (74) |
| 09 | 3 top (blue in-line) target reset | 1 | A3J2-4 (74) |
| 10 | 6 target reset | 2 | A3J2-9 (78) |
| 11 | 3 middle target reset | 3 | A3J2-10 (71) |
| 12 | Right (green) in-line target reset | 4 | A3J2-11 (91) |
| 13 | Outhole kicker | 7 | A3J1-5 (95) |
| 14 | 1st green in-line target | 1 R | as 09 |
| 15 | 2nd green in-line target | 2 R | as 10 |
| 16 | 3rd green in-line target | 3 R | as 11 |
| 17 | 1st blue in-line target | 13 R | as 02 |
| 18 | 2nd blue in-line target | 14 R | as 03 |
| 19 | 3rd blue in-line target | 15 | A3J5-8 (18) |
| 20 | Coin lockout door | 18 | A3J2-8 (36) |
| 21 | K1 relay (flipper enable) | 19 | on the A3 board |

Public 5 and 17 have no load. Public 20 is no coil: it is the strobe of the sixth switch column (41-48), which the ROM switches on a few seconds after power-up and leaves on. The ROM holds the coin lockout (18) energized and drops it for a moment at a serve and at a tilt. It holds K1 (19) from the start of a game to its end; a tilt drops it.

At every serve the ROM raises the four banks (1, 4, 3, 2), knocks all six in-line targets down again (13, 14, 15, 1, 2, 3, all with the relay) and fires 7. A tilt also knocks the in-line targets down.

## The solenoid expander

Five driver outputs have two coils each. A relay under the playfield chooses the coil, and public **lamp** 47 drives the relay:

| public solenoid | relay at rest (47 off) | relay energized (47 on) |
| --- | --- | --- |
| 1 | raises the blue in-line bank | knocks down the 1st green target |
| 2 | raises the six-target bank | knocks down the 2nd green target |
| 3 | raises the middle bank | knocks down the 3rd green target |
| 13 | kicks out the top saucer | knocks down the 1st blue target |
| 14 | kicks out the right saucer | knocks down the 2nd blue target |

The ROM raises 47 about 0.1 s before a pulse that is meant for the second coil. Three things to look out for:

- **Two pulses can merge.** PinMAME smooths lamps and solenoids over two frames. When all six targets had fallen and the last green ones also knocked down the 2nd green in-line target, solenoid 2 stayed on through both the knock-down and the reset of the six-target bank, while 47 went off in the middle. A table that only looks at the moment 2 comes on misses the reset. Check again when 47 changes while one of the five is on.
- **47 blinks in attract mode**, with no solenoid on, and can stay on into the first ball. Read it only together with a solenoid.
- **15 is not shared**, although the ROM raises 47 for it as well.

An ordinary bulb hangs beside the relay as the load of its driver. It is under the playfield and lights nothing the player sees.

## Switches

The printed switch numbers are public addresses: the ROM's switch test shows every number from 1 to 48 while that address is closed. 8, 41 and 45 have no switch. Every contact rests open.

- **1, 2 and 3 are the ball trough.** Three balls rest side by side: the right one on the outhole contact (1), where coil 7 kicks it to the shooter lane, the next on 2, the left one on 3. A game starts with all three closed. 3 has a second contact in parallel, just right of the outhole contact; no source says when it closes by itself, and a table does not need it.
- 4 and 5 are the saucers. 25 and 26 are the star buttons in front of them; they only score.
- **7 is a second contact on the right flipper button.** It moves the lit A-B-C letters. It does not drive the flipper.
- 9, 10 and 11 are Coin III (right), Coin I (left) and Coin II (middle).
- 15 carries three parallel tilt contacts: the plumb bob and the ball tilt in the cabinet, and a weighted blade under the front right of the playfield. 16 carries two slam switches, one on the coin door and one in the cabinet.
- 19 carries two rebound contacts, one behind the six-target bank and one in front of the right bumper. 20 carries the three star buttons of the left lane.
- 36 and 37, the slingshots, each carry two contacts, one near each end of the rubber.
- The flipper buttons' own contacts are not in the matrix. PinMAME reads them at 82 (right) and 84 (left). A right button in a recreation closes 7 and 82.

## Flippers

Three flippers, AQ-25-500/34-4500. The buttons reach the coils only through the contacts of K1, so the flippers work only while the ROM holds 19. The upper right flipper has no button and no output of its own: its coil hangs on the lower right flipper's line behind a normally open contact that the lower right flipper closes. PinMAME raises 45 and 46 for the right button and 47 and 48 for the left. Use 46 and 48, and move both right flippers from 46.

## Lamps

- **Lamp driver A5** drives public 1-15, 17-31, 33-47 and 49-63, each `16 * d + a + 1` for data line `d` and decoder address `a`. 47 is the expander relay.
- **Auxiliary lamp driver A9** drives public 65-71, 81-87, 97-103 and 113-119. Only seven of its outputs have a lamp. PinMAME shows 67, 83, 99 and 115 on from power-up without a change; they mean nothing.
- **Back box:** shoot again 11, ball in play 13, match 27, high score to date 29, game over 45, tilt 61.
- **Blue bonus:** 1K to 10K are 2, 18, 34, 50, 3, 19, 35, 51, 4, 20; 55K is 53. Multipliers 3X, 4X, 5X are 5, 21, 37.
- **Green bonus:** 1K to 10K are 6, 22, 38, 54, 7, 23, 39, 55, 8, 24; 55K is 57. Multipliers 3X, 4X, 5X are 9, 25, 41.
- **Lit bonus:** 36 (green) and 52 (blue), two arrows each, one at the middle bank and one at the right center target.
- **Lanes:** A 42, B 26, C 10. **Bumper caps:** left 44, bottom 28, right 12. **Return lanes:** left 49, right 1. **Outlane specials:** left 33, right 17. **A-B-C special** 58, **bonus special** 63.
- **Saucer arrows:** top 15, right 31. **Release lights:** 40 (lagoon, blue) and 56 (cave, green). **Playfield multiplier:** double 14, triple 30.
- **In sequence** 46, **extra ball** 62, **spinner** 60, **shoot again** insert 43, **credit indicator** 59 on the apron.
- **The chase:** 65, 81, 97, 113, 66, 82, 98 light one after the other. The first three are in the star buttons of the left lane, 113 is the leftmost socket at the rear edge, and 66, 82 and 98 have two sockets each: one further right at the rear edge and one at the right side of the left lane.

## General illumination

No PinMAME output switches it: a recreation keeps it on while the machine is on. The record has one device for each string, bound to the controller profile's own numbers instead of an output address: the playfield (1), the back box (2) and the coin door with three bulbs (4). They run on 5.9 VAC. The playfield string has 25 sockets, listed with their offsets in `reports/spatial/bally/fathom-1981.md`. The playfield sheet prints no count; the 25 come from the underside of a machine, where every socket belongs to a switched lamp or to this string. Two stand in the front slots of the slingshots beside the leaf contacts, and two light the star buttons in front of the saucers.

## Mechanisms and rules a recreation needs

- **Captive balls are trapped balls.** Nothing captive is built into the playfield. A ball that enters a saucer while its arrow (15 or 31) is lit stays there; the ROM raises the in-line bank behind it (1 or 4) and serves another ball (7). Both saucers can hold one.
- **In-line targets.** With no ball in its saucer a bank lies down, so its lane is open. With a ball in the saucer the bank stands, and the third target frees the ball: the ROM fires 13 or 14 with 47 off. The targets fall by a hit or by a coil. In the run each set of three blue targets of the six-target bank (B, D, F) took down the next blue in-line target, and A, C, E the next green one. The 1st lights 3X, the 2nd 4X and the release light, the 3rd 5X.
- **Multiball.** The first freed ball starts double playfield scores (14 blinks), the second triple (30 blinks).
- **Middle bank.** 1, 2, 3 in order (left to right) makes the extra ball light blink for 6 or 10 seconds (S8), and the right center target collects it. A target out of order puts 46 out until the bank is raised again.
- **Right center target** (17). It also lights the spinner for 5,000 and advances the lit bonus.
- **Lit bonus.** Every closure of a bumper, a slingshot, a rebound contact or the spinner moves the lit arrows between green (36) and blue (52). The middle bank and the right center target advance the lit one.
- **A-B-C.** A completed set lights in turn the left return lane, the right return lane, an outlane special and the A-B-C special; the fifth set scores it. The A, B and C lanes also light the left, bottom and right bumper.
- **Bonus.** The outhole pays both bonuses times their multipliers. The manual gives 55,000 as the amount that is kept, and up to 110,000 for both together.
- **Slingshots and bumpers.** The ROM fires each coil on its own switch: 37 fires 11, 36 fires 12, 40 fires 8, 39 fires 9, 38 fires 10.
- **Specials.** Self-test position 16 sets what a special awards: replay, extra ball or 50,000. The knocker (6) fired for the A-B-C special and three times for a new high score.
- **Tilt.** A tilt drops K1, lights TILT (61), knocks the in-line targets down and ends the ball. The bonus is lost.

## Option switches

S1-S32 are four blocks of eight on the MPU. The record gives what each one does. S31 on alone gives five balls, S32 on alone four, both off three and both on two.

The manual does not mention S14, S15 and S21, and the program does not use them. No instruction of the three ROM sets that reads their copy in RAM by its address keeps their bits, and whole games with the switches changed gave the same scores, coils and lamps, while games with S16 or S24 changed did not (`tools/fathom_option_switches.py`).

## Table defects

A recreation that starts from the retained table should correct these:

- Its solenoid callbacks 25, 26, 27, 37 and 38, for five of the six in-line target coils, never fire: a Bally MPU has no such addresses. The real ones are 1, 2 and 3 (green) and 13 and 14 (blue) with lamp 47 on. Its callbacks for 13 and 14 kick out the saucers without looking at 47.
- Lamps 12 and 28 are exchanged: 12 is the right bumper and 28 the bottom one.
- `L40` and `L56` stand at each other's inserts.
- `L11` stands at the shoot again insert, which is lamp 43; 11 is in the back box. The table has no light for 43.
- `Light66e` follows lamp 66 but stands at the socket of 113.
- `L59` stands beside the credit lamp's socket hole.

## Variants

Three drivers, one physical machine. `fathom` is the production set and the only one that was run. `fathoma` is a free-play set and `fathomb` a set with changed rules, both of 2004. The rules here are those of `fathom`; `fathomb` never tests option switch S24.

## Displays

Four seven-digit player displays (controller indices 0-3), a two-digit credit display (index 4) and a two-digit match and ball-in-play display (index 5).

## Spatial placement

Every playfield device has a validated position; `reports/spatial/bally/fathom-1981.md` lists the checks and offsets.

- **Inserts, star buttons, rollovers, drop targets, bumpers and saucers** use the table's objects. Each was compared with the same part on the scan of a bare playfield, measured without the table data.
- **The ball trough, slingshot, rebound and spinner contacts, the right center target, the flippers, the sockets at the rear edge and in the left lane, the credit lamp and the general illumination** were measured on the scan or a photograph, and each was confirmed on a second picture.
- **The panel tilt** hangs below the wood. Two photographs from different angles give its place.
- **Reset coils** are placed at the middle of the banks they raise.
