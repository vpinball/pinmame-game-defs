# Twister (Sega, 1996)

Coverage: **author ready**. Every I/O address, controller binding, polarity, wiring detail, mechanism, driver variant and
playfield position is reconciled with its sources. No conflict is open.

## Identity and evidence

Sega's Whitestar machine of April 1996, model 41, IPDB 3976, OPDB `GRwbv-MkPP0`, designed by John Borg.

The three drivers of pinned PinMAME (`46e1a01a`) run on identical hardware: `twst_405` (4.05), `twst_404` (4.04) and `twst_300` (3.00).

- The Sega game manual (148 scanned pages with schematics) settles construction, wiring, parts and the factory location drawings.
- Ten harness runs of `twst_405` and one of each other driver settle runtime behavior. The ROM's own service tests name every coil, lamp and switch, and they agree with the manual's tables.
- One retained table by 32assassin supplies coordinates and corroborates the bindings, apart from the defects listed below. Its playfield picture, a redraw by francisco666, shows the routed holes of the board.
- A player's rule sheet of October 1996 tells what the two magnets do in play.
- Pinned PinMAME settles the address topology. Photographs of a bare playfield and of several machines confirm positions.

## Addresses a table author needs to know

- **Flippers.** Bind the left flipper to public 48 and the right one to 46. 47 and 45 are drive states, not second coils.
- **Flipper buttons** are 84 (left) and 82 (right). The game has two flippers; 88 is not used.
- **End-of-stroke inputs** 83 and 81 are overwritten by PinMAME from the flipper outputs. Do not write them.
- **Public 15** is PinMAME's game-on state, not transistor Q15, and only `twst_405` publishes it. With the other two drivers it stays 0, so a table that waits for it has dead flippers.
- **Magnets.** 33 is the diverter magnet at the top of the orbit, 34 the magnet under the Magna Disc. Both are enables that stay at 1 for seconds.
- **Ball sense.** The magnet board has no contact: it feels a ball through the magnet's coil. Set 32 to 1 while a ball is over the diverter magnet and 25 to 1 while one is over the middle of the disc, whether the magnet is on or off.
- **Relays.** 6 runs the motor of the disc and 5 the fan on top of the backbox. The ROM gives short pulses, so let both run on for a while.
- **Drop target.** 9 is 1 while the target is down. Q3 raises it, Q4 drops it.
- **Lock row.** The balls fill 45, 41, 42, 43 and 44 in this order, 45 being the up-kicker. Any other order loses a lock.
- **Optos.** Only 15, which reads 1 while a ball is in the beam.
- **Start state.** Five balls close 10, 11, 12, 13 and 14; 15 is 0, the target is up (9 at 0) and -3 (memory protect, coin door closed) is 1.
- **Trough.** Serve a ball in two steps: Q17 lets one from 14 to the up-kicker (15), then Q1 lifts it. Without switch changes the ROM repeats Q17.
- **General illumination** is one relay at public 0, 9 for on and 0 for off. It switches 39 playfield sockets, two spot lamps at the right side and two lamps in the coin door.
- **Flash lamps with several bulbs.** 22, 25, 26, 27, 29 and 30 have two bulbs each, 28 has three.
- **Optional parts.** The coin meter (24), a European token dispenser (8) and the coin slots 2, 3 and 7.

## Ball paths and mechanisms

**Trough and launch.** The ball at the right end of the trough rests against a cam at 14. Q17 lets it through to opto 15 and Q1 lifts it into the shooter lane (16). The player pulls a plunger for the first ball. The lane ends half-way up the right side at a one-way gate, from where the ball
rolls across the board towards the disc. Q2 strikes the ball in the same lane: the ROM fires it by itself, about 0.4 s after 16 has closed, for a ball that it serves after a lock.

**Magna Disc.** A flat disc in the middle of the board, turned by a motor from below. It carries a rolling ball sideways. In the runs Q6 came on for 0.3 to 0.4 s with most scoring switches, and Q5 (fan) for about 0.8 s, 0.15 s later. The magnet stands still under the disc:

- It is on while the ball waits in the shooter lane. A plunged ball that stops on it before it closes a switch wins the skill shot; the first playfield switch turns the magnet off.
- At the start of canister multiball it comes on 1.5 s after the last lock. In the run it held until 1 s after the third ball had arrived, then let all go.
- The board's processor can also weaken the magnet slowly, so the disc carries the ball off to the right.

**Orbits and diverter magnet.** The orbit runs up the left side through spinner 20 and over 21, along the rear and down the right side over 23 and through spinner 22, or the other way. The diverter magnet sits at the rear, right of the top lanes. Off, it lets a ball run round. On, it grabs the
ball, which then falls through the top lanes 17-19 to the three bumpers. In a run 21 raised output 33 within 0.1 s for 2 s while the wind was lit. The rule sheet adds: also from the right orbit, and for every orbit shot during the super pops.

**Ball lock.** A single drop target stands in front of a hole at the left. A hit drops it (9), and the next ball falls through the hole into a trough below the board and rolls back to the super up-kicker. In the runs:

- After the first and the second lock the ROM raised the target with Q3 about 0.3 s after the ball had come to rest, and about 2 s later it served the next ball.
- The third lock started a three-ball multiball. The target stayed down.
- Q14 then threw the balls out, the first one 2.7 s after the lock, with a repeat about every 1.4 s.

**Super up-kicker and canister.** The up-kicker stands below the "Dorothy II" canister at the rear left. Its ball comes up inside the canister and runs over the VUK wire ramp to the middle of the disc. The lid holds the lamps 17 to 21 from left to right; the middle one is green.

**Ramp.** The only ramp, which manual and ROM call the right one, starts right of the middle at gate 24, below the sensor ball with a green and a red lamp (4, 5). It climbs the right side and spirals down over the bumpers to gate 40. The left return wire ramp leads from there to the left
slingshot and flipper. A shot counts when 24 and 40 close one after the other.

**Toys.** A truck stands on the ramp, and the fan blows from the top of the backbox. The truck doesn't move.

**Flippers.** The left one has a 22-900 coil, the right one the weaker 22-1080. The CPU applies 50v DC for 40 ms, then 1 ms every 12 ms. An end-of-stroke switch repeats the 40 ms pulse if a ball pushes the bat back.

**Tilt.** The second closure of 56 tilted the game at the default setting: the general illumination went off, the flippers died and public 15 fell.

## Rules in short

From the manual's rules, the factory's instruction card and the runs:

- Canister Multiball: three locked balls start the first one, four the second, five each later one. The ramp scores the jackpots; three of them light the super jackpot at the lock.
- Chase Multiball: five ramp shots start it. Switch hits then move a truck on the display towards the tornado, and each jackpot at the ramp adds a ball.
- Twister targets: T-W-I, S and T-E-R complete the word and start the next feature: debris at the left orbit, chase hurry-up at the ramp, damage at the right orbit or double scoring.
- Compass: the six targets 26-31 and the two return lanes. In the run all eight points lit the extra ball at the ramp.
- Wind: an orbit when lit scores by the ball's speed and adds a sensor ball (lamps 33-40). All of them start the cow awards.
- The three top lanes advance the bonus multiplier, and the right orbit lights the super pops.

## Small disagreements in the sources

- The switch location drawing labels the left spinner 21 (it is 20), swaps 60 and 62 at the right side and prints the lock numbers 41 to 44 in reverse. Grid, switch list and the ROM's Switch Test agree with each other, and the lock runs settle the order.
- The same drawing puts 25 and 32 at the magnet board. The balls are sensed at the magnets.
- PDF 97 says that the diverter magnet sits by the right outlane. Four drawings and the ROM's magnet test put it right of the top lanes.
- The coil chart prints BRN-VIO for the wire of coil 6; the board's wiring page and the ROM have BRN-BLU.
- The two flipper coils' wires behind their fuses are the other way round in the ROM's coil test.
- The ROM's coil test names the optional coin meter (24) NOT USED but fires it.

## Defects of the retained table

- It crosses the left and the right bumper: its left one pulses 51 and its right one 49.
- It crosses the right slingshot and the right outlane: the slingshot pulses 60 and the lane holds 62.
- While the disc spins it turns on a strong magnet of its own, which the machine doesn't have.
- The flash lights of 22, 23 and the rear one of 26 stand elsewhere than the machine's lamps.
- It plays a knocker sound for output 8, an optional token dispenser. For the fan (5) it plays only a sound.

## Positions

Inserts, sockets and slots stand at the holes of the board picture where photographs of a bare playfield or the factory drawings agree with it; other parts at the centres of the table's objects where a drawing or a photograph puts them at the same place. The
spatial report lists every page, its controls and the check of each part.

- The flash lamp on the ramp (26, second place) is measured on one drawing alone, the flash lamp map on PDF 9.
- The lamps in the sensor ball, the two spot lamps and the dome over the targets 30 and 31 stand above the board. Photographs settle their places.
- The lock switches 41 to 44 stand where the balls of the row rest: one ball diameter apart, counted from the up-kicker.
- Coils are placed where they act, not at their bodies: flipper coils at the bats' pivots, the auto launch at the shooter lane switch, the disc's relay at the disc.
