# The Lost World: Jurassic Park (Sega, 1997)

Coverage: **author ready**. Every I/O address, controller binding, polarity, wiring detail, mechanism, driver variant and
playfield position is reconciled with its sources. No conflict is open.

## Identity and evidence

Sega's Whitestar machine of June 1997, model 53, IPDB 4136, OPDB `G4kBL-MLndo`, designed by John Borg.

The two drivers of pinned PinMAME (`46e1a01a`) run on identical hardware: `jplstw22` (2.02) and `jplstw20` (2.00).

- The Sega game manual (146 scanned pages with schematics) settles construction, wiring, parts and the factory location drawings.
- Nine harness runs of `jplstw22` and one of `jplstw20` settle runtime behavior. The ROM's own service tests name every coil, lamp and switch, and they agree with the manual's tables.
- One retained table, Bigus' MOD 2.0 of Edizzle's table, supplies coordinates and corroborates the bindings, apart from the defects listed below.
- Pinned PinMAME settles the address topology. Photographs of a stripped playfield, of an underside and of several machines confirm positions.

## Addresses a table author needs to know

- **Flippers.** Bind the left flipper to public 48 and the right one to 46. 47 and 45 are drive states, not second coils.
- **Flipper buttons** are 84 (left) and 82 (right). The game has two flippers; 88 is not used.
- **End-of-stroke inputs** 83 and 81 are overwritten by PinMAME from the flipper outputs. Do not write them.
- **Public 15** is PinMAME's game-on state, not transistor Q15, and only `jplstw22` publishes it. With `jplstw20` it stays 0, so a table that waits for it has dead flippers.
- **Launch.** There is no plunger. Button 53 makes the ROM fire Q2; in play the same button fires the Multiball Smart Missile.
- **Magnets.** 5 is the orbit magnet at the rear, 14 the playfield magnet in front of the drop target, 7 the pickup magnet in the Snagger's arm.
- **Snagger motor.** 18 runs it and 19 is the reversing relay: 18 alone unfolds the arm, 18 with 19 folds it back.
- **Snagger optos.** 35 is 1 with the arm home, 36 with the arm flat on the board; both are 0 on the way.
- **Drop target.** 29 is 1 while the target is down. Q3 raises it, Q20 drops it.
- **Egg.** 21 pushes the baby T-Rex up against the hinged shell, 17 is the lamp in its head.
- **Shaker motor.** 6, in the cabinet.
- **Optos.** 15 reads 1 while a ball is in the beam, 35 and 36 while the motor's flag breaks theirs.
- **Start state.** Four balls close 12, 13, 14 and 15; the arm is home (35 at 1), the target is up (29 at 0) and -3 (memory protect, coin door closed) is 1.
- **General illumination** is one relay at public 0, 9 for on and 0 for off. It switches 35 playfield sockets and two lamps in the coin door.
- **Flash lamps with several bulbs.** 22, 27, 30 and 32 have two bulbs each, 23 has three.
- **Optional parts.** The coin meter (24), a European token dispenser (8) and the coin slots 2, 3 and 7.

## Ball paths and mechanisms

**Trough and launch.** The first ball rests in the beam of opto 15, the next three on the rollers 14, 13 and 12. Q1 lifts the first one into the shooter lane (16). The launch button fires Q2, which strikes it; while the ball stayed on 16 the ROM struck again 2.3 s later. In multiball the ROM launches by itself,
within a second after 16 has closed. The lane ends half-way up the right side at a one-way gate.

**Orbits and inner loop.** The orbit runs up the left side through spinner 33 and over 18, along the rear and down the right side over 19 and through spinner 34, or the other way. The inner loop is a second lane between the left orbit and the Humvee, with gate 37 over it and switch 17 at its rear end, where it joins
the orbit. The two top lanes 47 and 48 lead from the rear to the three bumpers, with target 9 among them.

**Humvee and Snagger.** A toy Humvee stands at the left with a folded arm on its hood and the single drop target in front of it. With a lit lock the runs, in which the harness moved ball, arm and target as the manual describes, showed this sequence:

1. The ball passes 18 or 19. The ROM pulses the orbit magnet Q5 for 0.6 s, which stops the ball at the rear, so that it rolls back down the inner loop.
2. It passes gate 37. About 0.85 s later the playfield magnet Q14 comes on and holds it in front of the target.
3. 3 s after that Q20 drops the target, and 0.7 s later Q18 starts the motor. 35 opens.
4. The arm lies down with its magnet over the ball and 36 closes. 0.1 to 0.2 s later Q7 takes the ball, Q14 lets go and Q19 reverses the motor.
5. 35 closes again. Within 0.3 s Q18, Q19 and Q7 go off and Q3 raises the target.
6. The ball drops through the truck into an under-trough, rolls to the scoop and closes 46. Q4 throws it out 1.4 s later.

The sequence runs from the switches, so a table has to close 36 and 35 from the arm's position. The motor turns at 9 RPM, half a turn for either way. Without a lit lock neither 18, 19 nor 37 moved a coil and the ball runs round. The third lock isn't snagged: with it lit, switch 17 started the multiball at once.

**Drop target.** Each hit closes 29 and lights the next of the five dinosaur lamps in the order 21, 17, 18, 19, 20; the ROM raised the target about 0.45 s later. Two were lit when the first ball started, so three hits lit the locks.

**Scoop and egg.** The scoop stands below the large white egg. For every ball in it the ROM pulsed Q21 and Q17 three times and then fired Q4, which took 2 to 9 s after a shot. The third shot hatched the egg: Q21 stayed on for more than a second, Q17 flashed and the scoop scored a countdown value.

**Ramps.** The left ramp starts at the middle of the board, passes gate 21, turns left at the rear, passes gate 22 and runs down the left side to a hole over the left return lane (58). The right ramp starts right of the egg, passes gate 23, turns left over the bumpers, passes gate 24, crosses over its own
mouth and runs down the right side to a hole over the right return lane (61). A shot counts when the two gates close one after the other.

**Flippers.** Both have a 22-1080 coil. The CPU applies 50v DC for 40 ms, then 1 ms every 12 ms. An end-of-stroke switch repeats the 40 ms pulse if a ball pushes the bat back.

**Tilt.** The second closure of 56 tilted the game at the default setting: the general illumination went off, the flippers died and public 15 fell.

**Coils without a switch.** In the runs the ROM once in a while fired 2, 4, 5, 9 to 13 and 21 one after another, with pulses of 20 in between, for example about 0.7 s after the first tilt warning. A target that 20 drops then is down until 3 raises it.

## Rules in short

From the manual's rules, the factory's instruction card and the runs:

- Multiball: the drop target lights the locks, a shot into either orbit locks a ball, the inner loop too, and the third lock starts it. Both ramps score a jackpot, then both orbits, then the inner loop the super jackpot.
- San Diego needs all five modes and starts at the scoop:
  - Site B: the targets 41-45, then any of them.
  - Raptor multiball: the targets 30-32 and 38-40, then any of them; the inner loop scores its jackpots.
  - Baby T-Rex: shots into the scoop until the egg hatches.
  - Mobile Lab multiball: the two return lanes and the two outlanes, T-R-E-X; the spinners add balls.
  - GPS: three letters on each ramp, then either ramp.
- L-O-S-T at the left spinner and W-O-R-L-D at the right one light the mystery award at the scoop.
- Both top lanes advance the bonus multiplier, and the flipper buttons move their lamp. The target among the bumpers raises the bumper value or adds time to Site B.

## Small disagreements in the sources

- The coil chart prints BRY-YEL for the wire of coil 4; the board's wiring page and the ROM have BRN-YEL.
- The theory page's text names the Snagger's two optos the other way round than its schematic and the adjustment page do: OP2 is home (35), OP1 is down (36).
- The shooter lane switch is 500-6096-00 in the switch list and 500-5498-01 on two assembly pages.
- The general illumination's circuits print 38 bulbs together. The drawings show 35 sockets on the board and two lamps in the coin door.
- The board's wiring page draws two bulbs for the flash lamps 23; chart, drawing and ROM say three.

## Defects of the retained table

- A kicker on the arm takes the ball from the playfield magnet, and a timer puts the ball into the scoop 4 s later.
- Target 45 is dead while the playfield magnet is on.
- It has a trigger for switch 20, which the machine doesn't use.
- Its gate for 37 and the lights of 26, 31, 6, 7 and the front dome of 27 stand away from the machine's parts.

## Positions

Inserts, sockets and slots stand at the holes of the board picture where the factory drawings or photographs of a stripped playfield agree with it; other parts at the centres of the table's objects where a drawing or a photograph puts them at the same place. The
spatial report lists every page, its controls and the check of each part.

- The Snagger's motor, its relay board and its two optos are measured on one drawing alone, the view of the underside on PDF 83.
- Gate 37 and the two spinners hang above the board. Photographs settle their places.
- The trough switches stand where the balls rest: one ball diameter apart along the trough.
- Coils are placed where they act, not at their bodies: flipper coils at the bats' pivots, the auto launch at the shooter lane switch.
