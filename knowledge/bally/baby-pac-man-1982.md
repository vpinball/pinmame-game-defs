# Baby Pac-Man (Bally 1982)

Coverage: **author ready.** Every device on the playfield is placed from a picture and confirmed on at least one other picture or a table object. The [spatial audit](../../reports/spatial/bally/baby-pac-man-1982.md) lists the retained artifacts, fits and projections.

## Identity and variants

Bally model 1299 for two players, 7,000 units, released to production on October 11, 1982 ([IPDB 125](../../evidence/excerpts/bally.baby-pac-man.1982/identity.md)). It is a short pinball playfield below a video monitor: the maze is played with a joystick on the monitor, the pinball part with the two flippers, and the game goes back and forth between them.

The pinned PinMAME has three sets for this one machine:

- `babypac` is the production program with the Vidiot ROM U9 891-13.
- `babypaca` has Bally's last U9, 891-16. The [service bulletin of July 11, 1983](../../evidence/excerpts/bally.baby-pac-man.1982/service-bulletins.md) lists all ROM combinations; the boards and jumpers are the same. Its ROM was not available, so no run covers it.
- `babypacn` is Oliver's home set of 2006. It waits at its player screen until the joystick moves. In the solenoid test, the switch test, the serve and the drop target rows it answered like the production program.

## Rules that a recreation needs

The values are from the ROM runs with PinMAME's default option switches (S7, S8 and S27 on). The manual's text is in [rules](../../evidence/excerpts/bally.baby-pac-man.1982/rules.md), its tables for the option switches in [options](../../evidence/excerpts/bally.baby-pac-man.1982/options.md).

- **Change between maze and playfield:** a game starts in the maze. Pac-Man leaves it through one of the two escapes at the bottom; then the flipper relay comes up and the ball waits in the outhole. The maze comes back when the ball drains, with both escapes closed, or when the ball enters a saucer whose arrow flashes; then Pac-Man enters through the escape on that side. By the manual both escapes are open at the start of each Pac-Man, and what was earned on the playfield is kept.
- **Energizers:** four rows of P-A-C-M-A-N. Row 1 fills from the left drop target and from the loop ball at the right end, row 2 from target 2, row 3 from target 4, row 4 from the right target and from the loop ball at the left end. A target gives one letter and 500 points, a pass of the loop ball two letters and 1,000. The next hit after a full row clears it and the energizer flashes. The first pass of the loop ball qualifies energizer 1 or 4 at once, without letters. Any flashing energizer makes the saucer arrow on its side flash: 1 and 2 the left one, 3 and 4 the right one.
- **Fruits and tunnel:** the left outlane and the left saucer give the letters of FRUITS, the right outlane and the right saucer those of TUNNEL. The letter to get next flashes. With one letter missing the outlane's lamp lights (28, 62). The sixth letter clears the word and lights a center arrow. FRUITS puts a fruit into the maze, TUNNEL opens its side tunnels; the next TUNNEL letter shows TUNNEL SPEED PAC 2.
- **Center target:** 500 points and the 2K arrow, then 2,000, 4,000, 6,000 and 8,000 with the arrows 4K, 6K, 8K and EXTRA BALL, and the sixth hit gives an extra Pac-Man; the screen says AN EXTRA BABY. The target stays down after a hit. A hit on another target raises it with the bank, and then its timer runs: 7, 6, 5, 4 or 3 seconds by the manual and by the print on the playfield. When the time is up the target drops.
- **Saucers:** 500 points, a letter, and the spinner and the inside lane on that side light, unless the arrow flashes.
- **Spinners** 10 points per closure, 100 when lit. **Inside lanes** 500, or 1,000 when lit with one letter in each of the two rows on that side. **Outlanes** 500. **Rebounds** 10.
- **Tilt** costs the Pac-Man: the flipper relay drops and the maze starts with the next one. **Slam** ends the game.

## Ball path and mechanisms

Two balls: one in play and one captive in the horseshoe. There is no plunger, no shooter lane, no bumper and no slingshot.

- **Serve:** the ball rests in the outhole 30, an eject hole between the flippers. Lamps 14 and 30 flash at its sides and the monitor says USE RIGHT FLIPPER. The right button fires coil 1; without it the ROM fires about 2.3 seconds later. The left button does nothing.
- **Right button in PinMAME:** on the machine the ROM notices the right button through a second contact on the flipper, matrix switch 1. PinMAME copies the button 82 to address 1 on every update, so a host writes only 82.
- **Horseshoe and bank:** the captive ball rests at 20 behind target 1 or at 17 behind target 5. The ROM pulls down the target in front of it (coil 3 or 7). The ball in play goes through the gap and hits it round to the other end. The ROM then raises the bank with coil 2 and opens the other gap. The loop switch has to stay closed while the ball rests on it.
- **Targets:** after a hit on 1, 2, 4 or 5 coil 2 raises the bank and the coil of the open gap fires again. Coil 5 pulls the center target down when its timer ends. Targets 2 and 4 have drivers (4 and 6) but no coils.
- **Orbits:** a shot through a spinner goes round the saucer on that side and down the edge of the playfield past the letters to the outlane, 22 at the left and 21 at the right. The outlanes lead back to the flippers.
- **Saucers:** coil 9 for the left one (32), 10 for the right one (31). The ROM repeats the pulse until the contact opens. With the arrow flashing it does not fire: the ball stays there while the maze is played.
- **Flippers:** relay K1 (8) connects the buttons. PinMAME raises 45 and 46 together for the right flipper, 47 and 48 for the left one, while 8 is up; bind the flippers to 46 and 48 or to the buttons, 82 and 84.
- **Power-on:** 7, 8, 9 and 10 come on together for about 60 ms at power-on and after a slam. A table should not take that for a kick.

## Address inventory

- Switches 1 to 40 are the matrix in five strobes of eight; the self-test table ends at 32. 41 belongs to another game of this board family.
- 0, −1, −2 and −3 are the joystick, up, down, left and right. 0 is a real address here. −7 is the self-test button in the coin door, −6 a button on the MPU, −5 and −4 the two on the Vidiot.
- 5 is two rebound contacts, 15 two tilts. 9 is the right coin chute and 10 the left one. S1 to S5 price the left chute and S9 to S13 the right one; PinMAME's names for them are the other way round.
- Coils 1 to 3, 5, 7, 9 and 10 have loads, 8 is the relay ([coil sheets](../../evidence/excerpts/bally.baby-pac-man.1982/coils.md)).
- Lamps: thirty SCRs feed two lamps each, one per half of the supply, so a lamp and the one 32 above it share a wire ([sheet](../../evidence/excerpts/bally.baby-pac-man.1982/lamp-driver.md)). 15, 31, 47 and 63 have no lamp.

## Displays

One color monitor stands upright above the rear end of the playfield; it shows the maze, the scores, the rules and all test pages ([monitor](../../evidence/excerpts/bally.baby-pac-man.1982/displays.md)). LibPinMAME reports it as 256 wide and 192 high, but the frames it delivers are 256 rows of 192 pixels: an upright picture. A reader that trusts the reported size gets a skewed one.

## General illumination

The playfield has one string of 17 bulbs, always on ([general illumination](../../evidence/excerpts/bally.baby-pac-man.1982/general-illumination.md)). The manual prints no count; it is taken from photographs. The coin door has two bulbs. Upright cabinets have a fluorescent lamp behind the sign at the top.

## Defects of the retained table

These concern the table, not the machine:

- The lights of the lamps 14 and 30 are exchanged.
- Its timer `DropFix` keeps the target in front of the loop ball up, while the ROM pulls it down.
- All its coin keys close 10.
- The real playfield ends at 0.808 of the table's length; the picture goes on below that with an apron.
