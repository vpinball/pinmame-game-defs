# Independence Day (Sega, 1996)

Coverage: **author ready**. Every I/O address, controller binding, polarity, wiring detail, mechanism, driver variant and
playfield position is reconciled with its sources. No conflict is open.

## Identity and evidence

Sega's Whitestar machine of July 1996, model 45, IPDB 3878, OPDB `G4doQ-MKNN9`, designed by Rob Hurtado, about 1,500 built. Manual and ROM also call it "ID4".

The four drivers of pinned PinMAME (`46e1a01a`) run on identical hardware: `id4` (2.02), `id4_201` (2.01) and their French versions `id4f` and `id4_201f`, which differ in the display ROM only.

- The Sega game manual (151 scanned pages with schematics) settles construction, wiring, parts and the factory location drawings.
- Nine harness runs of `id4` and one of each other driver settle runtime behavior. The ROM's own service tests name every coil, lamp and switch, and they agree with the manual's tables.
- One retained table without a named author supplies coordinates and corroborates the bindings, apart from the defects listed below. Its playfield picture is a redraw of the board that shows the routed holes.
- Pinned PinMAME settles the address topology. Photographs of a stripped playfield and of several machines confirm positions.

## Addresses a table author needs to know

- **Flippers.** Bind the left flipper to public 48, the lower right one to 46 and the upper right one to 14. 47 and 45 are drive states, not second coils.
- **Flipper buttons** are 84 (left), 82 (right) and 88 (upper right). The ROM drives the upper flipper from 88 alone, so set 82 and 88 together from the right button. VPinMAME's key for a staged upper button writes 81, which this ROM ignores.
- **End-of-stroke inputs** 83 and 81 are overwritten by PinMAME from the flipper outputs. Do not write them.
- **Public 15** is PinMAME's game-on state, not transistor Q15. All four drivers publish it.
- **Alien head.** Output 34 is a level: 1 opens the head, 0 closes it. Set switch 52 to 1 when the head is open. Ignore output 33, a spare line that pulses for about 0.5 s at each start, launch and head movement.
- **Optos.** 15 and 42 read 1 while a ball is in the beam.
- **Start state.** Four balls close 11, 12, 13 and 14; 15 is 0, the head is closed (52 at 0) and -3 (memory protect, coin door closed) is 1.
- **Trough.** Serve a ball in two steps: Q17 lets one from 14 to the up-kicker (15), then Q1 lifts it. Without switch changes the ROM repeats Q17 and searches with Q2 and Q1.
- **General illumination** is one relay at public 0, 9 for on and 0 for off. It switches 38 playfield sockets and two in the coin door.
- **No plunger.** The launch button (53, lamp 64) makes the ROM fire the auto launch Q2.
- **Flash lamps with several bulbs.** 6 has two bulbs at the lower left. 7 has one at the left side and one in the dome on the right ramp. 28 and 29 have one bulb each under the alien ship; 28 has another one and 29 two more among the bumpers.
- **Lamps 6 and 7** are ordinary matrix lamps beside 62, and 9 and 10 beside 65, each with its own address although three share one printed name.
- **Optional parts.** The coin meter (24), a European token dispenser (8) and the coin slots 2, 3 and 7.

## Ball paths and mechanisms

**Trough and launch.** The ball at the right end of the trough rests against a cam at 14. Q17 lets it through to opto 15, Q1 lifts it into the shooter lane (16), and Q2 strikes it up the right side into the top arch. Before the launch the display shows a
shooting game with a skill shot.

**Orbits and control gates.** One-way gates hang at both ends of the top arch. A ball from either side pushes the first one open, is stopped by the second one and falls through the top lanes 30-32 to the three bumpers. Q20 lifts the right gate for a ball from the
left, Q19 the left gate for a ball from the right. In the runs the ROM did this only when the loop was lit:

- After the left return lane (58), a ball at 40 energized Q19 within 0.1 s. The ball ran round over 39, 38 and 37: LOOP COMBO.
- After the right return lane (61), a ball at 37 energized Q20 within 0.1 s. The ball ran round over 38, 39 and 40.
- The light lasts a few seconds. Without it neither coil moved, and the display raised the value of the bumpers.
- During the F-18 hurry-up the left orbit scored the award, and Q20 followed about 2 s after 38.

**Mini-loop.** A short lane left of the alien head with switch 9. It passes a one-way gate without a switch and joins the top arch. 9 made the ROM energize Q20, so the ball runs down the right orbit.

**Left ramp.** It starts at the left at gate 18 and crosses along the rear to gate 19 at the right side. The left wire ramp brings the ball back to the left return lane (58).

**Right ramp.** It starts at the right at gate 22 and crosses along the rear to gate 23 at the left side. The right wire ramp brings the ball back to the right return lane (61). Each of these two ramps has another wire gate without a switch behind its exit gate.

**Center ramp.** It starts at gate 20 and curls to the right side. Behind gate 21 the ball falls through a hole in the ramp's floor to the board near the upper flipper.

**Alien head.** Two halves on two shafts, turned together by one servo motor through two spur gears. In the runs, with locks lit from the first ball:

- Closed, the head is a target. A hit breaks beam 42, and the ROM raises output 34 within 0.1 s.
- The next ball runs between the halves and falls through the front hole (46) or the rear one (43) into a metal trough, then through a plastic one over 41 to the super up-kicker (44).
- 34 falls about 0.1 s after 44 has closed, and the head closes. Q3 returns the ball about 4.3 s after 44. The game doesn't hold locked balls; it only counts them.
- At the third lock the head stays open. Q3 fires 11.8 s later, then the trough serves the other three balls, each launched by the ROM about 0.5 s after 16 has closed. Shots into the open head score the jackpots.
- The manual asks for halves that touch gently when closed and that stop 1/32 to 1/16 inch before the posts when open.

**Super up-kicker (44, Q3).** Two ways below the board end here: from the alien head over 41 and from the hole at the right side over 45. Q3 throws the ball onto a wire ramp that joins the right wire ramp, so it comes to the right return lane (61). In the runs
the ROM once fired Q3 again 2 s after the multiball kick, with nothing on 44.

**Alien ship.** A plastic ship on a fixed bracket of the mirrored back panel, with one #906 bulb each of flashers 28 and 29 under it. It doesn't move. Photographs of some machines show four lamps there; the two more are aftermarket.

**Flippers.** Left and right have a 22-1080 coil, the upper one a 23-900. The CPU applies 50v DC for 40 ms, then 1 ms every 12 ms. An end-of-stroke switch of the two lower ones repeats the 40 ms pulse if a ball pushes the bat back.

**Tilt.** The second closure of 56 tilted the game at the default setting: the general illumination went off, the flippers died and public 15 fell.

## Rules in short

From the manual's rules, the factory's instruction card and the runs:

- Alien Head Multiball: lock three balls in the head. The head scores jackpots, the right orbit raises them, both orbits score double jackpots, the three ramps triple ones, and the target left of the head (24) the super jackpot.
- Area 51: the left 3-bank lights Alien Scan, and another hit on the bank gives the award. When lit, the mini-loop starts a two-ball Area 51 Multiball.
- F-18 Hurry-Up: the center 3-bank starts it, each bumper hit raises its value, and the left orbit collects it.
- Loop combos: a lit return lane lights the opposite orbit. The combo jackpot is collected at the narrow target beside the mini-loop.
- Left and right ramp score 5, 10 and 20 million; both completed start Red Alert. Shots to the center ramp light the extra ball.
- The hole at the right spells V-I-R-U-S; then the right orbit destroys the ship.
- The ramp targets raise Attacker Millions, and the three top lanes advance the bonus multiplier.

## Small disagreements in the manual

- Switch 51 is the TOP TURBO BUMPER in the matrix grid and in the ROM's Switch Test, and the right one in the switch list, the coil chart, the lamp matrix and on the board.
- Lamp 57 prints a #44 bulb in the matrix, but its assembly has a wedge base socket with a #555. The definition follows the assembly.
- The bulb table lists 42 #555 bulbs. The lamp matrix has 40 and the eyes lamp makes 41. The page itself says that quantities may change during production.
- The coil location drawing prints 15 where coil 17 is fitted.
- The wiring page gives the left control gate's wire as VIO/BLU, chart and Single Coil Test as VIO-ORG.

## Defects of the retained table

- It names the unused switch 1 for the tilt, so nudging never reaches 56.
- The upper flipper moves with Q16 instead of Q14, and nothing sets 88.
- Lamps 57 (alien eyes) and 64 (launch button) are commented out.
- The flash lights of 6, 7 and 26-32 stand elsewhere than the machine's lamps, and lamps with several bulbs have one light.
- It plays a knocker sound for output 8, an optional token dispenser.

## Positions

Inserts, sockets and slots stand at the holes of the board picture where photographs of a bare playfield or the factory drawings agree with it; other parts at the centres of the table's objects where a drawing or a photograph puts them at the same place. The
spatial report lists every page, its controls and the check of each part.

- The under-trough switches 43 and 46 are measured on one drawing alone, the troughs on PDF 87. Switch 52 and the two lamps under the ship are carried from their assembly's own view and have no second source either.
- The alien eyes lamp stands above the board. Four photographs of one machine settle its place.
- Coils are placed where they act, not at their bodies: flipper coils at the bats' pivots, the auto launch at the shooter lane switch, the servo at the head. The control gates are placed at their coil brackets below the arch.
