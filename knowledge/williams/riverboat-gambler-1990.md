# Riverboat Gambler (Williams, 1990)

Williams model 50007, System 11C, 1990, IPDB 1966, 3,200 machines. Three balls, four players. A casino: the ball plays roulette, poker, twenty-one
and a slot machine, and a real wheel turns in the backbox.

## The left ramp decides where the ball goes

The entrance of the left ramp is a flap that coil 5 raises and coil 8 lets fall. **45 is closed while the ramp is down.**

- **Raised**, the normal state. The shot goes below the ramp, past 15 at the rear left, round the rear past 39 and to the diverter at the right.
- **Lowered.** The shot goes up over 16 and down to the locker at the left, 44.

At power-on with 45 closed the ROM pulses 5 about once a second until 45 opens, so a recreation has to start with the ramp up or move it on
the first pulse. Shots through the lane below the ramp bring it down, and so does the right return lane, 22, while its lamp 15 is lit. The ROM pulses 8 once.
While 45 stays open it tries again every two seconds: 5 for 0.28 s, and 8 for 0.26 s from 0.14 s later, which takes the load off the lock. A recreation that
closes 45 after the first pulse of 8 never sees this.

## The roulette table

1. A plunged ball runs along the skill shot lane over 25, 26 and 27, turns at its end and comes back over 20. That is the skill shot. Too fast, it passes
   42 instead. The loop below the raised left ramp leads to the same place.
2. The ball comes to rest on 48, against the arm of the diverter.
3. The display asks PICK A COLOR. The four buttons on the front molding are red 60, pass 61, green 62 and black 63, from the left. The player has five seconds.
4. Already as the ball passes 39 the ROM darkens the general illumination with 10. It turns the wheel with 14 and 15 and flashes 11 and 16.
5. About four seconds after the bet the ROM energizes 13. The arm turns aside and the ball rolls down the right return ramp past 24 to the right flipper.
   13 is a pulse of two seconds, which a closure of 24 ends at once. The opening of 48 does not end it.

After the pass button the pulse comes within half a second. Without any button it comes about eight seconds after the ball arrived.

In multiball there is no bet: the ROM gives the pulse as 39 closes, before the ball arrives, and 24 does not end it.

Red or black pays 200 chips, green 800. A wrong color costs 100 chips and adds 100,000 to the jackpot.

## The wheel

PinMAME does not model it. 14 and 15 are the two inputs of the motor control board. Each makes both polarities of one motor winding, so the two lines give the
four states of a stepper motor, 200 steps to a turn. The home opto writes 59: closed while the beam is clear, open while the skirt of the wheel's hub stands
in it. The ROM counts the steps from the edge and takes the color from the count. So a recreation has to

- turn its wheel by the sequence of 14 and 15, in the direction the sequence has,
- write 59 from the wheel's angle, and
- print the fields so that they match the ROM's count. The retained table closes 59 on one half of the turn, from step 188 to 87.

Without an edge the wheel runs on, and the wheel test, 08, counts up to 256.

## The locker and multiball

A ball over the lowered ramp closes 16 and rests on 44. The ROM plays the slot machine on the lower display, shows BALL LOCKED, raises the ramp and feeds another
ball. Later the ROM kicks the locked ball out with 6 and pulses the diverter. The plunger throws the ball to the rear, back over the upper part of the left
ramp. In multiball each loop through 15 is a Winning Streak and raises the win meter.

## The other games

- **Five Card Poker.** A full bank of drop targets, F-I-V-E or C-A-R-D, deals a flashing card of the royal flush, lamps 41-45. The right ramp, 14 and 17, holds it, and with
  all five it collects 100 or 200 chips, lamps 47 and 46.
- **21 or Bust.** Three sevens on the lane at the left, lamps 9, 10 and 11, then the target 43. The bust card, 40, lights after the second seven.
- **CHIPS.** Five standup targets for 10, 20 or 50 chips or a gold star. Three stars are a Second Chance, an extra ball.
- **Win meter.** Seven lamps at the right of the backglass, 57 at the bottom. Each game won raises it. At the top the player risks half the chips for the jackpot at roulette.
- **C-A-S-I-N-O.** All six games make 2,000,000.

## Ball paths and coils

- **Trough.** 10 is the outhole. The balls rest on 13, 12 and 11 from the right to the left; 13 is beside the feeder of solenoid 2. The plunger is manual.
- **Right ramp.** 14, round behind the jet bumpers, over a pair of wires to the left side, 17, the left return ramp, left flipper.
- **Jet bumpers and slingshots.** The ROM itself pulses 17, 19, 21, 18 and 20 after their switches, also in PinMAME, and adds the flashers.
- **Rebound, 64.** Three leaf switches on one address. No coil.
- **Flippers.** PinMAME overwrites 57 and 58 from the cabinet buttons, so drive 82 (right) and 84 (left).
- **Switch 2** reports the select relay. PinMAME writes it from solenoid 12.

## Solenoids 1-8 and 25-32

One set of drivers with two loads each. The select relay 12 chooses, and PinMAME already publishes the second load at 25-32. A consumer that uses 25-32 needs nothing from 12.

## Displays

Four displays and four display rows in PinMAME, but two of the rows share their digits with a third one. A segment word of digits 21-27 and 32-35 has the lower display in
its low byte and the jackpot or the chips display in its high byte. LibPinMAME separates them.

| Index | Display | Place |
| --- | --- | --- |
| 0 | jackpot, 7 digits | backglass, upper right |
| 1 | chips, 4 digits | backglass, above the wheel |
| 2 | upper, 16 characters | speaker panel |
| 3 | lower, 16 digits | speaker panel, below the slot machine's windows |

## Lighting

Solenoid 10 is reversed: energized means dark. It switches two relays, one below the playfield for its thirty-three sockets and one on the insert panel. The coin door is always lit.

25 to 31 each light one bulb in the board and one behind the backglass. 9 and 32 are domes on the back panel, 11 and 16 stand at the corners of the wheel. The back panel also has a window
for lamp 4, Play Roulette, and three ovals with the numbers 3, 2, 1 from the left, which light together with the caps of the jet bumpers: 30, 31 and 29.

Lamp 24 has two bulbs on a lamp board. The manual lists a #44 and a #555; both photographed machines have two #555.

## Differences between machines

- One photographed machine has the front buttons in the order red, green, white, black. The manual and the others have red, pass (white), green, black.
- The right dome of the back panel is red in the photographs and green in the parts list.

## Firmware

L-3 is the production firmware. PA-7 is a prototype; no source describes a prototype machine with other parts.

## The retained table

It was not played for this record. Its script agrees with the manual and the ROM. It moves the ramp's switch without the ramp's travel, binds no wheel flashers and
writes no tilt. Seven rollovers under the ramps keep its coordinates, each confirmed by the manual's drawing.
