# Laser Cue (Williams, 1984)

Coverage is **author-ready**. Addresses, names, wiring, polarity, displays and mechanisms come from
the instruction manual, the pinned PinMAME source, seven retained runs of the `lsrcu_l2` ROM and the
known-working scripts. No location drawing of this game is known. The placements are measured on a
playfield picture that photographs of two bare boards confirm, or on photographs fitted to it, and
each is confirmed on another picture.

## Identity

Williams game 520, IPDB 1414, OPDB `GRvJV-MJ4bR`, System 7, four players. IPDB gives February 1984
and 2,800 units. PinMAME dates the ROM 1983. IPDB says the game was first named "World Hockey" and
reports a prototype with playing cards on the inserts instead of billiard balls. The only retained
factory document is the 12-page instruction manual `16-520-103` (March 16, 1984). It has no
schematics and no location drawings.

Two PinMAME drivers belong to this machine:

- `lsrcu_l2`: the factory L-2 set. The manual prints game identification `2520 1`; this ROM shows
  `2520 2`.
- `lsrcu_l3` (2016, "Neverending bell fix"): a community fix that replaces one game ROM. The
  hardware is the same. It has not been run here.

## Controller

`INITGAMEFULL(lsrcu,s7_dispS7,0,43,0, 41,19,18,17,0,0)`. Switches and lamps number
`(column - 1) * 8 + row`, and printed numbers equal public addresses.

- Every matrix contact is normally open and reads 1 when closed.
- Drive flipper button 82 (right) and 84 (left). PinMAME copies 82 into switch 43, Lane Change, and
  overwrites anything written to 43 directly.
- Solenoids 17-20 are special solenoids. PinMAME fires them itself from the scoring switches while
  game-on 25 is set: 17 from 41, 18 from 19, 19 from 18, 20 from 17. A table must not also fire
  them from the switch.
- 45/46 (right) and 47/48 (left) are PinMAME's own flipper states. The CPU does not drive flippers.
- DIP 9-24 and input -3 are generic Master Command inputs of the emulator. The manual makes every
  adjustment with Advance and Auto-Up/Manual-Down.

Player displays 1-4 are controller indices 2, 3, 0 and 1. Ball in play is 4/5 and credits 6/7.

## Drop targets

The bank has one coil per target and one for the whole bank. Coils 2-6 each **raise** one target.
Coil 7 **drops all five**. Barracora's factory table uses the same coil parts and calls them "Drop
Target Reset" and "Drop Target Bank Release"; the retained scripts and the ROM's firing order agree.

- Game start: 7, then 2, 3, 4, 5, 6.
- Fifth target down: 2-6 only. The bank is already down, so the ROM does not pulse 7.
- New ball, or a ball awarded by B-A-L-L or P-O-O-L: 7, then only the targets still needed. With
  ball 9 made it raises 3-6, and with ball 10 made too, 4-6.

Adjustment 34 limits how far back the bank resets at a new ball. The default stops at ball 3 or 11.

## Rules seen in the ROM

- **Ball sequence.** The ball targets must be hit in order, 1 to 8, and then 9 to 15 on targets 1 to
  7. The next ball flashes. In sequence, drop targets 1-5 score 5,000, 10,000, 15,000, 20,000 and
  25,000, and standups 6, 7 and 8 score 1,000 plus their lit value lamp.
- **Double ball.** At the factory setting of adjustment 32, targets 1-7 each make two balls in the
  first rack: 1 and 9, 2 and 10, up to 7 and 15. Target 8 makes only ball 8 and completes the rack.
  In later racks every target makes one ball.
- **Out of sequence.** A drop target hit out of order scores 100, makes no ball and is raised again
  by its own coil. The last ball made can be lost with it. With ball 4 flashing, a hit on target 5
  raises 5 and 3, and ball 3 (and 11) flashes again. The flyer states the same rule. With ball 1
  flashing, a hit on 2 only raises 2.
- **Rack.** All 15 balls complete a rack: the rack lamp (17, then 18, 19) comes on and Get Extra
  Ball 32 flashes. Ball target 8 then awards the extra ball. The backbox Shoot Again lamp 6 comes on
  with the award; the playfield lamp 48 follows, at the latest when the extra ball is served.
- **P-O-O-L.** The top lanes light 28-31. The right flipper button moves the lit letters one lane to
  the right; the left button does nothing. The flipper return lane lights a letter too. Each
  completion lights the next multiplier (9-16) and spots a B-A-L-L letter.
- **B-A-L-L.** Completing it awards the next ball and lights the spinner (24).
- **C-U-E.** Completing it scores the lit triangle value (57-60) and advances that value. The flyer
  adds that the 50,000 value also makes the next ball.
- **Special.** At x10 a special lights. In the run, left outlane 11 collected it: knocker 15 and one
  credit. Unlit, each outlane scores 10,000.
- **Bonus.** Balls made times the multiplier. Up to X5 carries over to the next ball by default.
- **Extra ball.** The ball-in-play display counts down 25 seconds while lamps 6 and 48 flash. A
  ball that drains before zero, without a tilt, is served again by coil 1 alone, without a bank
  reset. A tilt ends the extra ball at once. Adjustment 33 sets 15 to 40 seconds.

## Tilt and general illumination

The first two closures of the plumb bob (1) or the playfield tilt (32) are warnings, and the third
tilts. The ball-roll tilt (2) tilts at once. A tilt drops game-on 25, which stops the flippers,
jets and kicker until the next serve.

General illumination hangs on relay 11, on the power supply board. Its contact is closed at rest,
so the lamps are on by default and energizing 11 turns them off. On the playfield these are 28 lamps in
holes in the wood, most of them under plastics or posts, and the lamps in the caps of the three jet
bumpers. The table models the same 28. In the seven retained runs the L-2
ROM drives 11 **only in the solenoid test**. A static reading of the ROM found no direct call to 11,
but it did not resolve every computed call.

The tilt routine drives solenoid **8** instead: a pulse per warning, then held until the next serve.
The Solenoid Table prints 8 as Not Used and lists no part, so nothing in the factory table makes
the illumination go out on a tilt. A table that dims its lights on 8 adds something the factory
documents do not show. To check this on a real machine, run Test 02 steps 08 and 11 and see which
one turns the illumination off.

## Other outputs

- Bell 14 rings when a ball target is hit in sequence. It is a real bell with its own coil and stands in
  the cabinet, on the same board as the knocker.
- Coin lockout 16 is on whenever coins are accepted. It releases when a coin takes the credits over
  the maximum (30 by default).
- 9 and 10 pulse once when the first rack is completed, and 24 pulses just before 7. None has a
  load.

## Flippers, slingshot and leaf switches

There are four flippers: a lower pair, an upper right one above the lower right flipper, and an
upper left one at mid playfield. Their shafts pass the board at about (0.291, 0.845), (0.619, 0.845),
(0.775, 0.788) and (0.560, 0.382). The cabinet buttons switch both flippers of their side.

There is one slingshot, on the left. It has one kicker arm with a leaf switch on each side, both on
switch 41 in the table. No source shows which leaf feeds the matrix and which fires solenoid 17
directly. The matching rubber on the right has only the 10-point leaf switch 42 and no coil.

## Where the sources disagree

None of these changes how to recreate the machine:

- **Coin switches.** The Switch-Matrix Table prints 4 as Left Coin and 6 as Right Coin. The ROM's
  audits count 6 as the left chute and 4 as the right. The labels name the audited role, because it
  decides which coin settings apply. Which cabinet chute closes which switch is not settled, and a
  recreation does not depend on it.
- **Solenoid 19.** Its row prints driver pin `2P12-4`, the pin of row 18. Barracora's table prints
  2P12-3 for the same transistor and wire, and the record uses that.
- **Solenoid 21.** Its row prints `8P3-12`, the pin of row 12. The slot is unused.
- **Jet bumper names.** Solenoid 19 is "Right Jet Bumper" and its switch 18 is "Upper-Right Jet".
  They are the same bumper.
- **Table script.** The retained table's glow light `l44a` is bound to lamp 41 instead of 44. The
  older 2.0.0 script leaves solenoid 11 unbound because it is never called.

## Runtime evidence

Seven runs of `lsrcu_l2` on the `46e1a01a` LibPinMAME build: first power-up, solenoid test, switch
test, a scripted game, tilts and credits, the coin audits, and ball targets hit out of order. The compact record is
`evidence/runtime/system-7/laser-cue-1984.json`; the display readings it relies on are pinned in
`tools/seeds/williams/laser-cue-1984-display-readings.json`.

## Placements

The frame is the playfield picture of UnclePaulie's 3.0.2 table, which Redbone redrew from a weak image
found online. `reports/spatial/williams/laser-cue-1984.md` lists the pictures measured against it. A
builder should know:

- Each lamp is placed at its insert's opening in the board. The bulb stands in a socket below it.
- The spinner's sensor is placed at the hole through which its crank reaches the long leaf switch below
  the board. The blade hangs to the left of it.
- The leaf switches 15, 16 and 42 are placed at their holes behind the rubbers.
- The kicker's switch 41 and coil 17 are both placed at the slot of the kicker arm.
- The playfield tilt 32 is a weighted leaf switch below the board near the front left corner. It is
  placed at the foot that is screwed to the board. Its long blade points to the rear.
- The C-U-E targets stand in one long slot, and so do the five drop targets.
- The general-illumination positions are those of relay 11's playfield lamps.
