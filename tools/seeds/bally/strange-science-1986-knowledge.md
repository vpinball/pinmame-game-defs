# Strange Science (Bally, 1986)

Coverage: **author ready.** The [spatial audit](../../reports/spatial/bally/strange-science-1986.md) names the measurement behind every position.

## Identity and variants

Strange Science is Bally Midway's game 0E35 of November 1986 on the 6803 control board, 2,350 units. It has three flippers, three bumpers, five balls, a vertical loop and a neon sign on the head.

| Driver | ROMs | What the runs show |
| --- | --- | --- |
| `strngscc` | revision C | reference; all tests and most play |
| `strngsci` | revision A | same coils and same answers in play; the retained table runs it |
| `strngscg` | German | same coils and same answers in play; no pulse of output 13 at a coin |

All three fit the same machine. No edition with other hardware is known.

An undated service bulletin offers a free trough kit against multiball problems. Machines with the kit have other trough switches in the same order. A playfield without artwork on IPDB is a prototype; it is not a source for parts.

## Rules that a recreation needs

The full text is in the [rules excerpt](../../evidence/excerpts/bally.strange-science.1986/rules.md), the operator settings in the [options excerpt](../../evidence/excerpts/bally.strange-science.1986/options.md).

- **Spark bonus.** 25,000, 50,000 or 75,000 behind the window in the middle. Both words completed raise it one step.
- **Particle separator and anti-gravity** take turns: one flashes, collects the spark bonus and makes the other flash.
- **Anti-gravity.** Entrance 4 and exit 3 within three seconds. Completions light collect bonus (1), hold bonus (2), extra ball (3), give an extra ball (4) and light the special (5).
- **Atom smasher.** See below. Balls in play multiply all playfield values: two, three, four, five balls for 3X, 6X, 9X, 12X.
- **L-A-B.** Each word advances the bonus multiplier from 2X to 6X. Button 7 shifts the lit letters to the right.
- **STRANGE SCIENCE.** One lit letter sweeps down each word; its speed follows the voltmeter. The three targets on each side stand for the middle three letters.
- **Atomic generator.** Thirteen bumper hits light the next of nine steps of the voltmeter. The level stays from ball to ball.
- **Power saver.** On at the start of the first ball; button 5 then saves a ball in the left outlane.
- **Bubble bonus.** A moving value of 5,000 to 50,000, frozen by lane 13 after the plunge or lane 12 at the left.
- **Brain transplant.** The left star moves the bonus to the right star, which collects it without the multiplier.

The printed factory settings have four errors, which the manual's own revision sheet corrects: power saver 1 instead of 2, special timer 0 instead of 1, and 32 seconds instead of 24 for setting 2 of both timers.

## Ball path and mechanisms

### Trough and serve

Five balls rest below the front arch on 33 to 37, left to right. A drained ball closes 8, and coil 14 moves it into the left end. Coil 12 throws the ball on 37 into the shooter lane; the others roll on, so 33 opens. Without a change the ROM fires 12 again about every 1.1 seconds. Start a table with five balls and 33 to 37 closed.

The identification drawing prints 14 where the out kicker 12 is, and prints no 12. The coil test and the parts manual settle it.

### Atom smasher

1. The upper flipper shoots a ball to the left through the rear entrance. It closes 44 and rolls down the lane on the left side.
2. On the first ball the ROM fires 11. Two pins rise at the front entrance, and a catch holds them up without current. The neon sign 18 comes on, and 12 serves the next ball.
3. Each loaded ball collects the spark bonus and brings a new ball with 12.
4. A ball that hits the leading held ball from the front drives one up the ramp. It closes 43, crosses the playfield on two guide wires and comes down at the right: multiball.
5. A ball loaded during that multiball makes the ROM fire 11 and 10 in turn. Coil 10 pulls the catch, the pins drop and the rest roll out.
6. The fifth loaded ball releases all five. The pins then stay down, and every ball loaded rolls through.

With no ball held, a shot can go through the front entrance and up the ramp. The ROM repeats 10 about every 20 seconds while the lane is empty and 11 while it is not. A model must treat these as repeats: the pins are already there.

### Anti-gravity loop

A ramp throws the ball up and over. It goes in at the right through the gate of 4 and comes out at the left through the gate of 3. A shot up the center closes 3 alone.

### Particle separator

A raised tray in front of the back panel has three holes. The ball drops through one of them, past the wire of 46, 47 or 48, into the lane below with the same letter, 38, 39 or 40, and on to the bumpers.

### Power saver

A rubber post in the wall of the left outlane. Switch 2 counts the drain; for about four seconds after it button 5 fires coil 7. The post knocks the ball over into the return lane, if the player times it well.

### Saucer, slingshots and flippers

- Coil 9 kicks the ball out of the saucer towards the left slingshot. The ROM repeats it until 32 opens.
- Each slingshot has two contacts on one number and one arm between them.
- The upper right flipper gets its ground through a contact on the lower right one, so it follows it. Both answer output 46. Relay 19 enables all three.

## Address inventory

### Inputs

| Address | Name | Place |
| --- | --- | --- |
| -7 | Self Test | Coin door |
| -6 | Sound Diagnostic |  |
| 1 | Right Outlane | Playfield, outer lane at the right |
| 2 | Left Outlane | Playfield, outer lane at the left |
| 3 | Exit Anti-Gravity | Playfield, where the left leg of the loop comes down |
| 4 | Enter Anti-Gravity | Playfield, at the entrance of the loop |
| 5 | Left Ball Save Button | Cabinet, left side, below the flipper button |
| 6 | Credit Button | Coin door |
| 7 | Right Lane Shift Button | Cabinet, right side, below the flipper button |
| 8 | Outhole | Below the front arch, at the drain |
| 9 | Right Coin | Coin door, right chute |
| 10 | Left Coin | Coin door, left chute |
| 11 | Middle Coin | Coin door, middle chute |
| 12 | Left Bubble Lane | Playfield, left lane beside the atom smasher's front entrance |
| 13 | Right Bubble Lane | Shooter lane at the right |
| 14 | Slam Switch | Coin door |
| 15 | Tilt | Cabinet |
| 17 | Science Target (Top) | Playfield, right of the center, rear target of three |
| 18 | Science Target (Middle) | Playfield, right of the center, middle target of three |
| 19 | Science Target (Bottom) | Playfield, right of the center, front target of three |
| 20 | Strange Target (Top) | Playfield, left of the center, rear target of three |
| 21 | Strange Target (Middle) | Playfield, left of the center, middle target of three |
| 22 | Strange Target (Bottom) | Playfield, left of the center, front target of three |
| 25 | Return Lanes | Playfield, inner lanes at the left and right |
| 26 | Thumper Bumper, Middle | Playfield, front bumper of three |
| 27 | Thumper Bumper, Left | Playfield, left bumper of three |
| 28 | Thumper Bumper, Right | Playfield, right bumper of three |
| 29 | Left Slingshot | Playfield, left slingshot |
| 30 | Right Slingshot | Playfield, right slingshot |
| 32 | Right Saucer | Playfield, right side |
| 33 | Out Ball Left 5 | Ball trough below the front arch |
| 34 | Out Ball 4 | Ball trough below the front arch |
| 35 | Out Ball 3 | Ball trough below the front arch |
| 36 | Out Ball 2 | Ball trough below the front arch |
| 37 | Out Ball Right 1 | Ball trough below the front arch |
| 38 | Lower Lab L | Playfield, left of the three lanes at the rear |
| 39 | Lower Lab A | Playfield, middle of the three lanes at the rear |
| 40 | Lower Lab B | Playfield, right of the three lanes at the rear |
| 41 | Brain Rollover, Left | Playfield, left star rollover |
| 42 | Brain Rollover, Right | Playfield, right star rollover |
| 43 | Unload Ball Lane | Atom smasher, on the ramp above the playfield at the rear left |
| 44 | Load Ball Lane | Atom smasher, above the rear left lane |
| 45 | Rebound | Playfield, left, right of the atom smasher |
| 46 | Upper Lab L | Behind the back panel, under the left hole of the particle separator |
| 47 | Upper Lab A | Behind the back panel, under the middle hole of the particle separator |
| 48 | Upper Lab B | Behind the back panel, under the right hole of the particle separator |
| 82 | Right Flipper Button | Cabinet, right side, upper button |
| 84 | Left Flipper Button | Cabinet, left side, upper button |

16, 23, 24 and 31 have no contact; 81, 83 and 85 to 88 are empty bits of PinMAME's flipper column. All contacts rest open and PinMAME delivers a closure as 1. The coin-door keypad closes the positions 1-4, 9-12, 17-20 and 25-28 of the same matrix.

PinMAME does not copy the flipper buttons 82 and 84 to the lower buttons 7 and 5. They are separate buttons on the machine too.

### Solenoid outputs

| Address | Name | State |
| --- | --- | --- |
| 1 | Unused Driver 1 | unused |
| 2 | Thumper Bumper, Middle | used |
| 3 | Thumper Bumper, Left | used |
| 4 | Thumper Bumper, Right | used |
| 5 | Left Slingshot | used |
| 6 | Right Slingshot | used |
| 7 | Left Ball Save (Kicker Post) | used |
| 8 | Unused Driver 8 | unused |
| 9 | Right Saucer | used |
| 10 | Lower Ball Stop (Open Atom Smasher) | used |
| 11 | Raise Ball Stop (Close Atom Smasher) | used |
| 12 | Out Kicker | used |
| 13 | Reserved for German Use (Coin Pulse) | unused |
| 14 | Outhole Kicker | used |
| 15 | Knocker | used |
| 17 | Sixth Switch Strobe | used |
| 18 | Neon Display | used |
| 19 | Flipper Relay K1 | used |
| 20 | Back Box Light | used |
| 45 | Right Flipper Duplicate | used |
| 46 | Right Flippers (Lower and Upper) | used |
| 47 | Left Flipper Duplicate | used |
| 48 | Left Flipper | used |

In the self-test the neon sign is number 17 and the back box light number 18.

### Lamps

| Address | Name |
| --- | --- |
| 1 | STRANGE "S" |
| 2 | STRANGE "A" |
| 3 | STRANGE "E" |
| 4 | 200 Volts |
| 5 | 500 Volts |
| 6 | 800 Volts |
| 7 | Atom Smasher Arrow |
| 8 | Anti-Gravity |
| 9 | Load Atoms, Left |
| 10 | Thumper Bumper, Right |
| 11 | Playfield Value Multiplier 9X |
| 12 | Bright Light, Atomic Generator |
| 13 | Bright Light, Anti-Gravity Exit |
| 14 | Bright Light, Voltmeter |
| 15 | Bubble Bonus 20,000, Left Lane |
| 17 | STRANGE "T" |
| 18 | STRANGE "N" |
| 19 | Power Saver |
| 20 | 300 Volts |
| 21 | 600 Volts |
| 22 | 900 Volts |
| 23 | Spark Bonus |
| 24 | SPSA (Same Player Shoots Again) |
| 25 | Thumper Bumper, Middle |
| 26 | Playfield Value Multiplier 3X |
| 27 | Playfield Value Multiplier 12X |
| 28 | Bright Light, Atom Smasher Top |
| 29 | Spark Bonus 75,000 |
| 30 | Bubble Bonus 5,000, Left Lane |
| 31 | Bubble Bonus 50,000, Left Lane |
| 33 | STRANGE "R" |
| 34 | STRANGE "G" |
| 35 | 100 Volts |
| 36 | 400 Volts |
| 37 | 700 Volts |
| 38 | Collect Bonus |
| 39 | Load Atoms, Right |
| 40 | Hold Bonus |
| 41 | Thumper Bumper, Left |
| 42 | Playfield Value Multiplier 6X |
| 43 | Particle Separator, Left |
| 44 | Spark Bonus 25,000 |
| 45 | Bright Light, Particle Separator Right |
| 46 | Bubble Bonus 10,000, Left Lane |
| 47 | Ball Kicker |
| 49 | SCIENCE "S" |
| 50 | SCIENCE "E" (First) |
| 51 | SCIENCE "E" (Second) |
| 52 | Bonus 2,000 |
| 53 | Bonus 5,000 |
| 54 | Bonus 8,000 |
| 55 | Bonus 20,000 |
| 56 | Bonus 50,000 |
| 57 | Bonus Multiplier 2X |
| 58 | Bonus Multiplier 5X |
| 59 | LAB "A" |
| 60 | Back Box Bright Light, Right |
| 61 | Bright Light, Atom Smasher Bottom |
| 62 | Back Box Bright Light, Middle |
| 63 | Bubble Bonus 20,000, Right Lane |
| 65 | SCIENCE "C" (First) |
| 66 | SCIENCE "N" |
| 67 | Special |
| 68 | Bonus 3,000 |
| 69 | Bonus 6,000 |
| 70 | Bonus 9,000 |
| 71 | Bonus 30,000 |
| 72 | Brain Rollover, Left |
| 73 | Bonus Multiplier 3X |
| 74 | Bonus Multiplier 6X |
| 75 | LAB "B" |
| 76 | Back Box Bright Light, Left |
| 77 | Bright Light, Anti-Gravity Entrance |
| 78 | Bubble Bonus 5,000, Right Lane |
| 79 | Bubble Bonus 50,000, Right Lane |
| 81 | SCIENCE "I" |
| 82 | SCIENCE "C" (Second) |
| 83 | Bonus 1,000 |
| 84 | Bonus 4,000 |
| 85 | Bonus 7,000 |
| 86 | Bonus 10,000 |
| 87 | Bonus 40,000 |
| 88 | Brain Rollover, Right |
| 89 | Bonus Multiplier 4X |
| 90 | LAB "L" |
| 91 | Particle Separator, Right |
| 92 | Spark Bonus 50,000 |
| 93 | Bright Light, Particle Separator Left |
| 94 | Bubble Bonus 10,000, Right Lane |
| 95 | Extra Ball |

Two lamps share each driver, one on each half wave of the supply. 16, 32, 48, 64 and 80 are no lamps.

The fourteen bright lights are 12-14, 28, 29, 44, 45, 60-62, 76, 77, 92, 93, flash bulbs on their own winding. The ROM runs them in chases:

- five balls in play: 61, 28, 93, 45, 77, 13, about one second per round;
- attract mode: 76, 62, 60, 93, 28, 12, 14, 45, 13;
- anti-gravity: 77 three times at the entrance, then 77 and 13 in turn for three seconds.

Neither manual marks them on a drawing. Two videos, compared with the runs, identify them; 12 is found by elimination. See the [flashers excerpt](../../evidence/excerpts/bally.strange-science.1986/flashers.md).

## Displays

Two modules of 14 characters stand side by side in the back box and make one row of 28. PinMAME publishes the row in five pieces; the definition lists them in reading order. The font has one shape for 0 and O and one for 5 and S.

## General illumination

Nothing switches the playfield string: 29 sockets in the playfield and one behind the lens of the emblem at the left end of the back panel. The coin door has two more bulbs. The 34 W lamp behind the backglass is not part of it: output 20 switches it, and the ROM flashes it in play. The neon sign is output 18.

## Defects of the retained table

- The lights of 13 and 77 are exchanged.
- The light of 76 is on the playfield; the lamp is in the back box.
- Output 17, the sixth switch strobe, switches its general illumination. The machine's string has no output.
- The gate for 3 and the trigger for 4 stand 0.06 to the left of the switches.
- It has no neon sign for 18 and ignores 20.
