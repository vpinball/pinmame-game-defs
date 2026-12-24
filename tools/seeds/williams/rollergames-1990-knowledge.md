# Rollergames (Williams, 1990)

Williams model 576 on System 11C hardware. IPDB 2006 dates it April 04, 1990, with production from Apr-4-1990 to Jun-21-1990 and about 5,000 units. It was designed by Steve Ritchie, with mechanics by Carl Biagi and software by Mark Penacho. It has three flippers, a two-stage left-outlane kickback (the "Atomic Whip"), a "Deep Freeze" magnet at the tip of the upper right flipper, a two-ball wall lock with a circular wireform over the playfield, and two alphanumeric display rows of sixteen characters. The definition is partial: only spatial placement remains open, for eleven of its 166 places.

## Evidence used

- The Williams operations manual (IPDB file `Williams_1990_Rollergames_Manual.pdf`):
  - Section 1 switch matrix, lamp matrix and Solenoid Table;
  - the Section 2 copies of both matrices, and the switch, lamp and solenoid location lists;
  - the Locations Diagram, the assembly pages and the Unique Parts and Playfield Parts lists.
- Factory paper retained from IPDB:
  - the addendum sheet;
  - service bulletins SS63 (Deep Freeze magnet) and SS64 (upper diverter);
  - the Parts & Service memo of 23 May 1990 on the ramp diverter spring and switch 15.
- Pinned PinMAME 46e1a01a: `s11games.c` lines 1302-1400 and the System 11 core.
- The ROMs' own service tests, run in LibPinMAME:
  - Coil Test, Single Lamps and Switch Levels on LA-2, PA-2, PU-1, LU-3, LG-3 and TA-2;
  - boot only on the experimental EA-3 set.
- The local VPX table `RollerGames (Drop Target Mod) - (Williams 1990) 1.2.vpx` (cGameName `rollr_l2`), for runtime bindings and coordinates.
- IPDB photographs 28972 (playfield), 34189 (illuminated playfield), 38881 (upper playfield) and 38883 (SKATE targets).
- Owners' photographs on Pinside of the undersides of three boards (one of them both bare and wired), of the flashlamp sockets with their wires and of the detached ramps from above.

## Address map

The switch matrix is read uninverted, so every named matrix switch is active at 1 and its contact rests open. The LA-2 Switch Levels test names every address from 1 to 58. It shows the test title alone for 59-64 and for the flipper-column positions it does not read.

- Unused switches: 10, 15, 17, 45, 55 and 59-64. LA-2 names each of 10, 15, 17, 45 and 55 UNUSED.
- Switch 14 is the upper kickback's ball switch.
  - ROM label: UPPER KICKBACK 1.
  - The manual leaves it blank in every table.
  - The VPX reports it from the `UpperKickBack` saucer.

Switch 15 has a history:
- The Williams memo says it served the pre-production drop-target games. It was deleted when standups replaced the drop targets, and LA-2 stops reporting it.
- An owner quoted in IPDB's switch 15 note fitted a second switch in the upper kickback's longer slot to silence an early ROM's "Switch 15" report.
- The PU-1 Europe prototype still names 15 UPPER KICKBACK 2.

Solenoids:
- 1-8 are A-side. The C-side bank 25-32 is Flash 1 to Flash 8, pulsed through the A/C select relay 12.
- 3 and 5 are not used. The ROM's Coil Test names them UNUSED.
- 9 is Flash 9.
- 10 and 11 switch the insert-panel and playfield G.I. through relays on Relay Board C-11998-1, and the record types both as G.I. outputs.
  - The VPX turns its playfield G.I. off while 11 is on and back on when it drops.
  - Pinned PinMAME types 10 as an AC G.I. output. It types 11 as one too, then again as a #89 flasher, and the second call stands; its source comments call 10 the playfield G.I. and 11 the backbox G.I., the other way round from the manual and the ROM.
- 13 and 14 are the upper kickback and the lock kickback.
- 15 and 16 are the slingshots.
- 17-22 are the six special solenoids:
  - 17, 19 and 21: jets;
  - 18: ramp diverter;
  - 20: left outlane kickback;
  - 22: Deep Freeze magnet.
- 23 is PinMAME's game-on/special enable.
- The driver is a plain `INITGAME` with `S11_MUXSW2`:
  - switch 2 always mirrors relay 12;
  - specials 17-22 are published only when the ROM drives its own PIA lines.
- `FLIP_SWNO(58,57)`: PinMAME copies the right cabinet button (82) into 57 and the left (84) into 58, and fabricates 45-48 from them.

Lamps:
- 1-8 are the backbox speaker-panel letters W-I-L-L-I-A-M-S, on the C-13537 "8-D" lamp board.
- 9-64 are playfield inserts.
- 40 (Lites Jetway) and 45 (Outlane Specials) each light a pair of inserts, one per side.
- 55 (Deep Freeze) lights two inserts: the ball popper insert and the DEEP FREEZE insert beside the magnet.
  - The Section 1 lamp matrix prints Magnet with the multiple-lamps mark, and LA-2 names it DEEP FRZE./MAGNET.
  - IPDB 34189 and 38881 show the magnet insert.
  - Section 2, the location list and the lamp drawing name only the ball popper insert; the drawing shows the magnet insert as an unshaded, unnumbered rectangle.

## Manual errors the ROM settles

The manual prints each matrix three times in two versions: the Section 1 tables, repeated on PDF page 105, and the Section 2 tables. The two versions disagree. The ROM's service tests settle each point below, and the VPX and the IPDB photograph agree with them where they show it. The ROM sides with Section 1 on the SKATE order and the upper standup lamps, with Section 2 and the location list on the trough numbering, and with no printed copy on lamps 9 and 17.

- **SKATE targets 25-29.**
  - Section 1 reads S, K, A, T, E from switch 25 to 29 and from lamp 25 to 29.
  - The Section 2 copies and both location lists read E, T, A, K, S.
  - The ROM's Switch Levels and Single Lamps tests name 25 SKATE 'S' through 29 SKATE 'E'.
  - The VPX puts `sw25`/`Light25` at the rear of the column.
  - IPDB 28972 shows S, K, A, T, E from the rear.
- **Upper standups 41-43.**
  - ROM switch names: 41 STANDUP '1' to 43 STANDUP '3'.
  - ROM lamp names: 41 STANDUP '3' to 43 STANDUP '1', as in the Section 1 lamp matrix. Section 2 and the location list read 1, 2, 3.
  - The VPX puts `sw41` and `Light43` at the rear.
- **Trough 11-13.**
  - Section 1 numbers the left trough position #3. Section 2 and the location list number it #1.
  - Every copy puts 11 on the left and 13 on the right. The ROM names 11 TROUGH 1.
- **Track lamps 9 and 17.**
  - Every printed copy calls lamp 9 Track 8 and lamp 17 Track 13.
  - The ROM's Single Lamps test names 9 TRACK 13 and 17 TRACK 8.
  - With the ROM's numbering the VPX track inserts form a regular ladder: track 8 sits beside track 9, and track 13 beside track 14.
  - The definition follows the ROM.

The Solenoid Table and the Solenoid/Flashers list also differ on part numbers. The list agrees with the assembly pages on each:
- Ball popper 04A: AE-23-800, as on D-11335-2.
- Upper kickback 13: AE-24-900, as on B-13499.
- Relay 11: on C-11998-1, as in the Locations Diagram.

These are wiring details, recorded on the devices, not conflicts.

## Production changes

The addendum sheet and the memo describe the revised production machine, which this definition records. IPDB reports that a few production games were built with the five drop targets before the change, and that very early backboxes carried the insert-panel flashers.

- The five-target bank C-13457 was removed. Production machines have five B-11696-1 standup targets in the SKATE positions:
  - the switches keep their numbers 25-29;
  - the tables' "5-Bank Dr Tgt" wording is the pre-production construction;
  - IPDB photograph 38883 shows the production standups.
- Rollover A-13508 was replaced by A-12688.
- One Flash 8 playfield flashlamp was removed and not replaced. The sheet does not say which. A photographed board with the standup targets still carries all three Flash 8 sockets, so the record places three.
- All 15 insert-panel flashlamps were removed and not replaced, and cable H-13547 was replaced by H-13547-1.
  - IPDB says very early backboxes had fifteen #906 flashers.
  - Later games had holes without sockets, or no holes.
  - The Solenoid Table's "g" counts add up to 13.
- The ramp diverter coil AE-23-800 was too strong. The memo of 23 May 1990 says it broke the 10-389 ramp diverter spring on the first sample production (Rev 1 and earlier) games, and recommends an AE-26-1200 coil with a 10-389-1 spring.
- SS64 changes the Upper Diverter Assembly C-13489 in three steps:
  - an AE-26-1200 coil in place of the AE-23-800;
  - a revision A Solenoid Bracket Assembly B-13488, with a slightly shorter solenoid stop;
  - the Link-Plunger-Spring Assembly B-13843 in place of the old plunger, drive link and spring.
  - Its Rev. C parts list prints AE-26-1200 at item 1, B-13843 at item 10 and a 10-362 spring at item 12. It recommends Revision 2 or later software.
  - The definition carries the AE-26-1200; the manual's tables print the AE-23-800.

The prototype IPDB pictures, serial 576X360003, has five drop targets and runs the AD-2 "American Drops" ROM. PinMAME's `rollr_d2` is that ROM. It needs the drop-target bank the production playfield lacks, so it is recorded separately as `williams.rollergames-drop-target-edition.1990`.

## Mechanisms

- **Trough and shooter.**
  - The ball drains onto outhole switch 9.
  - Outhole kicker B-8039-2 (1) moves it into the three-ball trough (11, 12, 13).
  - Shooter lane feeder C-9638 (2) puts a ball into the shooter lane at 20.
  - The VPX models the trough as a ball stack with `Drain` and `BallRelease` kickers.
- **Ball popper and Deep Freeze.**
  - A ball in the popper hole (16) is fired up by popper D-11335-2 (4) through a wireform tube.
  - The tube drops it in front of the upper right flipper. SS63 says the exit tab sends it about an inch uphill before it rolls down the ball guide into the magnet region.
  - Magnet B-13520 (22), with coil B-13522 and an adjustable core, holds the ball.
  - SS63 sets the core about 1/32 inch above the playfield. It also adjusts the upper right flipper so the held ball rests on its rubber, which damps the oscillation and lines up the upper plastic ramp shot.
  - IPDB: the game says "Don't Flip!", then "Flip!".
- **Atomic Whip (two-stage left outlane kickback).**
  - Left outlane switch 40 and kickback B-11873 (20, special #4) shoot the ball straight up a small ramp.
  - The ball lands on the upper left kickback B-13499 (13). Its switch 14 sees the ball, and the kick sends it around the orbit to the upper right flipper.
  - The VPX enables `LaserKick` from 20. It registers the ball on switch 14 in the `UpperKickBack` saucer 1.5 s after the ball arrives, and the saucer kicks when the ROM fires 13.
- **Wall lock.**
  - Lit ball lock sends a wall-ramp shot past ramp lock entry 52 and down a wireform to the capture area on the right side rail.
  - Switches 53 and 54, on the two-switch assembly B-13507 (PCB C-13606), count the balls.
  - LOCK kickback B-13497 (14) ejects both locked balls. They circle the wireform over the playfield and return to the capture area.
  - The third lock starts multiball.
  - Lock diverter B-13496 (8) switches that path. The manual names it Lock Diverter and the ROM's Coil Test names it LOCK RELEASE.
  - The VPX uses a virtual ball stack for the lock and a `vpmSolDiverter` on `LockDiverter`.
- **Upper ramp diverter.**
  - Upper Diverter Assembly C-13489 (18, special #2) sits at the rear left, with ramp switches 38 and 39 (DIVERTER 1 and 2).
  - SS64 describes its revision C parts.
  - The VPX rotates two diverter walls from 18.
- **W-A-R drop targets.**
  - Three-bank C-11223-1 with reset coil AE-26-1200 (6).
  - Opto board C-13205 reports 49-51.
- **Jets and slings.**
  - Three B-9414-1 jet bumpers: left 35/17, right 36/19, lower 37/21.
  - Two B-12665 kicker arms: left 33/15, right 34/16, with paired actuating switches A-4834-H and B-8734-1.
- **Flippers.**
  - Lower left C-11626-L-3 and lower right C-11626-R-3.
  - The upper right flipper C-13723 uses the right cabinet button, so 57 and 45/46 serve both right flippers.

## Service tests and variants

- LA-2 (`rollr_l2`) is the baseline.
- PA-2, LU-3 and the LA-2C TA-2 tournament mod match LA-2 in every pairing and name of all three tests.
- PU-1 (`rollr_e1`) differs only in names:
  - switch 15: UPPER KICKBACK 2;
  - 25-29: LEFT STANDUP, 30-32: RIGHT STANDUP, 41-43: TOP STANDUP;
  - lamps 1-8: SPEAKER PANEL;
  - coil 6: 3 B. DROP TARGETS.
- The experimental EA-3 set (`rollr_ex`):
  - boots to a blinking U26 ROM FAILURE report;
  - identifies itself as EXPERIMENTAL 3, 1/23/91;
  - with Advance, walks its identification and audits instead of the tests, so no test was run on it.
- LG-3 (`rollr_g3`) pairs every address as LA-2 does. Only names differ:
  - the test titles are SPULEN TEST, EINZEL LAMPEN and GESCHLO. KONTAKT;
  - coil 22 and lamp 55: MAGNET; lamp 45: SPECIALS; lamps 49-51: DROP 'W', 'A' and 'R';
  - the drop target and lock switches 49-54 are shortened.
- LF-2 and LF-3 are not held locally. PinMAME's ROM sets share L-2's U27, where the test names lie, and the sound ROMs with it; LU-3 and LG-3 differ from LA-2 in the same way and test alike.
- LA-1 (`rollr_l1`) is not held locally. The memo of 23 May 1990 says software before LA-2 can report switch 15 as defective on production machines, which do not fit it. The record marks LA-1 and PU-1 compatible for that reason, and EA-3 because its tests cannot be read.
- The LA-2C competition patch (`rollr_l2c`), of which TA-2 is the tournament edition, is not held locally.
- The AD-2 drop-target program (`rollr_d2`) belongs to `williams.rollergames-drop-target-edition.1990`.

## Table authoring notes

- The VPX numbers its flasher objects one ahead of the manual. `SolFlasher26` lights `Flasher3`, which is Flash 3. Only its dome lights `Flasher3a` to `Flasher9a` lie at the seven domes on the ramps; it has nothing at the flashlamp sockets under the playfield.
- The table binds no light for the left Outlane Specials insert (lamp 45) or for the Deep Freeze magnet insert (lamp 55). Its overlays there, `Light66` and `Light67`, are not bound to any lamp.
- Its matrix-lamp lights are insert overlays with no bulb. The record places the lamps at the inserts of the playfield picture and of photographed boards.
- Of its 17 modelled G.I. bulbs (`aGiLights`, without two render doubles) nine stand at real sockets. The other eight stand at screws, flashlamps or matrix lamps, and 24 real sockets have no bulb in the table.
- Its triggers for ramp switches 38 and 52 are stand-ins: 38 lies .06 and 52 .14 from the gates that a photograph of the ramps shows.
- The table gives switch 14 no object of its own.

## Lamps and flashlamps on the playfield

The wires were traced on photographs of wired boards. Flashlamps have an orange supply wire and a driver wire with a coloured stripe; the G.I. wires are yellow and white-violet.

- Flash 1 (25): three bulbs on raised boards under the Bonus 1X, 2X and 4X inserts, and one socket under the playfield in front of the ball popper.
- Flash 2 (26): the front left dome on the island between the ramps and the dome beside the left ramp.
- Flash 3 (27), 4 (28) and 5 (29): the rear left, rear right and front right domes on the island. Flash 5 also has a socket under the playfield at the left edge.
- Flash 6 (30): the middle dome. Flash 7 (31): the dome beside the right ramp.
- Flash 8 (32): three sockets under the playfield, beside the upper right flipper and in front of each slingshot.
- Flash 9 (9): one socket under the playfield at the left edge.
- Playfield G.I. (11): 33 bulbs, 28 in sockets under the board, two behind standup targets A and C, and one in each jet bumper.

## Open items

- **Spatial placement.** 155 places are validated. Eleven stay observed; the spatial report gives each one's figures and what would settle it:
  - ramp switches 38, 39 and 52, seen on one photograph of the ramps only;
  - lock switches 53 and 54, the lock kickback coil (14) and the lock diverter coil (8);
  - trough switch 13 and Flash 1's fourth socket, which two boards show about .03 apart;
  - the ramp diverter coil (18) and the left outlane kickback coil (20).
- Photographs of the machine taken at an angle could not settle the ramp parts: a different lens model alone moves them by .02 to .11.
