# RollerCoaster Tycoon (Stern, 2002)

Coverage: **author ready**. Every I/O address, controller binding, polarity, wiring detail, mechanism, driver variant and
playfield position is reconciled with its sources. No conflict is open.

## Identity and evidence

Stern's Whitestar machine of August 2002, model 78, IPDB 4536, OPDB `Grybw-M5R0n`, designed by Pat Lawlor.

The nineteen drivers of pinned PinMAME (`46e1a01a`) run on identical hardware: `rctycn` (7.02), `rct701`, `rct600` and `rct400`, each in English and with
French, German, Italian and Spanish display ROMs, except that 6.00 has no German one. The display ROMs of all four versions hold the same 64 switch,
80 lamp and 35 coil names.

- The Stern game manual (188 pages) settles construction, wiring, parts and the factory location drawings.
- Eleven harness runs of `rctycn` and one of `rct400` settle runtime behavior. The ROM's own service tests name every coil, lamp and switch, and they
  agree with the manual's tables.
- Two retained tables, by JPSalas and by the VPW team, supply coordinates and corroborate the bindings, apart from the defects listed below.
- Pinned PinMAME settles the address topology. Photographs of several machines and of a bare playfield confirm positions.

## Addresses a table author needs to know

- **Flippers.** There are four. Bind the lower left flipper to public 48 and the lower right to 46; 47 and 45 are their drive states, not second coils. The
  upper left mini flipper is a plain solenoid at public 13, the upper right flipper one at public 14.
- **Flipper buttons.** The left button (84) drives both left flippers. The right button is double-stacked: half-way it closes public 82 (lower flipper), all the
  way also public 88 (upper flipper). In the runs 82 alone never fired 14, and 88 alone fired only 14. `sega.vbs` has no constant for 88; its
  staged right key writes 81, which is an end-of-stroke input here. A table must write 88 itself. With a single-stage key, write 82 and 88 together.
- **End-of-stroke inputs 81 and 83.** PinMAME overwrites them from the flipper outputs. Do not write them.
- **Public 15** is PinMAME's game-on state, not transistor Q15. Only the five 7.02 drivers, whose names begin with `rctycn`, publish it. A table that waits
  for 15 to enable its flippers has dead flippers with the other fourteen.
- **Trough optos 14 and 15** are 1 while a ball blocks the beam. Keep 15 at 0 except while two balls are stacked at the up-kicker. Held at 1 with a full
  trough, it makes the ROM fire the up-kicker again and again.
- **Sweeper opto 38** is also 1 while a ball blocks the beam, and rests at 0. Both retained tables set it to 1 at the start, a leftover without effect.
- **Wheel opto 20** gives 12 pulses for each turn of the Scrambled Eggs wheel.
- **Ghost switch 36** is 1 while the ghost hangs down in front of the centre ramp and 0 while it is latched up.
- **Start state.** Four balls close 11, 12, 13 and 14, the ghost is down (36 at 1), all drop targets are up (30, 31, 32 and 39 at 0) and -3 (memory protect, coin door closed) is 1. At
  power-up and again at the start of a game the ROM resets both banks and then drops the middle target 31 with Q6.
- **Lamp 78** lights two bulbs under the troll's head. Lamp 79 and flasher 27 light the same insert, 5000 WHEN FLASHING, from two sockets.
- **General illumination** is one relay at public 0, 9 for on and 0 for off. It switches 26 playfield sockets and two in the coin door.
- **No knocker.** Adjustment 29 sets the volume of a knocker sound; there is no coil.
- **UK options.** The two outlane posts (33 and 35), the centre post (34) and the two extra cabinet buttons (1 and 8) were fitted on UK games only. PinMAME publishes
  33-35 for every driver, but they idle at 1 and do not show these coils. A table of any other version leaves them out.
- **Optional parts.** The coin meter (24) and the tournament button with its lamp (53 and 80).

## The ramp enter sign

The sign over the entrances of The Flying Ghosts and The Flying Turns has a display of 21 columns by 5 rows, built from three 5x7 blocks lying on their sides. It
has one color, and each dot is on or off. PinMAME describes it as display 1 beside the 128x32 display 0.

LibPinMAME announces display 1 but delivered no frame for it. The dots reach other consumers in two ways: PinMAME submits them as frames to the Controller Plugin API,
and VPinMAME gets them as segment data. There, `ChangedLEDs` numbers 0 to 20 are the columns from left to right, and every second bit of the value is one dot of
the column, from the bottom up. A host that only uses LibPinMAME's display callback shows an empty sign.

The sign also carries the domes of flashers 31 (clear), 30 (yellow) and 29 (red), from left to right, and lamp 48, START FUN.

## Ball paths and mechanisms

**Trough and launch.** Balls rest on roller switches 11, 12 and 13 and in front of opto 14. Q1 lifts the ball at 14 into the shooter lane (16). The player uses
the plunger or the ROM fires the auto launch Q2. A full plunge runs up the right orbit over 37 into the top arch. The ROM raises the up post Q20 at the arch's left end
when 16 opens; the post stops the ball, which drops into the top lanes A, B and C (25-27) and on to the three bumpers. A short plunge falls into the
kiosk hole at the right edge, and one in between comes down behind the sweeper target.

**The Chicago Loop (left ramp).** A metal loop takes the ball through gate 23 to the left edge, and a plastic ramp takes it to the front. There diverter Q25 decides:

- At rest the ball drops into the lockup lane. The ROM leaves Q25 at rest while the lock is lit and no ball is locked; lamps 14 and 34 flash then.
- Energized it goes to the left return lane (58). The ROM energizes Q25 0.1 to 0.2 s after 23 while the lock is dark, and also when a ball is already locked.

**Lockup and multiball.** The lockup is the outermost lane on the left. A ball in it rests on 43 against the laser kick Q3; 42 is the place behind it. In the runs:

- With the lock lit, a ball on 43 brought BALL 1 LOCKED, and the ROM served another from the trough about 1 s later.
- The next shot through 23 counted as BALL 2 LOCKED, but the ROM energized Q25, so that ball came back into play. Only one ball stays in the lane.
- The right ramp (35) then started multiball. The ROM played the animation for 11 s, threw the locked ball out with Q3 and served a third ball.
- The Rocket's wire ramp ends in the lockup too. With a ball locked there, the ROM fired Q3 about 2 s after Q7, before the ball from the Rocket arrived.
- With both 42 and 43 closed the ROM emptied the lane by itself, one stroke of Q3 for each ball, and multiball began.
- With no game on, the ROM empties the lane. In the Switch Test Q3 fired about every 0.7 s while 42 or 43 was closed, so a table must let the kick take the ball out.

**The Flying Ghosts (centre ramp).** A ghost on a gate hangs in front of the entrance. A ball pushes it up until a latch holds it, which opens 36. Q19 pulls the latch
and drops the ghost again; the ROM does that within 0.1 s of a hit on the narrow target 40, and during Boo Time also about 0.4 s after the ramp had been made (34). No coil lifts the ghost. Behind
it the ramp bends through gate 34 and runs past the troll into the blue wire ramp, which ends at the right return lane. A second run of the same plastic follows the rear edge through gate 33 to the left ramp. Nothing
switches between the two; no retained source says which balls take the second run.

**The Flying Turns (right ramp).** The ball passes gate 35 and comes to diverter Q26. Energized, it goes onto the red wire ramp, which crosses to the left side; the ROM does this for about 3 s after 35 in
ordinary play. At rest it drops into the shooter lane, which happened when 35 started multiball.

**The Rocket.** Three drop targets (30-32) stand in front of an up-kicker. Q12 raises all three. The one trip coil Q6 sits behind the middle target and drops that one alone, which
opens the way. A ball on the up-kicker closes 52 and Q7 throws it through a lift tube onto the yellow wire ramp, which leads down the right side and across the apron into the lockup.

**Sweeper target (Maintenance Man).** One drop target in front of the right orbit lane. Q4 raises it about 1.7 s after a hit has closed 39. Opto 38 looks across the lane behind it. A ball that strikes the standing target
from behind closes 38 alone, which starts the lit FUN mode. During that mode the ROM can drop the target with Q5.

**Kiosk scoop.** The scoop (47, Q8) at the right has its own mouth, and the kiosk hole above it leads there as well through a trough under the board, past 48.

**Troll.** Q28 shakes the troll in its tank for about 0.9 s when a ball hits the blue target 28 or the red target 29 in front of it.

**Scrambled Eggs wheel.** A free-spinning disc in the left half. Only the ball turns it.

**Mini flipper.** A ball that comes over 21 reaches the upper left mini flipper, which aims across the board at the EAT targets 44-46 above the scoop. Target 22 stands in front of its lane.

**Flippers.** One coil each: 22-1080 for the lower ones, 25-1400 for the mini flipper, 25-1600 for the upper right one. The CPU applies 50v DC for 40 ms, then 1 ms every 12 ms. The lower flippers have an
end-of-stroke switch that repeats the 40 ms pulse if a ball pushes the bat back; the upper ones have none.

**Tilt.** The second closure of 56 tilted the game at the default setting: the general illumination went off, the flippers died and, with driver `rctycn`, public 15 fell.

## Rules in short

- Each ride has a red, a yellow and a green light. Shooting at the ride takes it from red to green, which opens it. Open rides light the lock.
- In multiball the flashing arrows of the opened rides score jackpots; the Rocket then scores the super jackpot.
- R-&-D adds FUN modes. START FUN is scored by a ball that hits the Maintenance Man from behind. The modes are Super Dunk, Power Ride, Toss Your Cookies, Dancing Digits, Spin and Bump, Puke and Dunk the Dummy. All of them
  played light Park Tycoon.
- E-A-T builds food stands. All stands, or enough guests in the park, light the extra ball.
- A-B-C raises the bonus multiplier; 6X lights the extra ball.
- Hits on the ghost spell G-H-O-S-T. The complete word starts Boo Time.

## Defects of the retained tables

- In both the upper flippers follow the lower ones instead of solenoids 13 and 14, and nothing writes 88.
- In the JPSalas table target 44 has no hit handler, and the display on the ramp sign is not read.

## Positions

Most parts stand at the centres of the two tables' objects where these agree with the factory drawings. Parts that the tables do not model, or model elsewhere, are measured on the drawings and on photographs of
a bare playfield. The spatial report lists every page, its controls and the check of each part.

Coils are placed where they act, not at their bodies: flipper coils at the bats' pivots, the auto launch at the shooter lane switch, diverters at their flaps. The ten bulbs of the back panel and the small display stand above the
board; they are located on photographs of two machines each.

Three bulbs of the general illumination sit in reflectors above the board that an owner can turn. Photographs of several machines settle their places:

- Reflector at the left edge of the playfield: a bulb in a reflector on a bracket beside the left plastic ramp, so it can be turned. It was measured on 2 machines, up to 0.003 apart; the limit is 0.025. The machines stand 0.009 (machine 198563), 0.006 (machine 222963) from the place (0.149657, 0.217974). So its own place counts. Over every lens that the photographs' controls allow it lies up to 0.011 from the placement with the two readers' own points, which decides, and up to 0.022 with all reads moved the worst way at once.
- Reflector at the top of the blue wire ramp: a bulb in a reflector on a bracket at the top of the blue wire ramp, so it can be turned. It was measured on 3 machines, up to 0.013 apart; the limit is 0.025. The place (0.53, 0.182) is the middle of these machines, and they stand 0.005 (machine 199719), 0.007 (machine 203966), 0.002 (machine 214886) from it. So its own place counts. Over every lens that the photographs' controls allow it lies up to 0.011 from the placement with the two readers' own points, which decides, and up to 0.042 with all reads moved the worst way at once, which is beyond the limit.
- Reflector on the Flying Turns entrance sign, above the Flying Ghosts sign: a bulb in a cone reflector on the back of the ramp sign, whose open end faces left, so it can be turned. It was measured on 2 machines, up to 0.006 apart by the second reader and 0.003 by the first; the limit is 0.025. The machines stand 0.003 (machine 203966), 0.006 (machine 222963) from the place (0.523754, 0.152205). Its height on machine 222963 is taken from machine 203966, which two photographs measure. So its own place counts. Over every lens that the photographs' controls allow it lies up to 0.010 from the placement with the two readers' own points, which decides, and up to 0.020 with all reads moved the worst way at once. At any height from 276 to 310 VPX units the machines are at most 0.015 apart and 0.019 from the placement, which is taken at 296.
