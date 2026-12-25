# Embryon (Bally, 1981)

Bally model 1222, June 1981, [IPDB 783](https://www.ipdb.org/machine.cgi?id=783). A wide solid-state game on Bally's
AS-2518-35 boards with an auxiliary lamp driver and the Squawk & Talk sound board. It has two balls in play and five captive
balls, four flippers, seven drop targets in three groups, four thumper bumpers and a saucer that locks a ball.

Sources: the [manual's rules](../../evidence/excerpts/bally.embryon.1981/manual-rules.md), its
[switch and coil tables](../../evidence/excerpts/bally.embryon.1981/manual-page-22.md) and
[option switches](../../evidence/excerpts/bally.embryon.1981/manual-pages-10-12.md), the factory
[wiring sheets](../../evidence/excerpts/bally.embryon.1981/wiring-sheets.md), photographs of three machines, and runs of five
of the six ROM sets. "The runs" below are those six (`tools/seeds/bally/embryon-1981-gameplay.json`): the same 93 steps
for every set, and the coils that fired in each step were the same in all of them.

## What to simulate

### Balls

Put two balls at the outhole: one on the outhole contact (switch 8), the other beside it (5). Without both closed no game starts.
There is no row of trough switches. Coil 5 kicks the ball on the outhole contact into the shooter lane; the second ball rolls down onto
8. When a ball drains while the other is still in play or locked, nothing happens. When both are home the ROM serves the next ball.

The five captive balls never leave their places. One stands behind the left three drop targets, one behind the single drop target at the
right, three in the group in the middle: a messenger ball at its front point and two inside balls behind it. The ball in play
strikes the messenger, and the blow moves one or both inside balls.

### Drop targets

- **Top three** (20, 21, 22). Coil 3 raises them as soon as the last has fallen.
- **Left three** (25, 26, 27). They stay down after the last has fallen, which opens the way to the left captive ball. When
  that ball hits its target (28), coil 2 raises the bank.
- **Single target** (17) with a back target behind its captive ball. One switch address holds two contacts in series:
  the drop target's contact, closed when the target is down, and the back target's, which opens while it is hit. So 17 is open with the
  target up, closed with it down, and open again for a moment at a hit on the back target. When it closes after that, coil 1
  fires and the target rises, which opens it. A table should do exactly this. The retained tables pulse the switch and raise the target
  themselves instead.

The manual says that power-up resets the drop targets. The runs began with all targets up, and there the ROM fired none of the three coils at power-up or
at the start of a game.

### Saucer, lock and two-ball play

Spelling E-M-B-R-Y-O-N lights the saucer at the end of the right lane (4; lamp 54). A ball that enters it then stays, and the ROM serves the
second ball at once. The lamp at the single drop target (118) flashes: a hit on its back target kicks the locked ball out (coil 4) for
two-ball play. In the production ROM coil 4 follows after 0.33 to 0.35 s and coil 1 after 0.44 s. The conversions rev. 8 and rev. 9
(`embryonc`, `embryond`) wait 4.2 and 4.7 s, so a table must hold the ball until coil 4 comes and must not use a time of its own.

By the manual a ball that stays locked while the other drains goes to the next player, who releases it with the right flipper button;
the lamp under the apron (103, two bulbs) says so. The runs are of a single player and do not cover this. With one player and
the other ball in play, the button did not release the ball.

### Flippers and Flipsave

The two lower flippers and the upper right one hang on the cabinet buttons through the relay 19. The ROM raises the relay for play and drops it at a
tilt. The upper right flipper gets its current through a contact on the lower right one, so it follows it.

The fourth, short flipper below the right outlane is the Flipsave. Lanes A (12) and B (13) light it (119, one bulb under the insert before the
outlane and one under the flipper-shaped insert). A ball in the right outlane (14) starts it: the lamp flashes, and for about five seconds each press of the
right button fires coil 20, which can throw the ball back. This button contact is switch 3 in the matrix, not the flipper
input 82. PinMAME does not derive one from the other: **close 3 and 82 together**. Coil 20 comes from the ROM, so a table must not tie
that flipper to the button.

### Bumpers, slingshots and the rest

The four bumpers and two slingshots fire only through the ROM: 40 fires 10, 39 fires 11, 38 fires 12, 37 fires 13, 36 fires 14 and 35 fires 15.
After a tilt they are dead. Each slingshot has two leaf contacts, one on either side of its kicker. The spinner (18) stands across the left lane. Four
rebound contacts share switch 1 (10 points) and three star buttons switch 2.

Tilt (7) has three contacts: plumb bob and ball roll tilt in the cabinet and a weighted blade under the front right corner of the playfield.
The slam contacts (16) end the game. A generic setting in the script library puts the tilt on another number; here it is 7.

## Rules in short

- Bonus 1,000 to 59,000. One step for each drop target, lit center target, lit star button, lit lane 1, 2, A or B, and the top center lane; two for an outlane.
- Lanes 1 and 2 raise the multiplier (2X to 5X) and flash the value of the center lane: 10,000, 20,000, extra ball, special. The
  center lane's lamps are 10, 26, 42 and 58.
- The top bank collects the feature whose light is on while the light moves: a letter, extra ball, collect bonus or a multiplier, and at the end the
  special (68, 69, 84, 85, 100, 101, 116). Option switch S6 decides whether the first completion collects or only flashes it.
- The left captive target is worth 10,000 and then 20,000, extra ball and special as the left bank is completed again (66, 82, 98, 114).
- The right back target is worth 10,000, then 20,000, then a multiplier (65, 81, 97).
- The wiring sheets name the lamps of these values and of the center lane 25K and 50K, or 20K and 30K. The playfield prints 10,000 and 20,000, as the
  rules do, and the definition's labels follow the playfield.
- The four outside targets of the center group (32, 31, 29, 30) have the lamps 115, 99, 67 and 83. With all four lit (102 flashes) each hit on an inside
  target gives a letter; both at once give two letters and a flash of lamp 56.
- Lighting the lock a second time lights the outlane specials (35 and 51).
- Self-test positions 16 and 17 choose replay, extra ball or points as the award.

## Lamps

- **Two sets of lamps for the letters.** The seven letters stand on the playfield (7, 8, 23, 24, 39, 40, 55) and in the back box (14, 15, 30, 31, 46, 47, 62)
  with separate addresses.
- **Lamp 56** is a flasher: one lamp output switches the flasher board A10, which flashes four #921 bulbs in series. A fifth bulb, a #44 in
  the board's own circuit, hangs under the playfield and lights nothing. The [A5 lamp sheet](../../evidence/excerpts/bally.embryon.1981/main-lamp-map.md)
  prints the pin as not used; the playfield sheet shows the wire.
- **Lamps 70 and 86**, the center captive balls. The two auxiliary lamp sheets disagree on the counts. The colors of the wires on photographed
  undersides settle it: green with a white trace (wire 45, lamp 70) ends at one socket on the right, plain green (wire 40, lamp 86) at two, on the left
  and in the center.
- **Outputs without a lamp**: 52, 63 and 117. They change in the runs because the ROM blinks whole groups of lamps: 52 and 117 with the row
  49-60 and 113-116, 63 with the back box letters. In three runs a frame of the light show before a game also lit 52 for
  less than 0.05 s, in the same instant as 35, 43 and 51. 72, 88, 104 and 120 have no driver at all.
- **Addresses 73-79, 89-95, 105-111 and 121-127** would be a second copy of the eight before them, as the auxiliary board does not see the fourth selector
  bit. The lamp loop of the five ROM sets that could be read counts only to 7, so nothing arrives there.
- **General illumination** is on whenever the machine is: 32 bulbs on the playfield, an unprinted number in the back box, three in the coin door. The newer
  table dims it with coils 18 and 19; on the machine those are the coin lockout and the flipper relay.

## Displays and ROM sets

The production set `embryon` drives six-digit player displays, which PinMAME puts at segments 2, 10, 18 and 26; all clones are declared
with seven digits from 1, 9, 17 and 25. Credits (35) and match / ball in play (38) have two digits in all of them. In the runs no player scored a
million, so the first of the seven digits stayed dark. With PinMAME's default option switches the credit display stayed dark in `embryon`,
`embryona` and `embryonb` and showed the credits in `embryonc` and `embryond`; by the manual option switch 27 turns it on.

| Set | What it is |
|---|---|
| `embryon` | Production |
| `embryona` | Production game ROM with a free-play program ROM; option switches 25 and 26 ON |
| `embryonb` | Conversion for seven digits, rev. 1 |
| `embryonc` | Conversion for seven digits, rev. 8; releases a locked ball about 4 s later |
| `embryond` | Same game ROM as `embryonc`, other program ROM, rev. 9; the same delay |
| `embryone` | Conversion for seven digits, rev. 92. Its ROMs were not available, so only PinMAME's declaration is known |

Switches, coils and lamps have the same addresses in all of them.

## Coil outputs

Outputs 7, 8, 9 and 17 have no load. At power-up the whole bank 17 to 20 pulses once, coin lockout, flipper relay and Flipsave included, because PinMAME
publishes the port's four upper bits together; a table must live with one short pulse of the Flipsave flipper.
The flipper outputs come in pairs, 45 with 46 and 47 with 48, and say nothing about windings or the end-of-stroke contact.
The numbers of the factory self test differ from PinMAME's; the definition gives both.

## What can go wrong

- A captive ball that is out of place, or a drop target that hangs, keeps the ROM waiting for a switch that never comes.
- 17 left open by a stuck back target looks like a raised target.
- A ball that stops beside the outhole without reaching either contact of 5 blocks the next serve.

Positions: [spatial report](../../reports/spatial/bally/embryon-1981.md).
