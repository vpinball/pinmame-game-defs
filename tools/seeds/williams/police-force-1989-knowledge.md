# Police Force (Williams, 1989)

Recreation notes for `williams.police-force.1989`, IPDB 1841, Williams model 573, a System 11B game released in August 1989. Sources: the
factory manual with its schematics, its amendment and Service Bulletin SS61, runs of five game ROMs, the retained VPW table and its script, the
instruction card, the sales flyer and photographs. `tools/curate_police_force.py` generates the definition from `tools/police_force_data.py`, and
`reports/spatial/williams/police-force-1989.md` lists every measurement. Every address and position is in the definition; this note explains how the parts work together.

Coverage: **author-ready - every controller address is named, every playfield device placed, and the mechanisms and the six ROM revisions described.**

## ROMs

The root driver is `polic_l4`, which the retained script runs. `polic_l2` and `polic_l3` are the earlier game ROMs; their coil, lamp and switch tests name every
address like L-4. `polic_g4` is the German game ROM. `polic_lx5` and `polic_lx5pi` are modifications from 2025 and 2026 with changed rules and texts for the same
boards: their tests call lamps 2, 41 and 53, coil 5, switch 23 and the vacant switch positions 28 and 29 by other names, while every step of a scripted game fires the same coils, motor and relays as on L-4.

## Layout

- **Left side.** A police car stands on a straight road along the left edge. Beside it are, from the rear, the top left eject hole, the Top Cop bullseye and three standup targets.
- **Top.** The City Jail sign with four windows hangs at the rear. Under it are the three G-U-N rollover lanes, which feed three jet bumpers.
- **Centre.** The entrance of the clear middle ramp, left of the centre line, and the middle bank of three drop targets.
- **Right side.** The right ramp, the top right eject hole under it, the right bank of three drop targets, the lower right eject hole, and the shooter lane with the Firing Range spinner.
- **Backbox.** An eight-digit jackpot display, sixteen alphanumeric characters, sixteen digits, the Hot Sheet lamps, and on top a light bar with two blue domes, POLICE and FORCE.

## Balls and trough

The game holds two balls and also plays with one. The outhole kicker (1) throws a drained ball into the trough, where the balls lie on 11 (right, next to be
served) and 12 (left). The feeder (22) puts the ball on 11 into the shooter lane. At power-up with an empty trough the ROM fires the eject holes, the
drop-target resets and the outhole kicker once each to look for balls. A recreation must start with 11 and 12 closed. The retained table closes both, but
its kicker named sw12 stands at the place of 11 and the other way round.

## Police car

- The car runs on a belt between Car Up (31) at the rear, below the jail, and Car Down (32) at the front. Output 15 turns the motor on, output 16 selects the direction: on is up, off is down.
- **Its rest position is down.** Start a recreation with the car at the front and 32 closed. With the car up at power-up and no answer to the motor, the ROM marks the car as faulty and no longer locks balls.
  The retained table starts with 31 closed and turns its car round at each end, without reading output 16.
- When a game starts the ROM drives the car up. It waits there for balls from the right ramp.
- The ROM stops the motor within 0.05 s after the end switch closes. It gives up after about 5.4 s, so the trip has to be shorter; the retained table takes 3 s.
- The old end switch has to open soon after the start: after about 0.5 s without a change the ROM reverses the relay for about 0.65 s and tries again.
- Four LEDs travel with the car, in two circuits (lamps 47 and 48): one yellow headlight and one red roof light each. Their recorded positions are those of the car at the front.

## Right ramp, diverter and locks

A ball up the right ramp passes the gate 34 and comes to a flap at the rear right corner.

- **In** (36 closed): the ball rolls behind the jail sign over 37 into the car. **Out** (36 open): it drops onto the wire ramp, passes 38 and comes back to the left return lane.
- Each pulse of the coil (3) moves a two-position cam one step, so the flap stays where it is between pulses. A recreation toggles the flap and switch 36 on every pulse.
- At power-up and for a new game the ROM pulses the coil until 36 is closed. After five pulses without success it reports "DIVERTER IN ERR.".

## Locks and Multi-Ball

1. The first ball over 37 is Lock 1, and the ROM serves the second ball.
2. The second ball over 37 is Lock 2. The ROM sends the diverter Out 0.19 s later and plays a light show of about 6 s.
3. It drives the car down. At the front the car releases both balls. About 2.4 s after the car has arrived the ROM drives it up again.
4. During Multi-Ball the lamp at the right ramp (6) is lit, and each ball over 38 spells a letter of P-O-L-I-C-E.

Adjustment 36 decides whether locked balls are released at the end of the game.

## The four criminals and the Jackpot

| Criminal | Arrested by | At large | In jail |
| --- | --- | --- | --- |
| Loan Shark | standup targets 17 to 19 | lamp 33 | lamp 37 |
| Machine Gun Croc | top left eject hole 24 | lamp 34 | lamp 38 |
| Drug Rat | middle drop targets 25 to 27 | lamp 35 | lamp 39 |
| Diamond Weasel | right drop targets 20 to 22 | lamp 36 | lamp 40 |

With all four in jail the JACKPOT lamp (41) is lit for 15 seconds (adjustment 34), and a shot up the right ramp in that time collects it. The jackpot display
shows the value. Completing G-U-N starts a countdown of 9 seconds in the run (adjustment 35), in which every target adds to it.

## Other shots

- **Firing Range.** The plunged ball turns a hanging spinning target with an opto (41). The lit figure beside the lane (lamps 42 to 46) is the value. The first pulse counts; later ones of the same ball changed nothing in the run.
- **Unlimited Million.** Consecutive shots up the middle ramp (45, then 46) raise its value from 10,000 to 150,000 (lamps 25 to 30); after that the ramp scores the Unlimited
  Million (lamp 31, flasher 30). The amendment sets the number of shots to five (adjustment 39).
- **Hot Sheet.** The right return lane (52) lights the top left eject hole (lamp 15) for one of the five awards that the lamps 1 to 5 show on the backglass.
- **Top Cop.** P-O-L-I-C-E (lamps 17 to 22) lights the bullseye 35 for 3,000,000 points.
- **Handcuff Bonus.** The lower right eject hole (23) scores and advances it.
- **Take Highest Score.** On the last ball, two consecutive shots up the right ramp add the highest score of the game to the player's own (lamp 53, flashers 9).

## Drop targets

Two banks of three with opto boards. Each target closes its switch when it falls. The ROM raises a completed bank about 0.6 s after the third target and pulses the coil once
more about 0.8 s later. With a bank held down from power-up the ROM did not fire its reset coil, so a recreation should start with the banks raised.

## Displays

The jackpot display and the sixteen digits share the same segment words: the high byte holds the jackpot segments and the low byte the digits, and the raw words of display 2 carry both. A
consumer that reads the raw words of display 2 has to mask them to the low byte, and take the jackpot from display 0.

## Illumination and flashers

- Output 10 turns the general illumination of the playfield **off** while it is on, output 11 that of the backbox. PinMAME types both as reversed bulb
  outputs, so the modulated level is already the brightness. The coin door lamps are always on.
- Twenty-two bulbs of the general illumination are on the playfield, three of them in the jet bumper caps.
- Outputs 25 to 28 each flash a lamp at one criminal on the playfield and another on the backglass. Output 29 flashes the JACKPOT insert, the rifle scope at the rear and two
  backglass bulbs; the Solenoid Table counts one playfield bulb there, but the wiring and the ROM's own test show two.
- Outputs 31 and 32 flash the two domes on top of the backbox, where lamps 63 and 64 are too.

## Coin switches

The cabinet has the right chute at 4 and the left one at 6, in the matrix, the switch list and the ROM's own names alike. A domestic game has no centre chute (5).

## Flippers and slingshots

The two flippers are fired by the cabinet buttons through the flipper circuit, not by the ROM. A consumer writes the buttons at public 82 (right) and 84 (left); PinMAME copies them to
the lane-change switches 57 and 58 and publishes its own flipper outputs 45 to 48 while the game-on enable (23) is set. The left slingshot is switch 63 and the right one 64; the
retained script pulses them the other way round.
