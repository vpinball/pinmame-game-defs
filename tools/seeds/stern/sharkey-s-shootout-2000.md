# Sharkey's Shootout (Stern, 2000)

Coverage: **author ready**. Every I/O address, controller binding, polarity, wiring detail, mechanism, driver variant and
playfield position is reconciled with its sources. No conflict is open.

## Identity and evidence

Stern's Whitestar machine of September 2000, model 72, IPDB 4492, OPDB `GRwv0-MJ99E`, designed by John Borg with concept and
software by Dwight Sullivan. IPDB calls the playfield an adaptation of Bally's 1981 *Eight Ball Deluxe*, which is a separate
machine with a separate record.

The five drivers of pinned PinMAME (`46e1a01a`) run on identical hardware: `shrkysht` (2.11 English), `shrky_fr`, `shrky_gr`
and `shrky_it` (the same 2.11 CPU ROM with French, German and Italian display ROMs) and `shrky207` (2.07 English).

- The Stern game manual (156-page scan) settles construction, wiring, parts and the factory location drawings.
- Fifteen harness runs of `shrkysht` and two of `shrky207` settle runtime behavior. The ROM's own service tests name every coil,
  lamp and switch, and they agree with the manual's tables.
- The retained table by freneticamnesic supplies most coordinates and corroborates the bindings, apart from the defects
  listed below.
- Pinned PinMAME settles the address topology.

## Addresses a table author needs to know

- **Flippers.** Bind the lower left flipper to public 48 and the lower right to 46. 47 and 45 are their drive states, not
  second coils. The upper left flipper is a plain solenoid at public 14.
- **Upper flipper button.** The left cabinet button is double-stacked. Half-way it closes public 84 (lower flipper), all the
  way also public 88 (upper flipper). In the runs 84 alone never fired 14, and 88 alone fired only 14. `sega.vbs` has no
  constant for 88; its staged-flipper key writes 83, and only while `vpmFlips.FlipperSolNumber(2)` is not 0; 83 is an
  end-of-stroke input here. A table must write 88 itself. With
  a single-stage key, write 84 and 88 together.
- **End-of-stroke inputs 81 and 83.** PinMAME overwrites them from the flipper outputs. Do not write them.
- **Public 15** is PinMAME's game-on state, not transistor Q15. Only `shrkysht` publishes it. A table that waits for 15 to
  enable its flippers has dead flippers with the other four drivers.
- **Posts 33, 34 and 35** hang on the solenoid expander board, which is standard on this game.
- **Trough optos 14 and 15** are 1 while a ball blocks the beam. Keep 15 at 0 except while two balls are stacked at the
  up-kicker: held at 1 with a full trough, it makes the ROM fire the up-kicker again and again.
- **Start state.** Four balls close 11, 12, 13 and 14. Set 9 (playfield glass), 10 (lockdown bar) and -3 (memory protect, coin
  door closed) to 1. The ROM also ran normally with 9 and 10 at 0.
- **General illumination** is one relay at public 0, 9 for on and 0 for off. It switches 36 playfield sockets, ten bulbs of the
  cabinet light board and two in the coin door.
- **Lamps 1-6** are LEDs on the apron arch, part of the optional tournament kit whose lit header stands above the backbox. 72 is the
  tournament button's lamp.

## Ball paths and mechanisms

**Trough and launch.** Balls rest on roller switches 11, 12 and 13 and in front of opto 14. Q1 lifts the ball at 14 into the
shooter lane (16). The player uses the plunger or the ROM fires the auto launch Q2. About 0.3 s after the ball has left the lane, the ROM raises
the post at the top of the left orbit (Q19) for about 1.7 s. The ball goes up the right side past 39 and 40, through the one-way gate, stops at the post and drops into the top lanes 46, 47
and 48. The post drops on time, with or without a top-lane hit. The middle lane 47 was worth 5,000,000 as the skill shot.

**Orbits.** The left orbit passes spinner 38, then 31, then the place of the post Q19. On the right two lanes lie side by side:

- The inner lane closes 32 and ends in the opening of the under-trough, so the ball goes past 43 to the Super VUK (44), which throws it
  out to the left towards the bumpers.
- The outer lane starts at the single drop target 24. With the target down the ball passes gate switch 39 and then 40, a one-way gate and
  the magnet Q12, in this order, and drops into the top lanes 46-48.

The one-way gate has no switch and stands in the orbit at about x 0.78, y 0.04. No source prints its direction. It must let balls through
from right to left, because launched balls and right orbit shots have to pass it to reach the top lanes, and by its name it stops
balls from the left. The magnet therefore holds a ball that is already past the gate and cannot roll back down the right orbit.

The post stands where the left lane and the top lanes part, so its effect depends on the side the ball comes from:

- Ball from the right, post up: it stops and drops into 46-48.
- Ball from the left, post up: it falls back down the left lane to the upper flipper. The game calls this Reverse English.
- Ball from the left, post down: it passes the post, and the one-way gate should turn it back towards 46-48. The rulesheet also speaks of
  balls that go all the way round from the left, though "just far enough" is enough for the game.

When the ROM raises the post, always for about 1.7 s:

- About 0.3 s after a launched ball has left the shooter lane. 39 and 40 do nothing during the launch.
- With 39 in ordinary play, together with a pulse of Q12. After a completed rack 39 pulsed only Q12.
- Within 0.1 s of spinner 38 while the Reverse English sign (lamp 56) is lit, that is flashing, before the ball reaches 31.
- About 0.9 s after 31 while the sign is dark; 38 does nothing then.
- After a completed rack, with 38 not closed, about 0.75 to 0.8 s after 31.

By default the ROM also uses the post to feed the upper flipper from the left orbit when a shot other than a lock or Trick Shot is lit on
the right orbit; adjustment 49 has seven settings for it.

**Left passage.** Switch 45, the sneak-in, is not a top lane. It is in a passage that leads from the bumper area under the left ramp into the
left orbit lane and so to the upper flipper. A ball gets there by a bounce or a nudge. The rulesheet says that it raises the bumper value.

**Seven-target bank.** Targets 1 to 7 close 17-23 while down. Q5 raises all of them, and Q25 to Q31 drop them one by one. The ROM
uses the single drops as a rule device: for a Trick Shot it raises the bank and drops five, which leaves two
adjacent targets standing, a random pair. Model each target with its own
drop coil. The six PAYOFF stand-up targets 25-30 are behind the bank.

**Single drop target.** Target 24 blocks the lane marked LOCK. Q6 raises it and Q4 drops it; it is down when a game starts. It is the target
of the Black Widow hurry-up: Q6 raises it, the value counts down from 10,000,000, and closing 24 collects it. In the runs the hurry-up
started when a ball went up the right orbit and on to 31. The rulesheet lights it that way and starts it with a left orbit shot. When down, its top is flush
with the playfield or slightly above it. Early games have assembly 500-6345-11 with a 23-1100 reset coil, later games 500-6440-01
with a 24-940.

**Super VUK and under-trough.** The up-kicker (44, Q3) is in the hole to the right of the bumpers. A metal under-trough brings balls
to it from an opening at the rear end of the inner right orbit lane (32) and closes 43 on the way. Pulse 43 before 44 for such a
ball: in the runs 43 made the ROM drop one of the seven targets. In normal play a ball that rests on 44 is kicked
out after about 2 s. When a rack has just been completed, the ROM first finishes its messages and fires about 7 s after 44 has closed, then again about once a
second while 44 stays closed; it reports a coil malfunction if the ball does not leave. A ball on 44 is not a lock. Locks are counted, not physical: in the runs 32 or 39 in the right orbit counted one each time on ball 1, and
the third started multiball, for which the ROM fired the trough coil Q1 repeatedly.

**Ramp and Mystery Ball.** The left ramp (enter 41, exit 42) leads along the back to a platform at the rear right with the
Mystery Ball. While the Mystery Ball is lit, 41 energizes the platform magnet Q13, the ball arrives past 42 and is held. The outer shell with the question mark is fixed; relay Q20
turns a dome inside it that carries the eight signs, until the chosen one stands behind the shell's window, and Q13 lets go about 1.4 s after the motor has stopped. Two bulbs on Q23 light it from inside.

Two wireforms lead off the platform. The left wire ramp starts at the front mouth, crosses the playfield below the bumpers and drops the
ball into the left return lane (58). The right wire ramp starts at the platform's right side and runs down to the right return lane (61). The
retained table's platform has the same two openings, with a dividing wall just in front of the magnet. There is no diverter; the magnet decides:

- A ball it does not catch continues to the right return lane.
- It catches a ramp shot while the Mystery Ball is lit and, by the rulesheet, the second of two ramp shots in a row.
- A ball it has caught normally goes to the left return lane after the release.
- One owner reports that a caught ball sometimes goes right instead, and only after a Mystery Millions award. Nothing explains it, so it is
  optional in a recreation.

The inner dome turns clockwise, seen from above, at 20 RPM, about 3 s per turn and 0.4 s per sign. Four optos read its cam; an opto is 1 while a
cam flag blocks it. Between two signs all four are 0. At game start the ROM runs the motor until a sign arrives; if none comes
within about 2 s, it stops the motor and the game goes on. In turning order:

| Sign | 33 | 34 | 35 | 36 |
| --- | --- | --- | --- | --- |
| Hurry Up | 1 | 0 | 0 | 0 |
| Post Save | 1 | 0 | 0 | 1 |
| Extra Ball | 0 | 0 | 0 | 1 |
| Multiball | 0 | 0 | 1 | 1 |
| Mystery | 0 | 0 | 1 | 0 |
| Jackpot | 0 | 1 | 1 | 0 |
| Prize Money | 0 | 1 | 0 | 0 |
| Mystery Millions | 1 | 1 | 0 | 0 |

**Post Save.** Two extra cabinet buttons sit under the flipper buttons. While Post Save is lit, the left one (1) raises the left
outlane post (33), the right one (8) the right outlane post (35), and both together the centre post (34) between the lower
flippers. All posts rise while energized and drop by spring. Adjustment 51 sets how long the feature stays lit (default 6 s);
adjustment 48 keeps it always available on UK games.

A ball can rest behind and to the right of the right outlane post. By the rulesheet the ROM raises that post (35) by itself after a short
while, which throws the ball into the shooter lane. A pulse on 35 without a button is therefore no fault. The rulesheet names three more
places where balls hang up: the return lane below the wire ramp, the upper right of the right orbit, and the space behind the Super VUK hole.

**Flippers.** Each flipper has one 23-1100 coil. The CPU applies 50v DC for 40 ms, then 1 ms every 12 ms. The lower flippers have an
end-of-stroke switch that repeats the 40 ms pulse if a ball pushes the bat back; the upper one has none.

**Tilt.** The second closure of 56 tilted the game at the default setting: public 15 and the general illumination went off and the
flippers died.

## Rules in short

- Beat all six opponents at 8 Ball or 9 Ball: five players, then the champion, Jeanette Lee. 8 Ball needs the seven targets in any order, then the 8 ball. 9 Ball
  needs them in order, then the 8 ball, then the 9 ball.
- After a win, the Trick Shot builds its value on the two roving drop targets; a flashing arrow collects it.
- P-A-Y-O-F-F awards Prize Money and lights Post Save. Collecting Prize Money lights Extra Ball.
- The LOCK shot starts Multiball. A left orbit shot starts the Black Widow hurry-up once it is lit.

## Defects of the retained table

- The slingshots write 26 and 27, which are PAYOFF targets, instead of 59 and 62.
- The right bumper pulses 49 instead of 50.
- The upper flipper follows the left flipper; solenoid 14 is not used and 88 is never written.
- The trough stack writes the lockdown switch 10 as a fifth ball position, and every trough kick pulses 15.
- Nothing writes the under-trough switch 43.
- The one-way gate stands to the left of the orbit magnet (x 0.643); the factory drawing has it to the right, at about 0.78.
- The Mystery Ball runs through its signs in the reverse of the ROM's order. The script only writes the opto states; it moves no
  dome.
- Flashers 8, 22 and 32 and lamp 24 draw nothing, general illumination ignores the relay, and lamps 1-6 are drawn along the back
  panel instead of on the apron arch.

## Positions

Switches, coils and most G.I. bulbs are at the table objects' centres. Parts that the table does not model, or models elsewhere, are measured
on the factory drawings. That includes the sockets of the insert lamps: the table's lights sit on the insert artwork, and the bulb is up to 0.03
away from them. 174 of the 193 positions agree with a factory drawing within 0.07 of the playfield's extent; the drawings do not show the parts
of the others singly. Each bumper's blade switch stands off its shaft, toward the rear for the left and
right bumper and toward the rear left for the bottom one, at the distance the assembly drawing gives; the ball closes it anywhere on the skirt. The Super VUK's switch sits at the left of its housing. A drop target's
switch is placed at its target, whose fall works it, as the arrows on the switch location drawing do. Number boxes cover the slingshots' blade switches on every location drawing: their distance from the coil comes from the
assembly drawing, and a photograph of the underside shows three of the four within 0.01 of the same places. Wires hide the fourth, the
rear switch of the right slingshot, which is placed like its counterpart on the left. The two Mystery Ball bulbs are
measured on the flash lamp drawing; the assembly drawing of the ball shows the same two. Its four optos (33 left, 34 front, 35
right, 36 rear of the shaft) are measured on the assembly drawing, which fits the outline on the coil drawing after a quarter turn, and the three sign bulbs 55, 56 and 64 are the bulbs the table draws. Coils are placed where they act, not at their bodies: the
flipper coils at the bats' pivots, the drop-target coils on their targets. The seven-target bank's reset coil hangs behind the bank between targets 4
and 5 and is placed on target 4. The spatial report lists the projected and measured positions.
