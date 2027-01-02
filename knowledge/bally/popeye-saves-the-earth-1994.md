# Popeye Saves the Earth (Bally, 1994)

Bally model 50022, February 1994, built by Midway, WPC-DCS with a dot matrix display, IPDB 1851. A wide machine with six balls, four flippers and a
small upper playfield, for four players. PinMAME has six firmware versions: LX-5, LX-4, LA-4, the prototypes PA-3 and PA-4 and an LED version of LX-5.
All run on the same machine.

**Coverage: partial.** Every address is named and wired, and every mechanism is described. One thing is missing: the places of the nine illumination
sockets of the upper playfield, public string 4. They stand below white covers. The factory drawings leave them out, the retained table only has
lights for their glow, and the photographs show them hidden or hanging loose from a stripped board. A photograph of the upper playfield with the
covers A-17648 and A-17649 taken off, or of the covers from below, would settle it.

## Polarity

PinMAME inverts the 20 light barriers 31 to 37, 46 to 48, 51 to 57 and 81 to 83. Public 1 is a ball in the beam. All other switches are 1 when closed.
At power-on 22 (coin door closed), 24 (always closed) and the six balls in the trough, 51 to 56, are 1.

## The skill wheel

A plate with eight holes at the right, turned by motor 17. The ball comes from the launch button or from the upper playfield's exit, 81, rides in a
hole and drops out past 37. The ROM then reads the code and stops the motor. PinMAME does not turn the wheel. The recreation has to write 46, 47 and
48 while 17 is on.

| 46 | 47 | 48 | Award, clockwise on the label |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 10 Million |
| 0 | 1 | 0 | Lite Lock |
| 0 | 0 | 1 | Spinach Can |
| 0 | 1 | 1 | Oyl |
| 1 | 0 | 0 | Spot Animal |
| 1 | 1 | 0 | 2 Million |
| 1 | 0 | 1 | Spot Item |
| 1 | 1 | 1 | 100,000 |

The eight codes and their awards are from eight games with each code set by hand. The manual says to push the right flipper button to release the ball
into the wheel. No output answered that button in the runs, apart from the flipper itself.

## How the ball moves

- **Trough and launch.** Solenoid 5 serves the ball, and with it 17 and 31 go on. The launch button 23 fires 3. There is no plunger.
- **Loops.** 25 stands at the left end, 33 at the right. The ROM opens the gate on the far side, 15 after 25 and 14 after 33, until the ball has
  passed it.
- **Centre ramp.** Up past 34 at the left, round the rear, past 35 at the right and down a wire ramp to the right flipper lane, 78.
- **Left popper and animals.** Solenoid 2 throws the ball at 31 onto the animal ramp. While it rolls down, the left flipper button, 114, also fires 4,
  and the kicker beside the ball knocks it into a pen: 68 rhino, 67 panda, 66 leopard, 65 eagle, 64 dolphin, from the rear. A loop then rescues the
  animal.
- **Right popper.** Solenoid 1 throws out the ball at 32.
- **Lock.** The cheek targets 61 and 62 light Bluto's mouth. Three balls close 45, 44 and 43 in this order. Then 16 lets them out one by one to 87,
  and 6 kicks each out.
- **Escalator.** Solenoid 8 shoots the ball at 36 up to the upper playfield, over 63.
- **Upper playfield.** The left shot runs over 84 to the animal ramp, where 4 works as above. The right shot falls through 81 to the wheel. The middle
  ramp leads through three doorways and back over 88. The hole between the flippers drops the ball to the main playfield.
- After a long time without a switch the ROM searches the ball with 1, 2, 4, 6, 8 to 13 and 16.

## Flippers

Write the buttons to 112 and 114, and to 116 and 118 for the upper pair. On the machine each cabinet button breaks two light barriers, so write both
addresses of a side together. The ROM drives 45 to 48 throughout the game, but 33 to 36 only while a ball is on the upper playfield. In attract mode
and after a tilt none moves. PinMAME makes the end-of-stroke contacts 111, 113, 115 and 117 itself.

## Rules a recreation meets

- **O-Y-L**, the three rear lanes, advances the bonus multiplier and lights the right popper for Fight Bluto, of which there are four.
- **SEA and HAG**, 58 and 38, light the ramp for an item. Four items start a four-ball multiball.
- **P-O-P and E-Y-E** light the spinach cans.
- **Jackpot.** In the lock's multiball the centre ramp scores it and flashes 27.
- **Save Olive** is the six-ball multiball after the five main features.
- The third closure of the plumb bob tilts.
- PDF 24 of the manual speaks of six active and three captive balls. Nothing else in the manual, the ROM or the photographs shows a captive ball.

## Lamps and flashers

- The lamp matrix exchanges 63 and 64. 63 is the arrow before the left popper, which the ROM calls INSTANT MULTI, and 64 the can below it.
- The location drawing prints 26 at the red dome beside the wheel. That dome is 23. Flasher 26 lights the arrow of the centre ramp.
- 18, 19, 20, 21, 26 and 27 each light an arrow together with its lamp. 18 and 20 also have a bulb below the covers of the upper playfield, 27 one in
  Bluto's nose.
- 19, 21 to 24 and 26 to 28 also have a bulb in the backbox.
- The prototype names in the manual, Animal Tiger for switch 66, Katsup and Rescue Olive, are those of the PA-3 ROM.

## General illumination

Five strings: 0 left and 1 right on the main playfield, 2 and 3 in the backbox, 4 on the upper playfield and in the coin door. The solenoid table
exchanges the connectors: the playfield strings are on J120, the backbox on J121. Undersides of several machines show 26 sockets on the main
playfield. Which hangs on which string is taken from the names left and right; the sockets near the middle are marked as observed. The parts list
counts five sockets more, and three bulbs in the jet bumpers, whose places are not recorded.

## The retained table

Version 1.1 by JPJ and Team PP binds the addresses as the manual and the ROM have them. It differs in three things: the wheel's code is 0 until a ball
leaves it, only illumination string 0 is bound, and nine target routines from another game remain in the script without an object.

## Positions

The spatial report lists them. Inserts, slots and holes were read on two pictures each, the table's playfield and a flat scan of a blank one. Parts
above or below the playfield have the table's place or the factory drawing's; where only one of the two gives it, or the two disagree, the placement
is marked as observed.
