# Bad Cats

Coverage: **partial. The controller, wiring, mechanisms and rules of operation are documented and checked against the L-5 ROM. What stays open is where some parts stand: three flasher circuits and the JACKPOT lamp have no position yet, and the drop targets, ramp exits, domes and rear-panel lamps have positions that no photograph confirms.**

## Machine and firmware

Williams model 575 began production in November 1989. The two-flipper single-ball machine uses System 11B, two 16-character alphanumeric rows, a manual shooter, and a physical three-jet cluster. One machine record covers L-5, LA-2, LF-1 French, LG-4 German, and the three listed versions of idealjoker's Cat's Meow replacement firmware. Cat's Meow replaces U26/U27 on the original hardware. Its ball saver and selectable rules are ROM behavior. LA-2 and L-5 differ in the opto transitions that score at the Fish Bone-Us target. [IPDB machine 127](https://www.ipdb.org/machine.cgi?id=127) · [Cat's Meow author thread](https://pinside.com/pinball/forum/topic/the-cat-s-meow-a-new-home-rom-for-bad-cats)

## Controller routing

The 8×8 switch and lamp matrices are sequential and column-major. Bad Cats uses the full 64 positions in each inventory, one country jumper, four service inputs, the eight-position emulator flipper column, and 50 public solenoid slots. PinMAME applies no inversion mask. With any fitted matrix address at 1 the L-5 Switch Levels test prints its name, so every contact rests open and 1 means actuated, optos included. The one exception to think about is 44, described below.

Cabinet buttons 82 and 84 are copied to lane-change switches 57 and 58. Supply 82 and 84 from the host. The wired flippers operate directly from the buttons under game enable, with their own end-of-stroke circuits. Public 45/46 and 47/48 are synthetic state pairs. They are useful for animation and carry no winding timing. The CPU's A/C relay feedback is switch 2 and follows output 12.

The A/C relay multiplexes the first eight power outputs. Bank A is public 1–8 and bank C is 25–32. Both banks share the eight driver transistors. The unfitted outputs at 7, 8, and 22 pulse in the Coil Test under `NOT USED`. The left, right, and lower jets are 17, 19, and 21 and the slings 18 and 20. The game enable appears at 23.

Outputs 10 and 11 switch the general illumination through two C-11998-1 relay boards, 10 for the playfield and 11 for the backbox. The lights are on while the output is off. Both outputs turn on for a dark playfield, for example on a tilt or during a light show. Photographs show 26 sockets on yellow wires behind drilled holes of the playfield, and on one machine lit caps on the right and lower jet bumpers. Those are the 28 placements of output 10.

## Ball paths and devices

- **Drain and serve.** A ball falls to the runway under the apron and closes 10. The B-8039-2 kicker on output 1 lifts it into the manual shooter lane, where it closes 14. When the ROM serves a ball it also pulses 4 and 6, which lift both target banks.
- **Doghouse.** A ball in the Doghouse closes 22 and output 3 kicks it out. The left return lane can light the Doghouse. A shot into the lit Doghouse spins the Seafood Wheel, and the ball stays until the award is shown. The two spins of the scripted game held it for 16 and 11 seconds.
- **Fish Bone-Us.** The ball pushes the B-13016 linear target, whose arm passes an opto on 19. The first edge lit 25K in the scripted game and the second 50K, and the target then lights the garbage can. A ball in the garbage can closes 24, the ROM pays the lit value, and output 5 kicks the ball back toward the upper playfield. The old table replaces the one opto by four triggers.
- **Target banks.** Five Bird Cage targets report on 25–29 and lift together on 6. Three Milk Bottle targets report on 37–39 and lift on 4. A target holds its switch closed while it is down. The ROM lifts a bank about half a second after its last target falls and pulses again when the targets stay down.
- **Ramps.** Each ramp has a gate in its entrance whose wire works a microswitch below the board, 23 for the left Tiger ramp and 16 for the center Goldfish ramp, and a rollover at its end, 41 and 43. The wire ramp leads from the rear over the Seafood Wheel to the left return lane.
- **Slingshots and rubbers.** Each slingshot has two leaf switches on one address, one at either end of the rubber, with the kick arm between them. Switches 33, 34 and 40 are single leaf switches behind rubbers of the upper playfield. The T–O–Y lanes are 11–13.

## Seafood Wheel and backbox animation

The Seafood Wheel is a circular disc in the playfield with eight labelled awards. One stepper with 200 steps a turn moves it. Brown-grey from 16 feeds D-12046 J1-4 Input A and brown-violet from 15 feeds J1-5 Input B, and the order of the two phases gives the direction. The board schematic lists two compatible motor part variants and their different winding wire colors.

A flag on the wheel interrupts the opto of switch 44 once a turn. The contact is open while the beam is interrupted, and the Wheel Test shows H. The ROM restarts its step count at the moment 44 goes from 0 to 1. A recreation therefore needs one closing edge a turn at the wheel's zero. How long the flag stays in the beam does not matter to the count. The retained table closes 44 for steps 0–99 of 200, which gives that edge. Without it the count runs to 256 and the test reports an error. In Auto-Up the test spins, waits about two seconds, and repeats. In Manual-Down, Advance spins to the next counterclockwise position and Credit steps an idle wheel.

Backbox motors 9 and 13 are separate 14-7954 units for the cat and the woman. In play they run together for a moment after some awards and when the ball goes down an outlane. Test 09 runs them one at a time. They have no position feedback in the public switch matrix.

## Lamps

The factory's location list identifies lamp 31 as DOGHOUSE. The matrix calls it Seafood Arrow 1 and its neighbour 32 Seafood Arrow 2, while the location list leaves 32 blank. Photographs of two machines settle it: every socket with matrix wires belongs to another lamp, and the wires to the Doghouse carry the stripes of 31 only. Lamp 32 is recorded as unused. The ROM still drives it, but only together or in alternation with 31. Lamp 55 is the backbox Barbecue lamp, supported by the location list and the Single Lamps test.

Lamps 9–13 show the Tiger ramp's values and stand behind the windows of the upright panel at the rear edge, with lamps 17–19 behind the T, O and Y arrows on its right side.

## Positions

The retained table lays a flat picture of the bare playfield over its whole playfield. Holes, slots, windows and inserts on that picture were compared with photographs of the bare original boards of two machines and of the wired undersides of two machines. One of those is a replacement playfield with the factory's harness, sockets and switches moved over, the other is original. That confirms the inserts, rollovers, rubber switches, slingshots, jets, wheel, eject holes, banks and most sockets of the general illumination within 0.02. The [placement method](../../evidence/excerpts/williams.bad-cats.1989/placement-method.md) and the [spatial audit](../../reports/spatial/williams/bad-cats-1989.md) give the figures.

Open positions:

- Flasher circuits 29, 30 and 32 and the JACKPOT lamp 20 have none. The three bulbs of 30 stand near the Seafood Wheel.
- The domes of 26, 27, 28 and 31 and the Doghouse lamp 31 keep the table's places.
- The eight drop targets keep the table's places. The undersides show the banks only through their raised frames.
- The ramp exits 41 and 43 keep the table's places.
- The eight rear-panel lamps come out alike on two machines, but each photograph is fitted by the panel's corners alone.
- Six sockets of the general illumination were seen on one machine only or behind wires.

Two sharp photographs of one machine from different sides, with the ramps on and a dozen board features in view, would settle the raised parts.
