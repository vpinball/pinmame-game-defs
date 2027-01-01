# Gilligan's Island (Bally, 1991)

Bally model 20003, May 1991, built by Midway, WPC with a dot matrix display, IPDB 1004. Two balls, two flippers, four players.
PinMAME has nine firmware versions, L-3, L-4, L-6, L-8 and L-9 and four LED versions, and all run on the same machine. Every
address is named, every mechanism described and every playfield device placed.

## The island

The island at the left rear is a turntable with five channels of different curves. A ball from the jungle run ramp crosses 61
and leaves where the present channel leads:

| Switch | Exit | Then |
| --- | --- | --- |
| 71 | left rear, Kona | falls through the hole, rolls below the playfield to the popper 66 |
| 72 | rear | through a one-way gate |
| 73 | right front | wire ramp to the right return lane, 27 |
| 74 | left front | wire ramp to the left return lane, 26 |
| 31 | middle left | down to the left lock, 33 |

To build it:

- **Lock.** A pin stands in a slot of the island's ring. Public **76 is 1 while the pin is up and 0 while it is pulled**. Solenoid 2
  pulls it with a strong pulse, 11 holds it. Without the change of 76 to 0 the ROM never starts the motor.
- **Motor.** Solenoid 9 turns the island in one direction only.
- **Stops.** Public **77 is 0 at each of the five stops and 1 between them**. One notch is wider than the others: that is home.
- **A move** in the ROM's motor test: 11 on, 2 pulsed, 9 on for less than a second, 9 off at the stop, 11 off.
- **Power-on.** The ROM pulls the pin and turns the island until it has passed the wide notch.
- PinMAME's built-in simulation moves a counter while 9 is on and 2 is off, and makes 76 equal to 77. The ROM accepts that,
  but on the machine 76 belongs to the pin. Switch the simulation off when the recreation moves the island itself.

## Polarity

PinMAME inverts 76 and 77, with the meanings above. All other switches are 1 when closed. At power-on 16, 17 (balls in the trough),
22 (coin door closed), 24 (always closed) and 76 (pin up) are 1. The ROM lowers the ramp at power-on, which makes 62 1.

## How the ball moves

- **Trough.** A drained ball closes 18. Solenoid 3 kicks it into the trough, where two balls rest on 17 and 16. Solenoid 10 lifts the
  ball at 17 into the shooter lane, 78. The plunger is manual.
- **Skill shot.** The ball goes up the right edge over 68 to the eject hole, 67, behind four arrows. Solenoid 16 kicks it out to the jet
  bumpers.
- **Jungle run ramp.** Solenoid 23 raises it, 24 lets it fall, and 62 is 1 while it is down. Raised, it uncovers the standup target 57.
- **Loop around the island.** The left loop goes over 63 and 83. The right loop goes over 64, 84, 83 and 63.
- **Lagoon.** The shot between the targets and the jet bumpers crosses 75, runs around the rear of the island and down the left edge, over 31
  to 33. Solenoid 1 kicks the ball back the same way.
- **Popper.** Solenoid 4 throws the ball at 66 onto the wire ramp to the right return lane.
- **S turn.** A ball over 65 crosses the rear to the right lane, 68.
- **Kickback.** Solenoid 8 shoots the ball back up from the left outlane, 25, while it is lit.

## Rules a recreation meets

- **Kona's Treasure.** Collect seven ingredients: pineapples, 36 to 38; coconuts, 46 to 48; shrunken head, 35; rope, the right loop;
  bananas, 57; shell, 75; turtle eggs, three left loops. Then the popper mixes the Lava Seltzer, and a run over the island to
  Kona, 71, before it evaporates scores 50 Million. The ROM turns the island after
  every run. In the game run the sixth run to Kona fired the knocker and the flashers.
- **Jungle run.** 500K to 5 Million, or 1 to 10 Million, until the time is over and the ramp comes up.
- **L-A-G-O-O-N.** All six targets light the lagoon shot for a random award: points, multiball, bonus ball or special. That award is the
  only way to two-ball play.
- **Kickback values.** 100K, 500K, Gift of Gods (1 Million to every other player), 2 Million and Bonus Ball. The lit return lane changes them.
- The bonus ball is played at the end of the game.
- The third closure of the plumb bob tilts. All general illumination goes dark.

## Flippers

Write the buttons to 112 (right) and 114 (left). PinMAME copies them into the matrix at 11 and 12. On the machine each button
switches its coil itself, over a relay that solenoid 31 works. The states 45 to 48 follow the buttons only while 31 is on.

## Lamps and flashers

- **The manual swaps two pairs.** It calls 65 and 66 Jungle Run and 67 and 68 Kona. The ROM, the printed inserts and a game run say the
  opposite: 65 and 66 are Kona, 67 and 68 Jungle Run.
- **The formula** is 44 pineapples, 45 shell, 47 rope, 46 turtle eggs, 43 shrunken head, 42 bananas and 41 coconuts, in the ROM's order of items 1
  to 7. The manual numbers 41 to 47 as Item 1 to 7.
- **12** is a flash bulb at the island on the supply of the coils. It blinks all through the game.
- **17 and 22** belong to Kona at the left rear corner: 17 is the red dome, 22 the bulb behind the face.
- **26** lights the same Treasure insert as lamp 56.
- 17 to 22, 25 and 26 also have a bulb in the backbox. 27 and 28 are in the backbox only.

## General illumination

Five strings. 0 and 3 light the backbox. Public 1 has six sockets at the flippers and slingshots, public 2 has 18 around the middle, public 4 has eight
at the rear and the three jet bumpers. Orange and yellow feed wires on two machines confirm the first two. The third has the manual's name, top string,
and the retained table to support it, but its own feed wire was not found on a photograph.

The wiring page misprints three triacs. The solenoid table and the ROM's T.6 screens agree: Q18, Q10, Q14, Q16 and Q12 for the strings 0 to 4. The
ROM's names for the two backbox strings are swapped against the manual.

## The retained table

Version 1.1 with modulated flashers binds the addresses as the manual and the ROM have them. Three things differ from the machine: the flashers 26 to
28 are not bound, the light of 12 stands a little beside its hole, and eleven sockets of the middle illumination string follow the two
backbox strings.

## Positions

The spatial report lists them. Holes, slots and inserts were read on two pictures each. The parts above the playfield come from photographs of four
machines and the switch drawing. The unused playfield on IPDB differs at the lanes 68 and 75, so those are checked on the drawing. Only the bulb behind Kona's
face is in no photograph; it has the table's place, which the drawing confirms.
