# Dungeons & Dragons (Bally, 1987)

Coverage is **partial**. Every controller address has a disposition, and the ROM's own coil, lamp and switch
tests confirm how each printed number reaches its public address. What is open is the placement of five parts: the gates 38, 41
and 42, the rear lamp of the Bell Tower and the front lamp of the Sword bank (see [Spatial evidence](#spatial-evidence)).

## Identity and driver

Bally Midway game 0H06 of October 1987: IPDB 743, OPDB G4JBP-MJ6jr, 2,000 units, designed by Ward Pemberton
([IPDB identity](../../evidence/excerpts/bally.dungeons-dragons.1987/ipdb-identity.md)). It runs on the 6803 control
board A084-91786 with the Sounds Deluxe board. Pinned PinMAME declares one driver, `dungdrag`, without clones
([source](../../evidence/excerpts/bally.dungeons-dragons.1987/pinmame-source.md)).

From empty NVRAM the ROM has no valid credit limit and ignores coins. Run its factory reset once, through the
coin-door keypad.

## Reading the addresses

| Device | Manual | ROM test | Public address |
|---|---|---|---|
| Switch | 1-48 | same number | same number |
| Coil 1-12, 14, 15 | same number | same number | same number |
| Coil 13 | 13, "RESERVED FOR GERMAN USE" | skipped | 13 |
| Right ball saver, left ball saver, flippers | 16, 17, 18 | 16, 17, 18 | 18, 20, 19 |
| Lamp | 1-76 | same number as the manual | different, see below |

Lamps use two half-waves. An address from 1 to 47 is the first phase of a connection and its partner on the
same pin is 48 higher. Each lamp device carries its printed number as a `manual.self-test` alias, and the
[lamp tables](../../evidence/excerpts/bally.dungeons-dragons.1987/lamp-tables.md) list both schemes' sources.

The ROM's all lamps test flashes every output of the board except the 16 bright lights, fitted or not. It
therefore proves nothing about a lamp; the single lamps test names the fitted ones.

Public 47 and 95 share a pin that one schematic sheet labels "SOLID STATE RELAY" without drawing a load. Nothing is fitted: on two
machines the plug has no wire in that way.

The ROM pulses public 13 once for every coin. The parts manual lists no coil for it, but the playfield schematic draws one, so
a German export machine may differ. No source here settles that.

Public 17 is the sixth switch strobe. It stays on while the game runs and is no device. The retained tables
switch their general illumination with it.

## Displays

Two 14-character modules in the backbox arrive as five nine-segment displays: indices 0 and 1 are the two
halves of the first module; 2, 3 and 4 are the first seven, the eighth and the last six characters of the second.
Take the segment starts from the definition, because they do not run in order.

## Switches

All contacts are normally open and 1 means closed
([switch tables](../../evidence/excerpts/bally.dungeons-dragons.1987/switch-tables.md)).

- **Cabinet buttons.** Each side has two. The upper ones are the flippers: write 84 (left) and 82 (right). The
  lower ones work the ball savers: write 5 (left) and 7 (right) directly. Unlike the later 6803 games, this one does
  not copy the flipper buttons into 5 and 7.
- **Return lanes.** 12 and 13 are two star rollovers each.
- **Teleports.** 31 and 39 are closed while the block is down, 32 and 40 while a ball is trapped in it. The manual's
  switch table says EMPTY for the first pair and its schematic says UP; the ROM's behaviour settles that closed is down.
- **Back panel ramp.** 38 is its entrance gate and 42 its exit gate. The rules say the ball breaks the exit switch, but the
  schematic draws it normally open and the ROM acts when it closes. 41 is the gate at
  the foot of the left wire ramp; owners place it at the left teleport, with its contact below the board.
- **45** is not fitted.

With all balls in the trough, 46, 47 and 48 are closed and everything else is open. That is how the harness runs and the
retained table start. A real machine can also start with a ball held in a teleport (see below).

## Mechanisms

### Trough

Balls rest on 46, 47 and 48. Coil 12 serves the one on 48. A drained ball closes 8, and coil 14 kicks it into the
trough. The manual asks for four balls and says the game will not start while one lies in the shooter lane. The
retained tables use three.

### Ball savers

Each combined return lane is an outlane at rest. Coil 20 (left) or 18 (right) turns a gate, which closes a spring-steel
guide and sends the ball back to the flipper. The lower cabinet button of the side fires it. In the harness each
firing lasted about 1.6 seconds with the factory settings. The manual's GATE ON TIMER starts at 1.50 seconds, can be set
from 0.83 to 2.00, and drops to the next shorter time after a number of manual uses.

While a lane's lights flash, the Auto Saver fires the coil as the ball crosses the rollovers. In single-ball play it is on from the start of each ball
until the score passes a limit, 200,000 points from the factory; in multi-ball play it is off unless MULTI-BALL SAVERS is set. After that, completed Shield targets earn the left lane
one save and completed Dust targets the right one. The table should follow the coil and leave all of this to the ROM.
After a tilt the buttons do nothing.

### Dragon's Lairs

A lane at each side of the upper bumper ends at a kicker with a rollover under the ball, 23 left and 24 right.
Coils 8 and 9 throw the ball up into a wire ramp. A ball in a lair collects the Dragon's Flame. If the teleport
of the same side holds a ball, the ROM fires that teleport's coil first and the lair's kicker after it, which
starts two-ball play.

### Teleports

Each teleport is a square block with a round opening in its face. A ball that rolls into the opening is trapped, and the block
drops with it until its flat top is level with the playfield, so later balls roll over it. The parts drawing shows the coil and
two springs but not which way the powered stroke goes; the retained tables lower the block while the coil (10 left, 11 right) is on and raise it
when it goes off. What counts is the sequence at the switches: on a capture close both contacts of the side together, and the ROM
serves another ball at once. After the coil's pulse the block stands up, the ball is free and both contacts are open. If the block contact stays closed the ROM repeats the pulse about every 0.7 seconds; the ball contact alone
makes it serve ball after ball.

The ROM decides when a ball comes out:

- **Two-ball play:** a ball in the lair of the same side, or a completed back panel ramp, ejects one captured ball.
- **Three-ball play:** with both teleports loaded and three-ball play qualified, the ramp ejects both. The first time, one
  capture in each teleport qualifies it. Every later time needs more captures, alternating between the two
  ([Figure 5](../../evidence/excerpts/bally.dungeons-dragons.1987/rules.md)).
- **End of the game:** the RETAIN BALLS setting ejects held balls or keeps them. The factory setting keeps one ball and
  ejects the other, so the next game can start with a loaded teleport.

### Bell Tower

A raised playfield at the upper right with three drop targets one behind the other (33 front, 34, 35) and a gate
(43) behind them at the left. The ramp that leads up is down only while the right teleport holds a ball, and no output moves it: tie it to
the teleport block. That ramp is the only thing that keeps balls out; the ROM scores the three targets with or without a
capture. The gate scored nothing in the harness without one. Coil 7 resets the targets when the next ball is served.

### Inclined lane and back panel ramp

The plunger and the upper left shot send the ball up an inclined lane over 36 and 37 and through the entrance
gate (38) in the back panel. A plunged ball that makes the gate and rolls back down scores the skill shot. A ball that
carries on follows a plastic ramp behind the panel, leaves through the exit gate (42), drops into the left
lair's wire ramp and reaches the playfield past 41. In play, when 42 closes, the ROM raises the Dungeon Level and ejects the teleport
balls it owes.

### Flippers and tilt

Two lower flippers and one upper right flipper, all enabled by output 19. PinMAME publishes 46 (right pair) and 48 (left),
with 45 and 47 as duplicates. The upper right flipper gets its ground through a contact on the lower right one. The first tilt
closure warns; the second tilts and drops 19.

## Rules a recreation needs

Condensed from the [manual's rule pages](../../evidence/excerpts/bally.dungeons-dragons.1987/rules.md):

- **Skill shot:** 100,000 for making the entrance gate and rolling back. In the harness a ball that crossed only the two
  rollovers scored 20,010 in the same time, one that also made the gate 130,010.
- **Weapons:** Dust (four targets), Shield (three) and Sword (three) score 5,000 lit and 3,000 unlit, plus 5,000 for a
  group. Once a group is completed, the inclined lane relights Sword, the left teleport Shield, and the right teleport or the Bell
  Tower Dust. The Restore Weapons rollover (44) relights all three.
- **Dragon's Flame:** twenty lamps from 1,000 to 20,000, all lit at first. Each lit weapon hit puts one out. When all are out
  they relight and the 2X and 3X lamps show the round. The value is a bonus that either lair or the drain collects; after the
  fifth round it is paid as points instead.
- **Dungeon Level:** each back panel ramp in play raises the playfield multiplier by one step, up to 5X. A level lasts 20 seconds
  (adjustable), then falls by one. In the harness the first ramp in play flashed the 2X lamp as 42 closed; the ramp off the plunger
  did not count.
- **Bell Tower:** 10,000, 25,000 and 50,000 for the targets and 100,000 for the gate. Extra Life is qualified and then collected within a
  time limit by the third target and the gate on ball 1, by the second and third target on ball 2, and by the first and second on
  ball 3. A player who earned one meets the same requirement again on the next ball.
- **Million Shot:** the Bell Tower gate opens it, in the harness only once the three targets were down. The manual allows three seconds to
  send the ball up the inclined lane and through both back panel gates for 1,000,000. The ROM's limit is looser when the gate also
  collects Extra Life: the exit gate still paid 5.2 seconds after the Bell Tower gate and no longer 6.2 seconds after it. Leave the timing to
  the ROM.

## General illumination and bright lights

The playfield illumination is one 5.9 V string on two pins that nothing switches. The backglass has a single
34 W lamp on its own 120 V winding of the transformer, and the coin door two lamps
([power sheets](../../evidence/excerpts/bally.dungeons-dragons.1987/power-and-illumination.md)). The manual shades 27
playfield sockets and the power sheet says 32 without listing them. Bare boards and undersides also show sockets in the left lane and beside
the upper right flipper, which the manual draws unshaded. The front one of the two shaded at the Sword bank was not found on any photograph.

Sixteen bright lights (912 bulbs) run on a 48 V winding with a grounded centre tap. Each hangs on one half of it through a diode
and its own fuse in the backbox, so it gets half-waves of the 24 V side, not 48 V. Eleven are on the
playfield: behind the target banks, in the slingshots, under the inclined lane and on the back panel. Five are in the top box
above the backglass, two of them strobes at its ends and three behind the dragon.

## Spatial evidence

Positions are the objects of the retained v2.4 table, normalized to its playfield, or measurements where the table has no object or a
wrong one ([spatial report](../../reports/spatial/bally/dungeons-dragons-1987.md)). These sources give or check them:

- the manual's location drawings, which confirm every playfield lamp except the Shield flash, and most switches;
- three bare boards, a reproduction and two factory ones, whose routed holes place the illumination sockets, the flipper and ball saver
  pivots, the teleport, lair and outhole openings and the slingshot contacts;
- the undersides of two machines, which show the knocker and the sockets behind the target banks;
- two photographs of the raised Bell Tower playfield.

The Shield flash (public 29) is the rear one of the three bulbs behind the Shield targets. The retained table puts its light on the
rear illumination socket, so the drawing and the undersides give the position. The table's ball saver pivots, outhole kicker, knocker and slingshot
wall are also up to 0.034 off the real parts.

Five parts are open. The gates 38 and 42 hang behind the upright back panel, where photographs of the playfield do not reach, and 41 is
missing on the machines whose left teleport was photographed. The table alone places these three. Two views of one machine from above or behind the panel, from
different directions and with a dozen recognizable playfield points, would settle 38 and 42; a plan view of a machine with its left gate would settle 41.
The rear lamp of the Bell Tower and the front lamp of the Sword bank need a sharp view from above.

The mini playfields and back panel are part of the same coordinate space: a lamp on the back panel is placed where the panel
stands, near y = 0.
