# Flash Gordon (Bally 1981)

Coverage: **author ready**. Every address, mechanism and playfield position is validated, and no conflict is open.

Bally game #1215, project date May 13, 1980, manufactured February 1981, IPDB 874, OPDB `G5728-MDbjD`. Four players, 10,000 units, design by Claude Fernandez, art by Kevin O'Connor. Bally's first split-level playfield. A one-ball game on the AS-2518-35 MPU with seven-digit displays, an auxiliary lamp driver, a back box strobe and the Squawk & Talk speech board. The retained table's playfield is 952.9412 x 1976.471 units.

The year is 1981, the year of manufacture that IPDB and pinned PinMAME both give. The record's name keeps 1980, the year of the manual's copyright line, because published names do not change.

## Sources and how they are weighed

- **ROM behaviour** (pinned LibPinMAME at PinMAME `46e1a01a`, `evidence/runtime/by35/flash-gordon-1980-harness.json`) decides public addresses and runtime semantics. Seven runs of `flashgdn` cover the solenoid and switch self tests, the flippers and the tilt, the upper level, the lower level, the outlane specials and a game played to its end. Option switches S20 and S21 were on, all others off.
- **The manual** (Internet Archive scan with schematics, 63 pages) decides printed names, options and what is fitted. **The schematic sheets** decide wiring: cabinet W-1186-10, playfield W-1192-26, back box W-1187-26C, solenoid driver W-1183-30, lamp driver W-1182-30 and auxiliary lamp driver W-1207-5C. The sheets number the pins of plug A2J1 differently for the same wires. The record uses the cabinet sheet's numbers, which the power supply schematic confirms.
- **The retained table** (version 2.0 by rothbauerw and bord, `flashgdn`) decides runtime bindings and gives the playfield frame.
- **A flat scan of a bare playfield**, which an older table of rothbauerw carries, and **photographs** of three machines (Pinside) decide where the parts are that the table does not show, and which insert belongs to which circuit.

## The two levels

The upper level is the rear third of the playfield. Two ramps lead up to it, one on each side, with a spinner at the foot of each. The left ramp ends in a curved lane at the top left with two star rollover buttons, the right ramp passes two more. The upper level holds the three-target bank, the top bumper, the top target, the single drop target and, at its front edge, the two-way saucer. A curved lane at the top right, with three star buttons, brings the plunged ball up. The lower level holds the four-target bank on the left, the two side targets and the in-line bank on the right, two bumpers, the slingshots and the two lower flippers. The third flipper stands at the right between the levels.

## Solenoids: printed numbers are test order, not addresses

The manual numbers sixteen loads 01-16, and Figure V prints those numbers in squares. They are the order of the ROM's solenoid test, which pairs them with the public outputs:

| printed | load | public | connector (wire) |
| ---: | --- | ---: | --- |
| 01 | Outhole kicker | 7 | A3J1-5 (95) |
| 02 | Knocker, in the cabinet | 6 | A3J2-5 (85) |
| 03 | Saucer kick down | 4 | A3J2-11 (80) |
| 04 | Saucer kick up | 8 | A3J5-10 (85) |
| 05 | Single drop target reset | 9 | A3J5-12 (80) |
| 06 | Four-target bank reset | 1 | A3J1-3 (67) |
| 07 | Three-target bank reset | 2 | A3J1-2 (18) |
| 08 | In-line bank reset | 3 | A3J2-10 (81) |
| 09 | Left thumper bumper | 10 | A3J5-11 (78) |
| 10 | Right thumper bumper | 11 | A3J5-9 (71) |
| 11 | Single drop target pull down | 12 | A3J5-15 (74) |
| 12 | Top thumper bumper | 13 | A3J5-13 (67) |
| 13 | Left slingshot | 14 | A3J5-14 (83) |
| 14 | Right slingshot | 15 | A3J5-8 (18) |
| 15 | Coin lockout door | 18 | A3J2-8 (36) |
| 16 | K1 relay (flipper enable) | 19 | on the A3 board |

Public 5, 17 and 20 have no load. The solenoid decoder's last output is open, so there is no public 16. The ROM holds the coin lockout (18) energized and drops it for a moment while it serves a ball or counts a bonus. It holds K1 (19) from the start of a game to its end; a tilt drops it.

At every serve the ROM fires 2, 1, 3 and 12, which raises the three banks and lowers the single target, and then 7.

## Switches

The printed switch numbers are public addresses: the ROM's switch test shows every number from 1 to 40 while that address is closed. 38 has no switch and 41-48 do not exist on this game. Every contact is a leaf that rests open.

- 1 carries four star buttons, two at the top of the right ramp and two at the top left. 2 carries the three star buttons of the curved lane at the top right.
- 5 carries two contacts, one behind the three-target bank and one behind the four-target bank. 29 carries two rebound contacts, one on each level.
- 7 carries three parallel tilt contacts: the plumb bob, the ball tilt (roll cage) and a weighted blade stack under the front right of the playfield panel.
- 16 carries two slam switches, one on the coin door and one in the cabinet.
- 35 and 36, the slingshots, each carry two contacts, one near each end of the rubber.
- **12 is the lower (front) side target and 15 the upper (rear) one.** The playfield sheet prints them the other way round. The self-test table, Figure V, the wires on a machine's underside and the lamps the ROM lights all agree against it.
- The coins are 10 = Coin I (left), 11 = Coin II (middle) and 9 = Coin III (right).
- The flipper buttons are not in the matrix. PinMAME reads them at 82 (right) and 84 (left).

## Flippers

Three flippers, AQ-25-500/34-4500. The buttons reach the coils only through the contacts of K1, so the flippers work only while the ROM holds 19. The upper right flipper has no button and no output of its own: its coil hangs on the lower right flipper's line behind a normally open contact that the lower right flipper closes. PinMAME raises 45 and 46 for the right button and 47 and 48 for the left. Use 46 and 48, and move both right flippers from 46; 45 and 47 repeat them and report no winding.

## Lamps

- **Lamp driver A5** drives public 1-15, 17-31, 33-47 and 49-63, each `16 * d + a + 1` for data line `d` and decoder address `a`.
- **Auxiliary lamp driver A9** drives public 65-71, 81-87, 97-103 and 113-119. Eleven of its outputs have no wire: 70, 71, 86, 87, 100, 102, 103, 114, 115, 118 and 119. PinMAME still shows some of them on, 70 all the time; they mean nothing.
- **Back box:** shoot again 11, ball in play 13, match 27, high score to date 29, game over 45, tilt 61, the FLASH GORDON letters 66, 82, 98, 67, 83, 99 with two bulbs each, and the strobe 116.
- **Upper level (mini) bonus:** 1,000 to 10,000 are 1, 17, 33, 49, 2, 18, 34, 50, 3, 19; 50,000 is 38.
- **Lower level (super) bonus:** 1,000 to 10,000 are 4, 20, 36, 52, 5, 21, 37, 53, 6, 22; 100,000 is 54.
- **Multipliers:** 2X, 3X, 4X, 5X are 7, 23, 39, 55. 56 is the 4X insert at the upper level bank, 60 the 5X insert at the left bank.
- **Upper level bank arrows:** 8, 24, 40, rear to front. Top bumper 14. Top target: collect bonus 62, special 63.
- **Colours:** left bank A orange 9, B yellow 25, C blue 41, D white 57. Lower side target orange 10, right feed lane yellow 26, left feed lane blue 42, upper side target white 58.
- **Saucer:** 10K 12, 20K 28, 30K 46, extra ball 44, arrows 2X 117 and 3X 101. **Clocks:** 2X 85, 3X 69.
- **Spinners** left 51, right 35. **Outlane specials** left 31, right 15. **In-line back target** extra ball 30.
- **Star buttons:** right ramp 47 front and 65 rear; curved lane 113, 97, 81 from front to rear. The two at the top left have no switched lamp: they are on the general illumination.
- **Face of Ming:** 68 and 84, two bulbs each. 68 is the front pair and 84 the rear pair.
- **Shoot again:** 43 is the insert between the flippers, 11 the back box. Both come on with an extra ball.
- **Credit indicator:** 59, behind the credit window at the front left of the apron.

## General illumination

No PinMAME output switches it: a recreation keeps it on while the machine is on. The record has one device for each string, bound to the controller profile's own numbers instead of an output address: the playfield (1), the back box (2) and the coin door with three bulbs (4). They run on 5.9 VAC. The back box sheet leaves its count blank.

The playfield string has 34 sockets, listed with their offsets in `reports/spatial/bally/flash-gordon-1980.md`. The playfield sheet prints no count; the 34 come from the undersides of two machines, where every socket belongs to a switched lamp or to this string. Some are easy to miss: four stand in the slingshots' outer slots beside the leaf contacts, two light the star buttons at the top left, and two are the caps of the left and right bumpers.

## Mechanisms and rules a recreation needs

- **Outhole.** One ball, no trough. It rests on switch 8 and coil 7 serves it. After the last ball of a game it stays in the outhole. In the runs a ball that had touched no other playfield switch did not count: the ROM served it again.
- **Single drop target** (3). The only target the ROM can lower. Coil 12 lowers it at a serve and when the ball passes the shooter lane rollover (4); coil 9 raises it when the ball rolls over a button of the curved lane (2). Hitting it advances the upper level bonus by two steps and lights the shooter lane: the five button lamps blink, and a ball that then rolls into the shooter lane collects the lower level bonus.
- **Upper level bank** (21-23). Coil 2 raises it after the third target. The first completed bank makes the top bumper worth 5,000, the second lets the top target collect the upper level bonus, the third puts the special on it. The arrows 8, 24, 40 blink one after the other; a target hit while its arrow is on keeps it lit, and all three light the 50,000 and the saucer's 2X arrow.
- **Left bank** (17-20). Coil 1 raises it after the fourth target. The five completed banks light in turn the left spinner with the saucer's 10K, the right spinner with 20K, 30K, the saucer's extra ball, and both outlane specials. The manual writes 10K, 30K and 60K for the saucer: those are the sums, because the three lights stay on together.
- **100,000.** A left target hit while its colour is on keeps the colour lit. The two side targets and the two feed lanes carry the same four colours. All eight light the 100,000 and the saucer's 3X arrow.
- **In-line bank** (25-27). One behind the other, so the ball takes them in order. The second lights 2X, the third 3X and the extra ball at the fixed target behind them (28). Coil 3 raises them only at the next serve.
- **Saucer** (30). Two coils: 4 kicks down to the left side of the left bumper, 8 kicks up across the upper level towards the single drop target. In the run three visits were answered by 4, 8 and 4. Hold the switch closed until one of them fires. A lit arrow doubles or triples all playfield values for 15 seconds, and both together make them five times.
- **Bonus.** The outhole pays both bonuses times the multiplier. The manual has the star buttons (1) advance the upper level bonus only after the three-target bank has been completed; the production ROM counted each closure before that too.
- **Specials.** The knocker (6) fired for the top target special and for an outlane special. An outlane special puts out both outlane lights.
- **Slingshots and bumpers.** The ROM fires each coil on its own switch: 36 fires 14, 35 fires 15, 37 fires 13, 39 fires 11, 40 fires 10.
- **Tilt.** A tilt drops K1, lights TILT (61) and ends the ball. The bonus is lost.
- **Back box strobe.** Lamp output 116 fires the flash tube of module A13. IPDB says it was removed during production.

## Option switches

S1-S32 are four blocks of eight on the MPU. The record gives what each one does. S31 on alone gives five balls and both S31 and S32 off give three, as in the retained runs. Self-test positions 16 and 17 set what the specials and extra balls and what the score levels award: replay, extra ball, points or nothing.

## Table defects

A recreation that starts from the retained table should correct these:

- `L10` and `L58` stand at each other's inserts beside the right side targets, and the switch objects `sw12` and `sw15` carry each other's numbers.
- `L15` and `L31` stand at each other's outlane inserts.
- All four `MING` lights follow 68. The rear two belong to 84.
- `L100a` and `L100b`, the two star buttons at the top left, follow 100, which no Flash Gordon lights in play. They belong to the general illumination.
- The upper right flipper waits for a callback of its own; it should move with 46.

## Variants

Eight drivers, one physical machine. `flashgdn` is the production set and the only one that was run; `flashgdf` is the French one, `flashgda` and `flashgfa` are later free-play sets of the two. `flashgdv`, `flashgva`, `flashgvf` and `flashgvffp` are the same four games for the early sound boards, the Vocalizer (AS-2518-57) and Sounds Plus (AS-2518-56), and differ in nothing else. All eight share the game ROM.

Pinned PinMAME also has `flashgdp` and `flashgp2`. They run on a 6801-family prototype board instead of the AS-2518-35 and belong to their own record, `bally.flash-gordon-prototype.1981`.

## Displays

Four seven-digit player displays (controller indices 0-3), a two-digit credit display (index 4) and a two-digit ball-in-play and match display (index 5).

## Spatial placement

Every playfield device has a validated position; `reports/spatial/bally/flash-gordon-1980.md` lists the checks and offsets.

- **Inserts, star buttons, rollovers, targets, spinners, bumpers, saucer and outhole** use the table's objects. Each was compared with the same part on the scan of a bare playfield, measured without the table data.
- **Slingshot, rebound and bank contacts, the panel tilt, the flippers, Ming's four sockets, the credit lamp and the general illumination** were measured on the scan or a photograph, and each was confirmed on a second picture.
- **Reset coils** are placed at the middle of the banks they raise.
