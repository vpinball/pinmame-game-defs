# Hurricane (Williams, 1991)

Williams model 50012, August 1991, WPC with a dot matrix display, IPDB 1257. Three balls, two flippers, four players. Three
firmware versions run on the same machine: L-2, the LED version D-2 and an unofficial L-2 patch with a ball saver. Every address
is named, every mechanism described and every playfield device placed.

## PinMAME's hardware name

PinMAME lists the game as WPC Fliptronic. The machine has **no Fliptronic board**. The cabinet buttons switch the flipper
coils themselves, over a relay on the driver board. For a recreation:

- Write the buttons to 112 (right) and 114 (left). PinMAME copies them into the matrix at 11 and 12.
- A flipper works while **solenoid 31 is on and its button is pressed**. The states 45 to 48 follow the buttons at all times,
  also in attract mode and after a tilt, so do not drive flippers from them alone.

## Polarity

Only switch 31, the light barrier before the Ferris wheels, is inverted. Publicly 0 is the clear beam and 1 a ball. The drop
targets 33 to 35 are optos too, but PinMAME does not invert them: 1 is a target that is down.

At power-on 16, 17, 18 (balls in the trough), 22 (coin door closed) and 24 (always closed) are 1.

## How the ball moves

- **Trough.** A drained ball closes 15. Solenoid 9 kicks it into the trough, where three balls rest on 16, 17 and 18. Solenoid 10
  lifts the ball at 16 into the shooter lane, 28. The plunger is manual.
- **Hurricane ramp.** From the right side, 61 at the entrance, up to the right rear corner, across the rear to 62 at the left. Then
  down the left side, over the flippers to the right side, back up there, and across on a wire ramp to the left return lane, 37.
- **Plunge.** The shooter lane joins this ramp above 61. A full plunge closes 62 alone. A weak one rolls back down through 61.
- **Comet ramp.** From the middle, 63 at the entrance, over the jet bumpers to 64, then a wire ramp to the
  right return lane, 26.
- **Ferris wheels.** A ball crosses 31 and rolls into the first wheel. Its slot lifts the ball over the top, a short ramp takes it to
  the second wheel, and that one drops it on the Hurricane ramp after 62. Solenoid 6 runs one motor for both wheels, from the
  first serve to the end of the game. There is no position switch.
- **Juggler.** A ball lies in the left hole on 56. Solenoid 4 throws it in an arc into the right hole, 57. Solenoid 5 kicks it
  out to the jet bumpers.
- **Backbox.** Solenoid 1 turns a printed disc. It has no position switch.

## Multiball, in the ROM's order

1. The three drop targets light the lock lamps 51 and 52.
2. The first ball on 56 is passed to 57 by solenoid 4 and stays there. Solenoid 10 serves the second ball.
3. With the bank down again, the second ball stays on 56. Solenoid 10 serves the third.
4. The first playfield switch that the third ball closes lets them go: 5 throws out the first ball, 4 passes the second one
   across, and 5 throws that out too.

Solenoid 2 raises the drop targets. The ROM repeats it until 33, 34 and 35 are back at 0.

## Rules a recreation meets

- Shots to the clown's parts: left cheek, the left 3-bank; right cheek, the four right targets; left eye, the Ferris wheels;
  right eye, the Hurricane ramp when lit; nose, Dunk the Dummy; mouth, the 300K Comet shot. All six light the Hurricane ramp for
  Clown Time.
- PALACE lights the juggler for the jackpot. The four right targets light it for a mystery award.
- In multiball the Hurricane ramp scores 1, 2 and 5 Million, with the digits on the sign, and two or three balls on the
  Ferris wheels score 1 and 2 Million.
- The jet bumpers raise the Ferris wheel bonus.
- The third closure of the plumb bob tilts. All general illumination goes dark.

## Lamps and flashers

- **65 to 67 are not fitted.** The matrix prints the three jet bumpers; an amendment to the manual and the ROM's own test say
  not used, and no wire leads to the bumpers. The ROM still blinks the addresses in play. Ignore them.
- **48 is 5 Million**, not 3 Million as the matrix prints.
- **46 to 48** are the lit digits 1, 2 and 5 on the front of the HURRICANE sign.
- **81 to 84** are red lamps in the rear wall of the juggler box, from left to right.
- **85** is two bulbs at the flipper lanes. The manual's drawing prints the number at the flasher holes beside them.
- The flash circuits 17 to 23 and 26 to 28 also have a bulb in the backbox, 24 and 25 one in the hood.
- **28** has two playfield sockets on the machines, although the table prints one bulb.

## General illumination

Five strings. 0, 1 and 3 light the backbox. Public 2 (yellow) lights the left side and the center of the playfield with 18
bulbs, public 4 (violet) the right side and the rear with 19, and the coin door. All jumpers between the sockets are plain
yellow; the thick feed wires on two machines tell the two strings apart. The retained table splits them into a lower and an
upper half, which is a simplification.

The manual and the ROM's T.6 screens agree on the wires, pins and triacs of every string but not on the fuses.

## The retained table

The Hurricane table by Herweh, version 1.0.1, binds the addresses as the manual and the ROM have them. Four things differ
from the machine: it lights the jet bumpers from 65 to 67, it puts the switches 62 and 64 elsewhere on their ramps, it
uses the flasher holes for lamp 85, and it splits the illumination as described above. It has no backbox disc.

## Positions

The spatial report lists them. The holes, slots and inserts were read on two boards. The parts above the playfield come from
photographs of five machines and the manual's drawings. Two reads of trough wires on one underside were doubtful and are not used;
another underside and the drawing confirm the trough.
