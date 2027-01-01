# Gilligan's Island rules, operation and assemblies

`reviewed: true`; transcribed from native renders and visually checked against them on 2027-01-01.
Source: `manual.bally.gilligan-s-island.1991`, `Bally_1991_Gilligan_s_Island_Manual.pdf`, operations manual 16-20003-101, PDF 6 to 13 (rules and shot maps), 47 (printed 1-34), 55 and 72 to 100.

Quoted words are in backticks. The rest restates the page.

## Rules

- **Kona's Treasure.** Seven ingredients: pineapples, the left 3-bank; coconuts, the right 3-bank; shells, the lock lane; rope, the right loop; turtle
  eggs, three shots to the left loop; the shrunken head, the left standup; bananas, the standup behind the raised ramp. The ball popper
  then mixes the Lava Seltzer. A run through the jungle to Kona before it evaporates scores 50 Million.
- **Lagoon.** The six targets L-A-G-O-O-N qualify the Lagoon shot, the lock lane. It gives a random award from 150K to 3 Million, Multi-Ball, Bonus Ball or Special.
- **Jungle run.** 500K to 5 Million, or 1 to 10 Million, until the ramp comes up.
- **Skill shot.** The plunger aims at the top eject. The lit arrow in front of it decides: lights the kickback, or spots an ingredient if it is lit; lowers
  the ramp for the 500K run; spots an ingredient; lowers the ramp for the million run.
- **Kickback.** Values 100K, 500K, Gift of Gods, 2 Million and Bonus Ball. The lit return lane advances it. Gift of Gods gives all other players 1 Million. The bonus ball is played at the end of the game.
- **Bonus.** Multiplied 2 to 5 times or held, over the S turn.
- PDF 55: the game `normally uses two balls`.

## Motor test (PDF 47, printed 1-34)

`The motor will rotate and show the two switches (opto and lock) closing and opening. There will be a delay of 10 seconds to prevent over heating
of the unit, then it will repeat.` The manual calls the test T.12; the L-9 ROM has it at T.14.

## Assemblies

| Assembly | PDF page | Contents |
| --- | --- | --- |
| Ball shooter lane feeder C-9638 | 72 | coil and bracket B-9362-L-2, AE-26-1200 |
| Outhole kicker A-8039-3 | 72 | prints AE-27-1200; the solenoid lists print AE-26-1200 |
| Flippers C-13174-R, C-13174-L | 73, 74 | FL-11630, end-of-stroke switch 03-7811 |
| Jet bumper coils A-12842-2 (left and right) and A-14746 (bottom) | 75 to 77 | AE-26-1200, switch and diode B-13267, socket A-14271 with a #555 bulb |
| Slingshot B-12665 | 78 | left coil and bracket B-11203-R-1, right B-11203-L-1 |
| Knocker B-10686-1 | 79 | AE-23-800 |
| Ball eject B-9361-R-5 | 80 | switch A-14735 |
| Bottom arch kicker B-11873 | 80 | AE-23-800: the kickback |
| Island lock A-14651 | 81 | coil A-14701, locking pin 02-4541, spring, microswitch 5647-12073-08 |
| Island mechanism A-14595 | 82 | motor A-14593-1, 5-path island A-14513, centering ring plate 01-10207, opto board A-14534-1 |
| Ramp lifting B-11304-3 | 83 | lift coil AE-26-1200 on B-9362-L-2 with crank A-11137 and plunger A-8050; release coil SM1-26-600 with armature A-11139 and lock 01-8390; microswitch 5647-12001-00 |
| Ball popper A-14586 | 84 | prints AE-23-800; the solenoid lists print AE-26-1200 |
| Ball kicker B-13959 | 99, 100 | the left lock |
| Ramps | 85, 99, 100 | main ramp A-14538, ball popper ramp A-14539 below the playfield, wire ramps A-14540 and A-14541, popper exit ramp 12-6973, one-way gate A-14707, gate A-8244-L, mountain cover 03-8553 |
| Lamp boards | 71 | A-14532, A-14533, A-14531, two C-12709 behind the target banks, A-14530, A-12529 |

The island lock's pin is pushed up by its spring into one of five slots of the centering ring. The coil pulls it down: solenoid 2 is the
strong winding, 11 the holding one.
