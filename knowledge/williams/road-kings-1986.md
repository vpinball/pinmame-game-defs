# Road Kings (Williams, 1986)

Williams model 542, July 1986, System 11, IPDB 1970. Two balls, two flippers, four players. The four ROM
revisions L-1 to L-4 run on the same machine. Every address is named and every mechanism described. The record
stays partial because a few positions are open; see the end.

## Solenoids behind the select relay

Solenoid 12 is the select relay. The drivers of 5, 13, 14 and 15 each have two loads, and the relay chooses one.
PinMAME gives the second load an address of its own, only for this game in this order:

| Driver | Relay released | Relay energized |
| --- | --- | --- |
| 5 | 5 rear flashers | 25 upper left kicker |
| 13 | 13 knocker | 26 ramp up |
| 14 | 14 mid-insert flashers | 27 ramp down |
| 15 | 15 bikes flashers | 28 drop target |

Other System 11 games move 1-8 to 25-32 instead; that rule does not fit here. A consumer that uses 25-28 needs nothing
from 12.

## How the ball moves

- **Trough.** A drained ball closes 40. Solenoid 1 kicks it to the right end, where two balls rest on 41 and 42.
  Solenoid 2 lifts one into the shooter lane, 39. The plunger is manual.
- **Right ramp.** It starts on the right, crosses the rear past 22 and then 54, and comes down the left edge to 34,
  where the ball comes to rest. Solenoid 25 throws the ball from there toward the rear.
- **Ramp lift.** 26 raises the front end of this ramp and 27 lowers it. **23 is closed while the ramp is down.** The
  ROM repeats the pulse until 23 agrees. At power-on with 23 open it lowers the ramp over and over.
- **Mega Score.** With the ramp raised, a ball goes under it and round the rear: 35 first, then 36. The ROM wants this
  order.
- **Detour.** A drop target (30, raised by 28) stands in front of the center ramp. Behind it a metal loop turns the
  ball over, past the wire of 31, onto the clear Y ramp. A loose star at the fork sends balls left and right in
  turn. No coil moves it. The right branch ends at 32; the left one has no switch.
- **Eject holes.** 37 and solenoid 3 at the rear left, 38 and solenoid 4 in the middle.
- **Gates.** 9 and 10 open the gates on either side of the top lanes. Closed, they drop a ball from the orbit
  into the lanes.
- **Kickback.** In the left outlane, 28 fires solenoid 6 once while lamp 28 is lit.

## Rules a recreation meets

- R-O-A-D (9-12) or K-I-N-G-S (13-17) lights one lock, the Power Kick and one Collect Detour lamp.
- Three places lock a ball: the left eject hole (lamp 7), the center one (8) and the end of the right ramp (32). Two
  locked balls start multiball.
- In multiball the red Timelock lamps 26, 27 and 31 flash. Locking both balls again is the time lock. The ramp then goes
  up for the extra ball (33) and Mega Score (34).
- The lanes 1 and 2 are at the top, 3 and 4 are the return lanes. Together they raise the bonus multiplier. The
  right flipper button moves the lit lanes; the left one does not.
- The third closure of the plumb bob, or one of 2 or 46, tilts.

## Lanes 3 and 4

20 is lane 3, the **right** return lane, and 21 is lane 4, the left one. The manual has it both ways: the later tables
and the lamp drawing agree with this, the older tables and the switch drawing do not. The ROM's own tests name
20 LANE 3. The wires of column 3, row 4 end at the right lane on the machine. Playfields were printed in two versions,
and one owner had the wires exchanged to match the print. The retained table has 20 and 21, switches and lamps, on the
wrong sides.

## Flipper contacts

The matrix table calls 47 and 48 end-of-stroke switches. They are the lane-change contacts on the flipper
assemblies; the real end-of-stroke contacts are in the coil circuit. PinMAME overwrites both from the
cabinet buttons, so drive 84 (left) and 82 (right).

## Lighting

Solenoid 11 turns **all** general illumination off while it is energized: playfield, insert board and coin door. The
playfield has nineteen lamp holes for it, and each jet bumper has a bulb in its cap. More bulbs light
the city skyline plastic at the rear edge.

| Solenoid | Flash bulbs |
| --- | --- |
| 5 | behind the skyline plastic, one lit area near each end; the number is not known |
| 7, 8 | four below each of the two long lightning bolts |
| 14, 15 | on the insert board, four for both together: two in the middle, one at each side |

The manual names #63 bulbs for all of them. PinMAME's brightness model assumes #89.

## What is open

- **Solenoid 5 and the skyline lamps** have no position. They stand behind the skyline plastic. Films show the light
  but not the sockets. The manual's drawings, the Pinside posts and galleries, two restorer and auction
  sites and about twenty films were searched. A photograph of the rear panel with the plastic taken off would settle it.
- **Three bulbs of the left bolt and one of the right** have positions that one underside shows but no second page confirms.
- **Switches 22, 23 and 54** are placed from one view each. 22 and 54 come from the manual's drawing, 23 from an
  underside photograph.

The spatial report gives the numbers and the way to close each of them.
