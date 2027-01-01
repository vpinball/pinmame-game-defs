# Jokerz! (Williams, 1988)

Recreation notes for `williams.jokerz.1988`, IPDB 1308, Williams model 567, a System 11B game released in December 1988. Sources: the
factory manual with its schematics, runs of the L-6 and L-3 ROMs, the retained VPW table and its script, the sales flyer and owners'
photographs. `tools/curate_jokerz.py` generates the definition from `tools/jokerz_data.py`, and `reports/spatial/williams/jokerz-1988.md` lists every
measurement. Every address and position is in the definition; this note explains how the parts work together.

Coverage: **author-ready - every controller address is named, every playfield device placed, and the mechanisms and the three ROM revisions described.**

## ROMs

The root driver is `jokrz_l6`, which the retained script runs. `jokrz_l3` is the earlier game ROM, and its coil, lamp and switch tests name every
address like L-6. `jokrz_g4` is the German game ROM (L-3's U26 with another U27). All three use the same sound ROMs and the same hardware.

## Layout

- **Top.** The left ramp and the right ramp (behind the spinner) lead to a clear upper playfield at the rear. Under it are the three B-E-T
  rollover lanes, which feed three jet bumpers.
- **Left side.** From the rear: the Top Left Kicker's pocket, the top left bank of three drop targets, the bottom left bank, and the two-ball lock
  above the return lanes. The clear centre ramp curls from the middle of the playfield to this lock.
- **Centre.** A motorized drawbridge ramp with two flasher domes, the Raise Ramp target behind it, the four card suits beside it and the JACKPOT
  insert in front of it.
- **Right side.** The Draw Poker eject hole at the top, the spinner, the bottom right bank and the shooter lane.
- **Backbox.** The Draw Poker card wheel, eight Jackpot lamps from 0.5 to 4.0 Million and two rows of sixteen alphanumeric characters.

## Balls and trough

The game has three balls. The outhole kicker throws a drained ball into the trough, where the balls lie on switches 11 (right), 12 and 13. Ball Release
puts the ball on 11 into the shooter lane. At power-up with an empty trough the ROM fires the outhole kicker, the lock kicker, the
top left kicker and the top right eject once each to look for balls; with 11 to 13 closed it does not. A recreation must therefore start with the
trough switches closed.

## Centre drawbridge ramp

- Output 15 is a plain on/off motor drive. The motor works a cam and a lift arm and turns in one direction, so it raises the ramp and, if it keeps turning, lowers it again.
- Ramp Up (15) and Ramp Down (16) tell the ROM where the ramp is. Lowered, 16 is closed; raised, 15 is closed; in between, both are open.
- Lowered, the ramp lies level with the playfield, and a ball rolls over it onto the Raise Ramp target (52) behind it. A hit there raises the ramp.
  Raised, its rear end meets the fixed part of the centre ramp, and a shot up it goes round to the lock at the left.
- In the gameplay run the motor started within 0.1 s of a hit on 52 and stopped within 0.1 s of Ramp Up. After the first locked ball it lowered the ramp again.
- At power-up the ROM always starts the motor, even with the ramp down, and stops it after a ramp switch has changed, or after about 22 s. A recreation
  that moves the ramp while output 15 is on and reports both switches satisfies this.
- The manual's switch drawing has the callouts of 15 and 16 the wrong way round. Ramp Up sits at the front of the opening beside the hinge, Ramp Down at the rear.

## Lock and Multi-Ball

The first ball up the raised ramp rests on 45, and the ROM lowers the ramp and serves another ball. The second ball rests behind it on 46 and starts
two-ball Multi-Ball: one pulse of the Bottom Left Locking Kicker (7) throws both balls back. During Multi-Ball the ramp can be raised again for the
JACKPOT, whose value the eight backglass lamps show (0.5 to 4.0 Million). The four suit lamps belong to it. Adjustment 42 decides whether a locked ball stays from
game to game and when the ramp lowers itself, adjustment 43 whether the ramp stays up between Jackpots.

## Draw Poker wheel

A ball in the top right eject hole starts the wheel behind the backglass. It is a stepper motor with two drive outputs, 13 and 14, whose levels set the
motor's phase, and an opto that reports the home position at 59. The manual counts 200 steps per turn. The retained script uses a stepper mech with 14 and
13 as its two inputs, 200 steps and the home switch over half a turn on its VR wheel. The factory test shows "H" while 59 is 0, and the manual says that "H" means home switch open or
opto interrupted. In the gameplay run, where 59 stayed at 0, the ROM held both outputs on for 0.82 s, showed its award and fired the eject 7.5 s after the ball
arrived. The wheel's four flashers are output 11.

## Drop targets

Three banks of three with opto boards. Each target closes its switch when it falls. The ROM raises a completed bank about 0.55 s after the third target and pulses the coil once
more about 0.8 s later. Dropping all nine lights the Million shot: the display counts the seconds down (adjustment 33), and completing any one bank in that time
collects it. With a bank held down from power-up the ROM did not fire its reset coil, so a recreation should start with the banks raised.

## Upper playfield and rules around it

- Five lanes cross the clear upper playfield, from left to right Ace, King, Queen, Jack and Ten (28 to 32). The cards are printed on it in that order.
- The flyer gives 100,000 points and the Table Bonus for completing them; the bells (lamps 36 to 40) count towards Special.
- The flyer also names a ball shooter skill shot with a Wild Card bonus of up to a million points.
- Double Yer Score: at the start of the last ball each player may double the score collected so far, once, within a time that gets shorter as the score rises (adjustment 35).

## Illumination and flashers

- Output 10 turns the general illumination of the playfield and the insert board **off** while it is on, through one relay for each. PinMAME types it as a reversed bulb
  output, so its modulated level is already the brightness. The coin door lamps are always on.
- Thirty bulbs of the general illumination are on the playfield, three of them in the jet bumper caps. They share one output, so a recreation dims them together.
- Outputs 25 to 28 each flash a tube at the rear of the upper playfield and letters of the name on the backglass; 30 to 32 each flash a dome above a drop-target bank
  and the top, middle or lower Jokers on the backglass. Output 9 flashes both domes on the centre ramp and the backglass JACKPOT; 22 two bulbs beside the ramp opening; 29 and 11 only
  backbox bulbs.
- Lamps 51 to 56 light the upper playfield's front edge and are separate matrix lamps, not general illumination.

## Coin switches

The Switch-Matrix Table prints the left chute at 4 and the right one at 6. The switch parts list, the cabinet wiring and the ROM's own names have them the other way round, and
the definition follows those three.

## Flippers

The two flippers are fired by the cabinet buttons through the flipper circuit, not by the ROM. A consumer writes the buttons at public 82 (right) and 84 (left); PinMAME copies them to
the lane-change switches 57 and 58 and publishes its own flipper outputs 45 to 48 while the game-on enable (23) is set.
