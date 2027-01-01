# Banzai Run (Williams, 1988)

Williams model 566, May 1988, System 11B, IPDB 175, 1,751 machines. Three balls, four players. It has two playfields: the usual
one, called the lower playfield here, and a second one that stands upright at its rear edge. A motor-driven magnet carries
the ball up to it.

## Two boards in one coordinate space

A part of the upper playfield keeps its fraction of the width as `x` and has `y` 0, because the board stands over the rear edge of the lower
one. The device's note gives the place on the board itself as two fractions, across and down from its top edge, and the spatial report
lists them all. Both boards are equally wide and stand without an offset.

## Addresses that mean two things

- **Lamps 17-24.** Lamp column 3 has two sets of lamps. Solenoid 22 is the relay that chooses. Energized it lights the lower playfield's
  17-24, released the lamps the manual prints as 65-72 on the upper one. PinMAME publishes only 17-24 and does not know about the relay.
  A consumer has to gate them with 22.
- **Lamps 37 and 47-50.** One bulb on each playfield; both light together.
- **Switches 43, 44, 47 and 48.** One target on each playfield. The ROM knows from the relays which board is in play.
- **Solenoids 1-8 and 25-32.** One set of drivers with two loads each. The select relay 12 chooses, and PinMAME already publishes the second
  load at 25-32. A consumer that uses 25-32 needs nothing from 12.
- **Flippers.** Each cabinet button has one coil circuit for its side. Relay 9 leads it to the lower playfield while released and to the
  upper one while energized. PinMAME's 45-48 do not tell the boards apart; combine them with 9.

## The trip to the upper playfield

1. Three targets of one color on the lower playfield challenge that rider, and lamp 1 invites a shot up the hill into the left eject
   hole, 13. With no rider challenged solenoid 16 kicks the ball out again.
2. The motor, 15, runs the carrier. It has one direction; a reversing screw turns that into down and up. One turn closes the lower switch
   **51** twice, then the upper one **63** twice. The ROM counts this order.
3. The magnet, 13, pulls in about a third of a second after the motor starts and takes the ball out of the hole.
4. On the way up the flipper relay 9 pulls in and the lamp relay 22 drops out, so the upper playfield comes alive.
5. After 63 the magnet lets go and the ball falls on to the upper playfield. The post between the flippers comes up.
6. The carrier goes back down and the motor stops at 51. Adjustment 43 can make it wait at the top instead.

When the ball drains it falls back to the lower playfield. In the run the lanes 14-16 did not make the ROM switch back. The center eject
hole, 17, did: the ROM energized 22, released 9 and ran a ball search with 1, 3, 4, 5, 8 and 16.

At power-on the ROM runs the motor for three to five turns to find the switches, and before the first ball until 51 closes once. A
recreation that does not close 51 and 63 in order gets an error and no trip upstairs.

## The upper playfield

- **Flipper post.** Solenoid 5 works like the push button of a pen: one pulse puts the post up, the next lets it down. **50 is closed while
  the post is down.** At power-on the ROM pulses 5 until 50 closes. The post stays up for 12 seconds in the first race and 7 later, by
  the factory setting.
- **Ways to defeat a rider.** Yellow Belly: the gate 53. Blue Beard: the gate 54. Green Machine: the target 56. Red Hot: the cliff
  jump, 52.
- **Cliff jump.** The ball falls into a chute behind the board and drops out at the mouse hole at the lower left. A ball shot into the mouse
  hole takes the end of the same chute and closes 59. Service bulletin SS53 adds a bracket below that exit.
- **Ball popper.** 64 and solenoid 3 throw the ball up the left side. It is also the lock that starts multiball.
- **Freestyle.** A closed area with a smaller ball, eight targets in four colors and a kicker, solenoid 6.
- **Captive ball.** At the top center, in front of 55. In multiball it decides the race for Rank 1.

## The lower playfield

- **Trough.** 9 is the outhole. The balls rest on 10, 11 and 12 from the right to the left; 10 is beside the feeder of solenoid 2. The plunger
  is manual.
- **Laps ramp.** In at the right past 33, round the rear, down the left side past 26 and 35, and along the left ball guide to the
  middle of the right flipper.
- **Ball cannon.** 36 and solenoid 4, near the left return lane. It shoots at the captive ball in front of 37.
- **Center eject hole.** 17 and solenoid 8. It is also the time lock of multiball.
- **Kickback.** 32 fires solenoid 14 while lamp 5 is lit.
- **Jet bumpers.** The machine fires 17, 19 and 21 from the bumpers' own contacts. PinMAME names no switch for them on this game, and the ROM pulses nothing
  after 27-29. Fire them from the switch. The slingshots differ: the ROM pulses 18 and 20 after 30 and 31.

Five balls of full size belong in the machine: three to play with and one captive on each playfield. The small Freestyle ball comes on top.

## Rules a recreation meets

- Three targets of a color below challenge a rider, the matching shot above defeats that rider. The skill shot of the plunger through the lanes
  Super, Cycle and Stunt challenges all four.
- With all four defeated a ball in the popper starts multiball. Then one ball is locked in the center eject hole and the other one has to hit
  the upper captive ball. That makes the player number 1.
- Laps of the ramp raise the value of the lower captive ball: 25,000, 50,000, extra ball.
- The center eject hole lights the kickback.
- The plumb bob warns twice and tilts at the third closure. The playfield tilt, 2, ends the ball at once.

## Flipper contacts

The manual's combined switch table calls 25 and 34 end-of-stroke switches. They are the lane-change contacts at the cabinet buttons; the
end-of-stroke contacts sit on the flipper assemblies, in the coil circuit. PinMAME overwrites both from the cabinet buttons, so drive 84
(left) and 82 (right).

## Lighting

| Solenoid | General illumination |
| --- | --- |
| 10 | lower playfield: thirty-four sockets and the bulb in each jet bumper |
| 11 | upper playfield: eighteen sockets |

Both relays are reversed: energized means dark. The marquee and the coin door have circuits without a relay and are always lit.

Six red domes stand along the ramp and six bulbs on the marquee, one of each for 27 to 32, so the flashers run round the machine. The rest
of the bulbs light inserts: 25 and 26 at the spinners, 27 an arrow, 28 the speedometer, 31 the tachometer, 32 the captive ball's lane. 29
and 30 each have one on the upper playfield.

Lamp 4, Ball In Play, is on the marquee beside the display of player 4.

## Firmware and the prototype

L-1, L-3, the German G-3 and a community change of the target sounds run on the production machine. P-A is the prototype's firmware. Prototype
machines carry other words at some inserts: "Ride Again" for Race Again, "BONUS X" for Prior Race, and laps 1, 2, 4, 8, 10, 20, 30 in place of 1, 2, 3, 4, 5, 10,
20. Two illumination holes of their upper playfield have no bulb and another one has. This record describes the production machine.

## The retained table

It was not played for this record. Its script agrees with the manual and the ROM, apart from two gaps: nothing writes the playfield tilt, 2, or
the mouse hole, 59. No position comes from its objects.
