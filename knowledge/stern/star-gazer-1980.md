# Star Gazer (Stern 1980)

Coverage: **author ready.**

Every input and output address is enumerated and named from the machine's own manual and schematics, the retained ROM's behaviour and photographs of real machines. Wiring and polarity are recorded, and every playfield device has a normalized placement.

## Identity and variants

- PinMAME catalog: root driver `stargzr` (Star Gazer, Stern, 1980), its free-play clone `stargzfp`, and the 2006 modified-rules clone `stargzrb` ("Star Gazer (modified rules rev. 9)", Stern / Oliver).
- IPDB 2346 (Stern Electronics, Chicago, August 1980, model number 127, MPU Stern M-200, 869 units, design Brian Poklacki, art Gerry Simkus) and OPDB `GrZY2-ML0Rb`. The manual's parts list is headed "STAR GAZER #127", which matches the IPDB model number.
- All three drivers declare the same game data: `GEN_STMPU200`, the seven-digit `dispst7` display layout, `FLIP_SW(FLIP_L)` and the ST300 sound board. In the retained burn-in run each published the same sixty lamp and nineteen solenoid addresses in the same order, so all three are recorded as physically identical to the production machine; `stargzfp` swaps two program ROMs for a free-play build and `stargzrb` swaps three for modified rules.
- The ROM zips used for the runs match the pinned driver's SHA-1 for every member (checked for all twelve ROM files).

## Evidence precedence

The ROM's own behaviour in the pinned LibPinMAME harness decides every public address and every semantic that depends on what the game does: the service tests, the cabinet-switch constants in the retained Stern VPinMAME library and the known-working table's bindings agree with it wherever they overlap. The manual and the schematics decide physical construction: wiring, connector pins, wire colours, driver transistors, part numbers, and what is and is not fitted. The retained table (VPW v2.0.0, whose embedded script equals the pinned script apart from whitespace) decides coordinates. Where the printed documents and the ROM disagree the record says so on the device.

## Controller address translations

Stern prints three different numbers for a solenoid and PinMAME publishes a fourth:

- The manual's solenoid list, and the number the ROM's solenoid test shows on the player display, is a test order and a driver position (the schematic's note says the displayed number "is Drive Transistor (Q) Position on SDU"): 1 to 19, with 20 to 29 for the sound board.
- PinMAME publishes decoder outputs 1 to 15, continuous outputs 17 to 20, and no output at 16.
- The two orders differ, and the retained solenoid test pairs them exactly: displayed `1->2, 2->1, 3->6, 4->7, 5->3, 6->4, 7->5, 8->8, 9->11, 10->12, 11->14, 12->13, 13->9, 14->10, 15->19, 16->15, 17->17, 18->20, 19->18` (printed number, then public address). The pairing was read from the display 0.25 s after each pulse and repeated identically at the start of the test's second cycle.
- Gameplay confirms it for every used coil by closing one switch at a time (below), so the pairing is not a guess from order alone. The printed numbers are kept as `manual.self-test` aliases and the driver transistor `Q` numbers as wiring.

The sixty lamps are an LDA-100 board of discrete SCR circuits, not a matrix. PinMAME publishes 1 to 15, 17 to 31, 33 to 47 and 49 to 63; 16, 32, 48 and 64 do not exist. The chart prints each lamp's SCR (`Q1` to `Q60`), connector pin and wire; the retained runs connect the public address to the printed row for every lamp that has behaviour to observe, and the other lamps follow the board's decoder order:

- the eight spinner-and-bank value lamps (500 to 4000) flash in the sweep order `7, 23, 39, 55, 8, 24, 40, 56` and back;
- the twelve zodiac sign lamps each flash when their stand-up closes (public 1, 17, 33, 49, 2, 18, 34, 50, 3, 19, 35 and 51);
- public 11, 13, 45, 61 and 63 are the shoot-again, high-score, game-over, tilt and match lamps (the table reads exactly these for its backglass reels, game over and match are lit at power-up and drop once a coin posts a credit, and high score flashes in attract mode).

**Two pairs of lamps are crossed against that decoder order.**

- Public 24 is the 3000 value lamp on `Q25`, and public 25 the star lamp "L. 3 FROM TOP STAR ROLL-OVER" on `Q24`. The ROM's value sweep makes 24 the 3000 lamp, the chart gives that lamp Q25 on pin J1-6, and the lamp-driver schematic draws J1 pin 5 at Q24 and pin 6 at Q25. The chart prints Q27 for the star lamp, the transistor it also gives SCORPIO; that is a misprint of Q24.
- Public 42 is the zodiac 3000 lamp on `Q41`, and public 58 the zodiac 4000 lamp on `Q46`. In the retained run every zodiac hit scores 3,000 while 42 is the lit value lamp and 4,000 while 58 is.

## Switches

All forty matrix addresses (five strobes by eight returns) are used, and the ROM's switch test displays each public address `N` as `N` (checked for every address 1 to 40, with the display flashing 0 when everything is open), so the manual's printed numbers are the public addresses. Every matrix contact is normally open: the manual calls them gold-plated contact switches adjusted to a 1/16 inch gap, the ROM treats public 1 as closed, and the retained switch test displays a switch's number while its public address is 1. The matrix drawing prints a capacitor symbol across the contacts of switches 7, 8, 10, 11, 15 to 21, 31, 32 and 36 to 40; no other switch has one.

- 1 to 3 coin chutes (left, centre, right), 6 credit, 7 tilt (ball roll and plumb bob in parallel, with a panel tilt), 8 slam, tilt board and vibration.
- 4 left spinner, 5 right spinner and 9 centre spinner. The manual calls 9 "SPIN TARGET (CENTER)" and puts it at the upper-left lane mouth; each closure scores 200 in the ROM.
- 10, 11, 17 to 21, 31, 32 and 38 to 40 are the twelve zodiac stand-ups; each lights its sign lamp and scores the lit zodiac target value, 1,000 to 4,000 (19 and 20 are discussed below).
- 12, 13, 14 left, right and centre thumper bumper skirts; 15 right and 16 left slingshot. The ROM scores 1,000 per thumper hit and 10 per slingshot hit.
- Three drop-target banks: 22, 23, 24 (left bank, bottom to top), 25, 26, 27 (upper-left bank, left to right), 28, 29, 30 (right bank, top to bottom). Each target holds its switch closed while down.
- 33 outhole, 34 right and 35 left outlane (5,000 each in the ROM), 36 right and 37 left star roll-over buttons (the ROM scored 4,000 for the first closure of 36, 2,000 for 37).
- Cabinet flipper buttons are public 82 (lower right) and 84 (lower left), declared by the Stern VPinMAME library; 81 and 83 are the generic upper-flipper positions and do nothing on this game. Each lower flipper's end-of-stroke contact is hard-wired, closed at rest, and is not a PinMAME address (the controller profile lists them as the two direct contacts).

**Switch 19 is Libra and 20 is Scorpio, against both printed pages.** The matrix prints 19 as SCORPIO and 20 as LIBRA, and the switch drawing puts 20 at the first target of the upper-right arch and 19 beside it. The machine itself is the other way round:

- The ROM lights the Libra lamp when 19 closes and the Scorpio lamp when 20 closes.
- On a machine with its factory harness, the target in front of the Libra constellation carries the white-orange wire, which the matrix gives to switch 19.
- A builder who wired a harness from the printed charts reports that the Libra target lit Scorpio and the Scorpio target lit Libra.

## Flippers, relay, general illumination, coin lockout

- The lower flipper circuits are hard-wired, dual-winding J-25-475/34-4500 assemblies on the 43 V solenoid supply. The cabinet button, not a driver transistor, switches each flipper, and the **flipper enable relay (public 19)** gates both. The ROM raises it when a credit starts a game, holds it until game over, drops it on a tilt and raises it again when the next ball is served; in attract mode the buttons do nothing. PinMAME publishes the generic flipper callbacks 46 (right) and 48 (left); it also sets 45 and 47 (`sLRFlipPow` and `sLLFlipPow`) in the same press, fabricating both bits together for a cabinet-wired flipper. Only 46 and 48 are addressable outputs in the controller profile, and no source here says which physical winding 45 or 47 stands for.
- The manual's solenoid list prints the relay's position as ENABLE REPLAY; the schematic names the load wired there the flipper enable relay. The ROM behaviour is the relay's, so the label here is the schematic's.
- Public 18 is the **coin lockout** coil, energized from power-up through attract mode and game over, as the manual says. The knocker is public 6; the retained ROM never fired it in the gameplay probes, so its address rests on the burn-in test order, the manual and the table's callback.
- **General illumination has no driver and is always on.** The transformer feeds it through fuse F5 without a relay, and PinMAME publishes no string for it. The definition lists four uncontrolled strings under `physical.output.gi`: 1 playfield (30 bulbs, all placed), 2 the upper and 3 the lower half of the back box (17 bulbs each on the one light panel photographed), 4 coin door. The retained table switches its own illumination on two seconds after start, for display only.
- Five momentary positions (public 9, 10, 13, 14 and 15) and two continuous ones (17 and 20) are wired but fitted with nothing: the manual's solenoid list prints them OPEN, the parts list names no coil for them, and the burn-in test fires them as part of its sweep. The schematic labels the public-20 load `BALL KICKER`; the manual and the parts list disagree, so it stays unused.

## Lamps

Fifty-nine lamp circuits are fitted and one (public 15, `Q6`) is not. The playfield carries the twelve zodiac sign inserts, the bonus star with 12,000 and 24,000, the eight spinner-and-bank values, the four zodiac target values, the 1X to 4X column, two outlane lites, the left-bank (extra ball) and right-bank (special) lites, two spinner lites, Shoot Again and eight inserts beside the star roll-overs. Shoot Again (public 11) is one SCR on two connector pins, one for the playfield insert and one for the back box. High score, game over, tilt and match are back-box lamps.

**The star roll-overs.** Four inserts stand beside each star. From the rear to the front they are printed SPOT ZODIAC TARGET, LITE (the other side's) SPINNER, SPOT ZODIAC TARGET and LITE SPINNER:

| Insert | Left star | Right star |
| --- | ---: | ---: |
| Spot zodiac target, rear | 57 | 57 |
| Lite spinner, rear | 41 | 47 |
| Spot zodiac target, front | 25 | 25 |
| Lite spinner, front | 9 | 31 |

The ROM chases them 57, 41 with 47, 25, 9 with 31 and back. A star hit while a spinner pair is lit lights the opposite spinner's lite (29 from the left star, 59 from the right), and the ROM then flashes the insert of that star alone. The retained table has no lamps 31 and 47 and lights those two inserts with 9 and 41.

**The bonus star.** The twelve inserts carry no numbers. Bonus 1K is the front one and the count runs clockwise, so 7K is the rear one. The retained table has the star turned by half, with 1K at the rear.

## Spatial evidence

Placements are normalized to the retained VPW table's playfield, whose picture is a scan of a bare board with its inserts, slots and holes cut out. Most devices keep the position of the table object that stands for them. Photographs of three boards, read without any table data, check those objects against the real openings and sockets, and they give the positions that the table lacks: the illumination bulbs, both contacts of each slingshot, and the kicker arms between them. The method, the pictures and the reads are in the [photo register excerpt](../../evidence/excerpts/stern.star-gazer.1980/photo-register.md), and the [spatial audit](../../reports/spatial/stern/star-gazer-1980.md) lists every check.

The manual's two location drawings (switches PDF 19, solenoids PDF 21) check the same placements a second time. They are sketches: where a number stands away from its device, as for the outhole and the flipper coils, the photographs decide.

## Mechanisms and ball path

- **One ball, no trough.** The ball drains into the outhole between the flipper bays (switch 33), the ROM scores the bonus, and the outhole kicker (public 12) kicks it to the shooter lane, where the player launches it with the plunger. A credit with the ball waiting kicks it at once and resets all three drop banks in the same moment.
- **Three drop banks**, each with a single shared reset coil (public 7 for the lower-left bank, public 3 for the upper-left bank, public 4 for the right bank, called LEFT DROP TARGET, TOP DROP BANK and RIGHT DROP BANK by the manual). Completing a bank fires its reset after a short pause; the retained ROM pulsed it several times. Hitting a target of the upper-left bank stops the flashing value lite and fixes the centre spinner's value; completing the lower-left or the right bank advances the bonus multiplier (to 10x); the lower-left bank's middle target scores the extra ball when lit; the right bank scores the special when lit.
- **Bumpers and slingshots.** The ROM fires each coil from its own switch: 12 fires public 5, 13 fires 11, 14 fires 8; 15 fires 1 and 16 fires 2 (the reversed-looking pairs are the ROM's own and confirmed one switch at a time). Each slingshot has two leaf contacts wired together, one behind each end of its rubber, with the kicker arm between them. The table has one wall per slingshot.
- **Tilt.** Closing public 7 in play dropped public 19 in the retained run; flippers and the centre bumper then did nothing until the ball drained and the next ball was served.

## Displays and sound

Four seven-digit player displays (controller indices 0 to 3, segment starts 1, 9, 17 and 25), a two-digit credits display (index 4, start 35) and a two-digit ball-in-play and match display (index 5, start 38). The manual's self-test text describes six-digit counts, but its attract description counts digits `1` to `7` and its recommended high-score levels reach 9,990,000, and the ROM's player displays have seven positions; the definition follows the seven. Sound is the Stern ST300 board and adds no playfield devices.

## Recreation checklist

- Build every address in the definition, including the seven wired-but-unfitted solenoid positions and public lamp 15, and keep printed numbers as aliases of the public addresses.
- One ball, outhole at the bottom centre feeding a shooter lane; three drop banks with one reset coil each, raised at game start and after completion.
- Flippers are cabinet-wired and gated by the enable relay; do not model a separate flipper driver.
- Light the 30 playfield illumination bulbs at power-up and leave them on. Five of them shine through the triangular openings behind the Libra, Scorpio, Aquarius, Aries and Taurus targets.
- Switch 19 is the Libra target and 20 the Scorpio target, although the matrix prints them the other way round.
- Give the right star its own lamps 31 and 47. They change with 9 and 41 in the chase but flash alone when a star is hit.
- Put bonus 1K at the front of the star and count clockwise. Do not copy the retained table, which starts at the rear.

## Sources

- IPDB 2346 (retained Internet Archive capture of the machine page) and the IPDB-hosted Stern manual and schematic scans: the manual is image-only, so every excerpt is a transcription read from the rendered page, with the printed numbers, wire colours and connector pins as printed, and a crop of the drawing where the fact is a drawing.
- Fourteen owners' and builders' photographs from four forum topics, with the builders' posts. Each photograph is listed as a source with its author, post and hash.
- The retained known-working VPX table (VPW v2.0.0), its pinned script and the retained Stern and core VPinMAME libraries.
- Runtime evidence: ten isolated LibPinMAME harness runs (burn-in on all three drivers, the solenoid test, the switch test over all forty addresses, and gameplay probes of coils, zodiac lamps, flippers, idle lamps and tilt), summarized in `evidence/runtime/by35/star-gazer-1980-harness.json`; raw runs, scenarios and hashes are listed there and ROM bytes stay external. Two later runs, the zodiac target values and the star roll-overs, are in `evidence/runtime/by35/star-gazer-1980-lamp-probe.json`.
- Pinned PinMAME source (`stgames.c`, `by35.c`, `by35.h`) for the driver declarations, the seven-digit layout, the lamp strobe and the cabinet-port rewrite.
