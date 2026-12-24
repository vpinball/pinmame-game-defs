# Jungle Lord (Williams, 1981)

Coverage remains **partial**, for one reason, the placement of a few parts:

- Which of the lamp numbers 24, 32, 38, 47 and 48 feeds which of the six sockets that light the
  mini-field is only partly readable from the photographs.
- Two sideways bulbs at the rear right of the upper playfield and the buzzer below the lower one are
  located to about .03, without a photograph that settles them.

## Identity

Williams game 503, IPDB 1338, OPDB `G5nkY-MDv88`, System 7, four players, February 1981, 6,000
units. It is the second of four split-level System 7 games, with four flippers and two balls. About
100 early machines had a red cabinet; later ones are blue. Art details changed between the two runs,
the hardware did not.

Six PinMAME drivers belong to this machine:

- `jngld_l2`: the factory L-2 set. Its game identification reads `2503 2`; the booklet prints `2503
  1`.
- `jngld_l1`: the factory L-1 set. In the switch test, a game and Multi-Ball it fires the same coils
  in the same order as L-2. In the turnaround run it makes one serve attempt fewer.
- `jngld_nt` (2013), `jngld_ntl2b`, `jngld_ntl2` and `jngld_ntl3`: the New Tricks home ROM and its
  later versions. They replace two game ROMs on an unchanged machine. See the last section.

## Controller

`INITGAMEFULL(jngld,s7_dispS7,0,0,13982, 12,28,40,0,0,0)`. Switches and lamps number `(column - 1) *
8 + row`, and printed numbers equal public addresses.

- Every matrix contact is normally open and reads 1 when closed. Drop targets close while **down**.
- Drive flipper button 82 (right) and 84 (left). PinMAME copies neither into a matrix switch.
- Solenoids 17, 18 and 19 are the slingshots. PinMAME fires them itself from switches 12, 28 and 40
  while game-on 25 is set. A table must not also fire them from the switch.
- The ROM drives 20, 21 and 22, but they too need game-on 25.
- 45/46 (right) and 47/48 (left) are PinMAME's own flipper states.
- 23 and 24 have no load. The solenoid test sweeps them.
- The CPU board's two DIP banks and its Enter button sit in a part its drawing marks NOT USED. Every
  adjustment is made with Advance and Auto-Up/Manual-Down.

Player displays 1-4 are controller indices 2, 3, 0 and 1. Ball in play is 4/5 and credits 6/7.

## Two balls and the ball ramp

At rest both balls lie on the ball ramp under the apron, on switches 9 (exit) and 10 (behind it). A
game does not start without two balls on the ramp or shooter switches.

- Serve: coil 2 throws the ball on 9 into the shooter lane (switch 43). The ball on 10 rolls to 9.
- The plunged ball passes the entry gate (switch 44) onto the upper playfield.
- Drain: the ball rests in the outhole (42) and coil 1 kicks it onto the ramp.

At a game start the ROM sets 25, then pulses 14, 11, 4, 5 and 2: the 5-bank drops, its third target
rises, both 3-banks rise and the ball is served.

## Ways between the playfields

The parts supplement's photograph of the bare upper playfield (printed page 12) shows three ramps
between the levels, at the left, the center and the right. The right one has the lower eject hole at
its top, with a deflector beside the hole. The upper eject hole is in the rear right corner. The
features sheet sends the ball "up the ramp into the eject hole" for the extra kick, by the red arrow
at the bottom of the right ramp.

The plunger lane at the far right is a separate way up. The retained table does not model its rise:
a ball that reaches the kicker `UpperEnter` in that lane is destroyed and a new one starts from
`UpperExit` at the rear right. That is a shortcut of the table, not a part of the machine.

## Mini-field

A small ball stays captive in the upper left corner, in front of kicker 20. A ball in either eject
hole starts it, unless Lock lamp 45 is flashing:

1. Special relay 3 comes on and the general illumination goes out, except during Multi-Ball. The
   mini-field row lights.
2. Coil 20 kicks the mini-ball. It rolls down one of the lanes L, O, R, D (switches 13-16).
3. The lane switch lights its letter and scores 5,000. A letter already lit sounds buzzer 6 twice.
4. Relay 3 drops and coil 7 (lower hole) or 8 (upper hole) kicks the ball out.

If no lane switch closes, coil 20 kicks again about four seconds later. If that kick closes none
either, the ball is released about four seconds later without a letter. Both holes do this. Rollover
4 lights Extra Kick 44, and the next visit to the lower hole gives two kicks. The corpus script lets
the lanes come up at 30, 30, 20 and 20 percent for L, O, R and D.

## Multi-Ball

- L-O-R-D completed by a 3-bank flashes Lock lamp 45, and the next eject hole starts Multi-Ball.
  Completed by the mini-ball, it starts at once.
- A ball that is locked this way starts no mini-ball. The illumination goes out for about ten
  seconds and bell 15 rings. Then coils 4, 5 and 2 raise the 3-banks and serve the second ball.
- The locked ball stays while the second one rests on switch 43. It is kicked out within a second
  after switch 44 closes. While the count runs it also leaves without 44, about seven and a half
  seconds after the second ball has left 43. Both holes do this.
- The ball-in-play display counts down 35 seconds (adjustment 31). After an ordinary plunge the first
  step comes about one and a half seconds after switch 44 closes. With the second ball left on switch
  43 the count starts by itself, about nine and a half seconds after that ball arrived, although the
  first ball is still locked. In one run, with the ball in the lower hole, it ran out that way: the
  locked ball still waited, and left
  when the second one was plunged and closed 44.
- Later in Multi-Ball the count stands still while the mini-ball plays for a ball in an eject hole.
- With one ball drained and time left, the features sheet says, a shot to an eject hole serves the
  drained ball again. No run tries this.
- If both balls drain while the count runs, one is served again and the count goes on. The ball number
  does not advance.
- When the count runs out, both 3-banks are raised, buzzer 6 sounds for two seconds and the display
  shows the ball number again.
- L-O-R-D completed again during Multi-Ball awards the special, lamp 28.

## Drop targets

**5-bank.** Coils 9-13 each raise one target and coil 14 drops all five. The first pass has one
target, then two, three, four and five. In the runs the passes were 3; 2 and 4; 1, 3 and 5; 1, 2, 4
and 5; all five. Each hit scores 10,000. After the fifth pass Double-Trouble begins. One random
target rises and stays up until it is hit for 10,000. Lamp 46 then lights, and random targets rise
one at a time, and each must be hit before coil 14 takes it back, after 5 seconds in the run. Each
hit doubles the value, up to 160,000; a miss starts again at 10,000. Adjustment 33 sets the time to
hit a target and 34 the pause after a miss. A ball in an eject hole stops the time, and lamp 46 is
dark until the mini-ball closes a lane switch.

The 5-bank remembers its place from ball to ball. In one run a ball was lost with target 2 of the
pair 2 and 4 down: before the next serve 14 dropped the bank and 12 raised only target 4. In another
a ball was lost in Double-Trouble: the bank stayed down until the next ball closed switch 44. Then
one target rose, stayed up for the ten seconds it was left alone, and the next came after its hit.

**3-banks.** Coil 4 raises the left bank and coil 5 the right one. The first target starts lamp 29
or 25 flashing. Completing the bank in time awards five bonus advances and spots a letter. Two
adjustments limit the spotting: 32 at 00 stops it during Multi-Ball, and 35 at 01 for the last
letter. Runs confirm both, and that at factory settings a bank spots a letter in both cases. If the
lamp goes out first, the bank is raised. Every target adds one unit of magnet time on its side. Both
banks are also raised before every new ball, a ball returned by a drain shield and the second
Multi-Ball ball, and when the Multi-Ball count runs out, but not when a drained ball is returned during Multi-Ball.

## Magna-Save

Each side has a red button forward of the flipper button (49 right, 50 left), five lamps (8-12
right, 39-43 left) and an electromagnet below the playfield. While lamps are lit, holding the button
closes relay 22 (right) or 21 (left), and the lamps go out as the time is used. Drive 49 and 50; do
not switch the magnets from the keys.

## Turnaround, bonus and drain shield

The turnaround at the left is a U-shaped lane with rollover 24 at its lower end and 32 at its upper
end. The order tells the ROM the direction.

- From the left (24, then 32): lights a drain shield.
- From the right (32, then 24): 16,000. For a time after rollover 4 or 5 it advances the multiplier
  instead: 2X, 3X, 5X, 10X (lamps 61-64), while lamp 31 flashes. With 10X made, rollover 4 or 5
  flashes the amber arrow 30 instead, and the shot lights a drain shield: the left one first, then
  the right one.
- Lamps 22 and 23 are the left and right drain shield. A ball lost through a lit lane drops game-on
  25 and the illumination, returns to the ramp by coil 1, and is served again.
- Bonus runs from 1,000 to 39,000 on lamps 49-60. In the run a bonus of 11,000 at 10X added 110,000.
- 1, 2, 3 (targets 17-19), 4 and 5 (rollovers 20 and 21) together light 2X Scoring 26.

The ROM keeps these from ball to ball, says the booklet: the L-O-R-D letters, the magnet lamps
(adjustment 37), the drain shields, the lit lock and the 5-bank sequence. 2X Scoring and the bonus
multiplier end with the ball.

The booklet names lamp 30 Loop Spots Letter. In the runs it spots a drain shield, as the February
1981 features sheet describes.

## General illumination and tilt

Relay 3 stands on the power supply board. Its contact is closed at rest and carries all four
strings: upper playfield, lower playfield, backbox and coin door. **Energizing 3 turns the light
off.** The photographs show 14 bulbs on the lower playfield and 15 on the upper one. No factory
source prints a count.

The first two closures of the plumb bob (1) or the playfield tilt (41) blink relay 3; the third
tilts. The ball-roll tilt (2) tilts at once. A tilt drops 25 and holds 3 on until the next serve.

## Flippers

Each button has two contacts, one per flipper of its side. The upper coil gets its supply from the
tap of the lower coil. At rest the lower flipper's end-of-stroke contact shorts that tap to the
button's ground, so the upper coil has no voltage across it. It starts when the contact opens, near
the end of the lower flipper's stroke. PinMAME models none of this. Both flippers of a side can
follow one output, with a short delay for the upper one.

## Where the sources disagree

None of these changes how to recreate the machine:

- **Special relay.** The power sheet labels its driver `SOL.11 (Q35)`. Table 4, the ROM and the
  script put it on 3 (Q19); 11 raises 5-bank target 3.
- **Connector pins.** The solenoid sheet draws the mini-ball kicker at 2J12-5; Table 4 and the
  driver board's logic sheet have pin 6. The sheet and Table 4 also give different 8P6 pins for the
  lower flippers and for the left and right slingshot switches, and the cabinet sheet gives other
  8P3 pins for all four flipper leads.
- **Adjustment 32.** The booklet prints 00 as conservative and 01 as moderate, the features sheet
  the other way round. The runs agree with the booklet.
- **Part numbers.** The parts supplement and Table 4 print different numbers for the magnets, their
  relays and the buzzer.
- **Special award.** The adjustment table prints factory setting 01, a bonus ball. The features page
  says the special awards one credit, and at factory settings the run added a credit.
- **Retained table 1.05.** It leaves solenoid 3 and switches 45-47 unbound and dims its light from
  the eject holes. The 2.01 script binds 3.

## Mini-field lamps and the New Tricks ROMs

Six bulbs stand in one row below the mini-field plastic. Lamp 24 has two, and 32, 38, 47 and 48 one
each. In every retained run the factory ROMs switch all five numbers together, so with them any
pairing looks the same.

The wires on the sockets differ, and five owner photographs of the wired underside show parts of
them. Counted from the player's left, the clearest one has YEL-GRN and RED-BLU at socket 4, RED-VIO
at 5 and YEL-BLU at 6; another has yellow with an orange tinge at 1. With the matrix that makes 1 a
bulb of 24, 4 lamp 38, 5 lamp 47 and 6 lamp 48. The cable hides most solder joints, and at sockets 2 and 3 no stripe can be read, so either
may be the second bulb of 24 and the other lamp 32. The record places 24 on 1 and 2 and the others
in ascending order on 3 to 6, as candidates.

The 2013 home ROM uses some of them as signals. Its author writes that "the mini-playfield
(bagatelle) lights do not work as before" and suggests replacing the bulbs with a strip on the one
lamp that still flashes. In the runs of `jngld_nt`:

- 47 lights at the game start and 48 joins it when the entry switch 44 closes. Both go out about two
  seconds later.
- 48 lights for a time after a turnaround from the right.
- 38 alone lights with the mini-ball during Multi-Ball.

The three later sets run on the same unchanged machine: each replaces the same two game ROMs, so no
switch, lamp, coil or part differs. They are not in the ROM library and were not run. What their
author and PinMAME say about them:

- `jngld_ntl2b` is revision 23. No text describes it.
- `jngld_ntl2` fixes "a couple of light problems", says PinMAME's source.
- `jngld_ntl3` has a manual (2513 L33). It adds a 500K jackpot for locking the second ball while the
  mini-ball runs and keeps L-O-R-D progress between Multi-Balls. The Multi-Ball special can be set
  to award an extra ball. Adjustment 32 adds others: 0 none; 1 lit in the lower eject hole after 2,
  5 and 8 completions of 1-2-3-4-5; 2 one more with the third drain shield, which also turns the
  shields off; 3 one more lit in the lower eject hole when Double-Trouble is enabled. The extra
  kick, the buzzer tune and adjustments 35 and 36 are gone, and lamp 44 shows an extra ball in the
  lower eject hole. The entry switch 44 must work. The manual does not mention the mini-field lamps.

## Runtime evidence

Nine runs of `jngld_l2` on the `46e1a01a` LibPinMAME build: first power-up, solenoid test, switch
test, coin audits, a game, Multi-Ball, the turnaround, Double-Trouble, and tilts and credits. The
compact record is `evidence/runtime/system-7/jungle-lord-1981.json`. Ten later runs settle single
rules: the 5-bank's memory, Double-Trouble across a drain, the shot with 10X made, missed lanes and
locks in both eject holes, and adjustments 32 and 35. Their record is
`evidence/runtime/system-7/jungle-lord-1981-rules.json`. Five of the scenarios were repeated on
`jngld_l1` and `jngld_nt`; the comparison is
`tools/seeds/williams/jungle-lord-1981-variant-runs.json`.

## What would complete this record

- The lamp number of each socket in the mini-field row, above all of sockets 2 and 3. A photograph of
  the row from below with the cable held aside, or an owner's look at it, settles it by the two wires
  on each: 24 YEL-ORN and RED-GRY, 32 YEL-BLK and RED-GRY, 38 YEL-GRN and RED-BLU, 47 YEL-BLU and
  RED-VIO, 48 YEL-BLU and RED-GRY.
- A photograph from straight above the rear right corner of the upper playfield with the plastics off,
  for the bulb on the rear wall and the rear one on the right wall.
- A photograph of the lower playfield's underside that shows parts on all sides of the buzzer.

Runs of `jngld_ntl2b`, `jngld_ntl2` and `jngld_ntl3` would show how they use the mini-field lamps.
