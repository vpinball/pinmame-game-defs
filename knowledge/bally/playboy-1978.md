# Playboy (Bally 1978)

Coverage: **author_ready**.

Bally game #1116-E, manufactured December 1978 (project date December 9, 1976), IPDB 1823, OPDB `GrkOB-MJVvl`. Four players, 18,250 units, design by Jim Patla, art by Paul Faris. IPDB lists the MPU as AS-2518-35; the manual's parts list prints "MPU A4 AS-2962-3". The sound board is the AS-2888-1 that PinMAME models as `SNDBRD_BY32`.

## Sources and how they are weighed

- **ROM behaviour** (pinned LibPinMAME harness at PinMAME `46e1a01a`, `evidence/runtime/by35/playboy-1978-harness.json` and `playboy-1978-awards.json`) decides every public address and every runtime semantic: the solenoid test pairs each printed number with a public output on all four ROM sets, the switch test shows each closed address, and gameplay and tilt probes tie switches to coils and lamps.
- **The manual and the schematics** (two IPDB scans: the 34-page manual for game #1116-E and the 9-page schematic set, which mixes Playboy's own sheets with reused ones: the cabinet wiring sheet W-1186-5c is titled for game 1112-E, and the MPU and transformer sheets carry other games' numbers too) decide construction, wiring, printed names and what is fitted: the solenoid and switch identification tables (manual PDF 21), Figure V (PDF 22), the operation, feature, adjustment, self-test and parts pages, and the lamp driver sheet W-1182-11c, the solenoid driver sheet W-1183-11c, the cabinet wiring sheet W-1186-5c, the plug connectors sheet W-1187-7c and the playfield wiring sheet W-1192-7c.
- **The known-working script** (HiRez00 and Apophis's 2023 VPX table, pinned in `vpxtable_scripts` as `Playboy (Bally 1978).vbs`) decides runtime bindings. It runs the seven-digit conversion `playboyb`. Its table is retained too (version 5.0, the "mods as of 8-25" edit saved 2025-08-27, whose embedded script equals the pinned one except for whitespace) and is the coordinate frame.
- **The apron cards** (IPDB picture `image-24.jpg`) give the points that the factory settings award for the extra ball and the specials.
- **Photographs** of real boards (Pinside and IPDB) decide where each part stands.
- **Pinned PinMAME** (`46e1a01a`, `src/wpc/by35games.c` lines 380-414 and 1852-1862) decides controller topology: `GEN_BY35`, `dispBy6` (`dispBy7` on `playboyb`), `FLIP_SW(FLIP_L)`, `lampCol` 0, sound board `SNDBRD_BY32`.

There are no open conflicts.

## Solenoids: printed numbers are test order, not addresses

The manual's solenoid table numbers eleven loads 01-11, and Figure V prints those numbers in squares. They are the order of the ROM's solenoid test, not public addresses. Three presses of the self-test button start the test, which fires one output at a time and shows its number on every player display; pairing each pulse with the number gives, identically on all four ROM sets:

| printed | load | public | connector (wire) |
| ---: | --- | ---: | --- |
| 01 | Outhole kicker | 7 | A3J1-5 (95) |
| 02 | Knocker | 6 | A3J2-5 (85) |
| 03 | Playboy Grotto kicker | 8 | A3J5-10 (74) |
| 04 | Left thumper bumper | 9 | A3J5-12 (75) |
| 05 | Right thumper bumper | 10 | A3J5-11 (78) |
| 06 | Bottom thumper bumper | 11 | A3J5-9 (71) |
| 07 | Left slingshot | 12 | A3J5-15 (85) |
| 08 | Right slingshot | 14 | A3J5-14 (83) |
| 09 | Drop target reset | 13 | A3J5-13 (80) |
| 10 | Coin lockout door | 18 | A3J2-8 (36) |
| 11 | K1 relay (flipper enable) | 19 | on the A3 board |

The known-working script binds 6 (knocker), 7 (outhole), 8 (the Grotto ball stack) and 13 (the drop target bank) to the same loads, and gameplay agrees for every playfield coil: the slingshot switches fire 12 and 14, the bumpers 9, 10 and 11, the Grotto rollover the kicker 8, and the fifth drop target, a game start and each drain fire the reset 13. The script's `SolCallback` lines for 9, 10 and 11 are empty strings commented "Light as flasher"; those are the thumper bumper coils, and the table's Bumper objects kick the ball themselves as VPX collision objects, while their hit events only pulse switches and play sounds.

Every playfield coil hangs from +43 VDC (wire 60, A2J1-6); all but the flippers take it through the "1A. S.B." playfield fuse (wire 30 after the fuse). The parts list gives the Grotto kickback, outhole kicker, thumper-bumper and slingshot coils as AN-26-1200, the knocker AR-26-1200, the drop target reset NO-24-1400 and the coin lockout FO-36-7000.

Public 1-5 and 15 have no load and never assert after the power-on reset. Public 15 needs a note: it is A3J5-8, wire 18, which the plug-connector sheet prints "N/U (18)" and the solenoid sheet leaves unlabelled, but the playfield sheet draws an unnamed coil on it beside the right slingshot, with its winding drawn open at the lower end. Nothing else knows that coil: the solenoid table and the parts list name no eleventh playfield coil, Figure V numbers none, the script binds nothing to 15, and the ROM's solenoid test and gameplay never fire 15. The same pin is the drop target reset on Harlem Globetrotters, whose sheets are the same Bally templates, so the drawing reads as template residue. The record keeps 15 unused and states the drawing on the device.

## Continuous outputs

The four continuous outputs come from the A3 sheet's CONT. 1-4 drivers, published at 17-20 in PIA order:

- **18, the coin lockout** (CONT. 4, PB5, Q19, A3J2-8, the solenoid sheet's "COIN LD."; the cabinet sheet's "COIN LOCK OUT" L1, fed +43 VDC on wire 40 from A2J2-2). The ROM raises it at power-up and holds it energized in attract and play. A coin drops it for about a second; while the outhole bonus counts down the ROM drops it and raises it twice before the kick.
- **19, the K1 flipper-enable relay** (CONT. 1, PB6, Q15, on the A3 board, labelled FLIPPER ENABLE RLY., its line on A3J4-8 FLIPPER DISABLE). Raised from game start to game over; a tilt drops it and the flipper buttons then do nothing. The start-up pulses it once for a fraction of a second.
- **17** (CONT. 2, PB4, Q17) and **20** (CONT. 3, PB7, Q18) have no load: the solenoid sheet takes them to J5 pin 7 and J2 pin 15, both printed N/U, the plug sheet prints A3J5-7 "N/U (81)" and leaves A3J2-15 blank, and they assert only in the power-on reset pulse that drives all four continuous outputs together for a few tens of milliseconds.

## Switches

The printed switch numbers are public addresses: Bally numbers the five-column matrix sequentially, and the ROM's switch test shows every number from 01 to 40 when that address closes (checked on `playboy` and `playboyb`). Five presses reach that test (the fourth ends the cycling solenoid test). The game wires five columns: the playfield strobe connector A4J2 carries ST0-ST4 and the cabinet strobe connector A4J3 ST0-ST1, so 41-48 are unused, and the test shows nothing for them. Column 2 (9-16) holds only door and cabinet switches; the playfield sheet draws its ST1 column with unlabelled switches and prints wire 93 on A4J2-2, where the plug-connector sheet draws a wire with no number.

The manual prints six switches with no description (12-15, 34 and 35), Figure V has no circle for them and the sheets label none, so they are unused; the switch test reads them, which proves only that the matrix position exists. Slam 16 aside, four addresses carry parallel contacts: 7 (the panel tilt under the playfield, which the playfield sheet draws at ST0/I6 on A4J2, and the plumb bob and ball roll tilts in the cabinet, which the cabinet sheet draws at ST0/I6 on A4J3) and 24 (the left and right flipper feeder lanes; the script writes 24 from both `sw24` and `sw24a`), and 36 and 37 (two leaf switches at each slingshot). Slam 16 is printed "(2)" and the cabinet sheet draws two slam switches on it. The playfield sheet draws a capacitor across the #5 key target, the five Playmate targets, the rollover button and the three thumper bumper switches.

All switches are leaf assemblies "adjusted for a 1/16" gap in the open position", the tilts are explicitly "normally open", and the ROM reads every one active at public 1 on a matrix it reads uninverted, so every contact rests open.

Several names differ between the manual and the sheets; each device note quotes both. The playfield sheet calls 30 "ROLLOVER BUTTON" (the manual's "ARROW R.O. BUTTON"), 31 "5000 ARROW LANE" ("RIGHT LANE R.O."), 32 "GROTTO KICKBACK" ("PLAYBOY GROTTO R.O.") and 33 "100 PT DROP TARGET REB." ("DROP TARGET REBOUND"; the general operation page says rebounds score 10, but in play the ROM scored 100 for it, as the playfield sheet prints). The VPinMAME Bally library calls 11 and 10 coin 1 and coin 2; those are Bally-wide defaults, and the manual calls 10 Coin I (left) and 11 Coin II (middle).

## Flippers

Two flippers, AQ-25-500/34-4500 each. The buttons are not matrix switches: the plug-connector sheet wires them to the solenoid driver (A3J2-1 R. FLIP. SW., wire 10; A3J2-2 L. FLIP. SW., wire 20), and each reaches its coil line (A3J1-9 R. FLIP. COIL, wire 70; A3J1-8 L. FLIP. COIL, wire 40) only through a K1 contact, so the flippers work only while the ROM holds 19. The coils take +43 VDC before the playfield fuse. The playfield sheet draws two windings on each flipper with a contact beside the upper winding and prints no label on either contact.

PinMAME models the buttons with its generic flipper column: holding public 84 (left) raises 47 and 48, and holding 82 (right) raises 45 and 46, while 19 is up; after a tilt holding them raises nothing. The two members of each pair rise and fall together; neither is a physical winding or end-of-stroke signal. The known-working script drives `LeftFlipper` from 48 and `RightFlipper` from 46.

The column's other six positions are unused. In `core.h`, 81 and 83 are its lower-right and lower-left end-of-stroke bits, 85 and 87 the upper-right and upper-left end-of-stroke bits, and 86 and 88 the upper-right and upper-left button bits. The driver declares `FLIP_SW(FLIP_L)` only, so PinMAME's flipper mask holds just 82 and 84: it never sets the other six and nothing reads them; holding 81 or 83 in play changed nothing.

## Lamps

Sixty main-board circuits; `lampCol` is 0, so there is no auxiliary board. Public lamps 1-15, 17-31, 33-47 and 49-63 exist and 16, 32 and 48 are decoder holes. The address chain follows the board: `public = 16 * d + a + 1` from `by35_lampStrobe`, and the AS-2518-23 board takes each decoder output through its own SCR to fixed connector pins. This record takes that board chain from the Kiss and Harlem Globetrotters records (same board) and reads the function on each pin from this game's lamp driver sheet W-1182-11c and plug-connector sheet W-1187-7c, which agree pin for pin; the playfield sheet W-1192-7c repeats the J1 and J3 lines.

The ROM confirms the chain wherever gameplay reaches a lamp: the four top key rollovers put out their key lane lamps (4, 20, 36, 52) and light their Grotto lamps (6, 22, 38, 54); the #5 key target lights Grotto #5 (7), GROTTO 25K (21) and 2X (55); the Playmate targets light their lamps (8, 24, 40, 56), and the fifth puts them out and lights the rollover button (25) and E.B. ARROW (57); the fifth drop target lights DROP TAR. SPECIAL (53) and LEFT OUTLANE (60); the rollover button and the right lane step the bonus from 2K (17) to 3K (33) to 4K (49); a tilt lights TILT (61). The 4K step settles one disagreement between the sheets: the playfield sheet prints A5J3-1 as "BONUS 1K", while the lamp driver and plug-connector sheets print it "BONUS 4K" and the ROM lights it after 3K. A5J1-18 is BONUS 1K on all three sheets.

Forty lamps are on the playfield (1-9, 17-25, 33-41, 43, 44, 49-57, 59 and 60); they are exactly the lamps the known-working script maps to playfield lights. Fourteen are back box lamps on A5 J2, which the sheet marks TO BACK BOX; this sheet set has no Table "B" routing any J2 pin to the playfield. They are the player-up lamps (15, 31, 47, 63), the player-count lamps (14, 30, 46, 62), Ball In Play (13), Match (27), High Score To Date (29), Game Over (45), Tilt (61) and Shoot Again (11). Shoot Again is the second branch of public 11's SCR (A5J2-21, wire 47): this game's lamp driver sheet draws SCR Q3 to both it and A5J1-26, which is N/U. The playfield S.P.S.A. insert is public 43 on A5J3-22, and the sheet draws its SCR, Q40, to A5J2-9 (N/U) as well. The ROM lights 11 and 43 together when the rollover button awards the extra ball.

Six lamps are not used: 10, 12, 26, 28, 42 and 58. Every pin their SCRs reach is printed N/U on the lamp driver, plug-connector and playfield sheets, and the ROM lights them only in the lamp test, which flashes every circuit; no game step in the retained runs lit them. The lamp column of the playfield sheet draws one lamp symbol per line, N/U lines included, so it gives no bulb count, and this record asserts none.

## General illumination

The general illumination has no switch and no driver. The transformer sheet (PDF page 5) feeds it from a 7.3 VAC winding through the 20 A fuse F5, and the wiring sheets call the bus 5.9 VAC. It is on whenever the machine is on, and no PinMAME output reports it. The record has one device for each string:

| string | bulbs | supply | return |
| --- | ---: | --- | --- |
| Playfield | 26 | A2J1-8 (wire 10), A2J1-5 (wire 70) | A2J1-1 (wire 50), A2J1-2 (wire 40) |
| Back box | 15 | A2J3-11 (wire 10) | A2J3-2 (wire 50) |
| Back box | 14 | A2J3-10 (wire 70) | A2J3-1 (wire 40) |
| Coin door | 3 | A2J2-1 (wire 38) | A2J2-5 (wire 41) |

The playfield sheet draws a single lamp symbol for the playfield string, so its bulbs are counted on photographs: nineteen in round openings of the board, four beside the slingshots' leaf switches, and one in the cap of each bumper. The bumpers have no line on the lamp driver sheet, their caps are lit on a machine that is switched on, and on wired boards sleeved leads run from the bare general illumination wires into them.

The known-working script switches its playfield G.I. light collections (GI_a, GI_b, GI_Extra) from lamp 13, Ball In Play (`UpdateMultipleLamps`, lines 646-663). That is a visual proxy in that table, not this machine's wiring: lamp 13 is a back box lamp on A5J2-22, and a recreation that copies the script's G.I. behaviour blanks its playfield lighting whenever the ball-in-play lamp is off. The parts list's only lamp is the #44 bulb (E-125-22).

## Mechanisms and rules a recreation needs

- **Outhole.** One ball, no trough. The ball drains into the outhole between the flippers (switch 8); the ROM adds the bonus (times the lit multiplier; a tilt cancels it), counts it down while toggling the coin lockout, and the outhole kicker (7) serves the ball to the shooter alley, firing the drop target reset (13) in the same step. A credit with the ball in the outhole starts the game: the ROM fires 13, raises K1 (19) and kicks the ball with 7 a few seconds later.
- **Drop targets** (switches 1 at the top to 5 at the bottom, reset 13). A bank of five targets down the right side of the upper playfield, with the rebound switch 33 behind it and the right lane rollover 31 to its right. Knocking down all five the first time lights the side outlanes for 25,000 and the second time scores a special; option S22 holds the special lit until collected (ON) or until the ball drains (OFF). In play the fifth target down fired the reset and lit DROP TAR. SPECIAL (53) and LEFT OUTLANE (60).
- **Playboy Key feature** (top key rollovers 21, 20, 19, 18 for keys 1-4, the red #5 key target 17). The five keys are lit at the start of a game; each rollover puts out its lamp and lights the matching Grotto lamp. Completing the five keys advances the bonus, relights the keys and lights 2X (55), then 3X (39) in its place, then 5X (23) in its place together with the special (51). Both stay lit after the fourth set, which scores the special, as every later one does. Option S23 remembers keys made from ball to ball, S29 ties keys 2 and 3, and S30 ties keys 1 and 4.
- **Playboy Grotto** (rollover 32, kicker 8). An upper left kickback lane down the left wall. The ROM fires the kicker 8 when the ball reaches switch 32, returning it to play; the Grotto scores 1,000 to 5,000 and advances the bonus once per lit Grotto lamp (6, 22, 38, 54, 7), plus 25,000 with all five lit (GROTTO 25K, 21). The ROM also fires 8 once at start-up.
- **Playmate targets** (switches 29 March, 28 May, 27 January, 26 July, 25 September, top to bottom on the left; lamps 8, 24, 40, 56, 9). Five white targets that score 500 and advance the bonus when lit, and light the first time they are hit. The manual says lighting all five the first time lights the rollover button for an extra ball and the second time for a special, and the ROM does so: 25 with E.B. ARROW (57), then 25 with SPECIAL ARROW (41).
- **Rollover button** (switch 30, the star rollover; lamp 25). It advances the bonus by one step, scores 5,000 at any time and collects the extra ball or special the Playmates light it for. What it awards depends on the option switches S14 and S15, which the manual describes only for the high score levels. The ROM was run under all eight settings of S14, S15 and S31:

  | lit for | setting | award |
  | --- | --- | --- |
  | extra ball (25, 57) | S15 on | 5,000 and the extra ball: 11 and 43 come on, and the next drain keeps the ball in play |
  | extra ball (25, 57) | S15 off | 25,000 |
  | special (25, 41) | S14 and S15 on | 5,000 and one credit |
  | special (25, 41) | every other setting | 55,000 |

  The instruction card gives the same 20,000 and 50,000 on top of the button's 5,000. With S31 on, an award that is not collected stays lit for the next ball; with S31 off the drain puts it out. After a collection 57 or 41 goes out and 25 stays lit while the ball is in play. PinMAME's defaults have S14, S15 and S31 off.
- **Outlanes** (22 right, 23 left; lamps 44 and 60). Lit for 25,000 by the drop targets; option S24 lights both (ON) or alternates the lit side (OFF), and in play the lit side moved with the rollover button, the right lane and the feeder lanes.
- **Bonus.** 1,000 to 39,000. The lamps 1, 17, 33, 49, 2, 18, 34, 50, 3 and 19 show 1K to 10K; from 11K the 10K lamp (19) stays lit beside the lamp of the units, and from 20K the 20K lamp (35) takes its place. It goes up one step for the right lane rollover, the rollover button, the #5 key target and each lit Playmate, one to five for the Grotto. The 20,000 super bonus and the multipliers are remembered from ball to ball.
- **Thumper bumpers and slingshots.** Three bumpers (left 40/9, right 39/10, bottom 38/11) and two slingshots (left 37/12, right 36/14); the ROM fires each from its own switch, in play and in the switch test. The caps are lit by the general illumination. The general operation page gives 10 points for a bumper that is not lit, but that page is not written for this game alone: it also describes a spinner, which Playboy does not have.

## Variants

Five drivers, one physical machine.

- `playboy` is the 1978 production ROM set (743-14_1.716 and 743-12_2.716, U6 720-30_6.716, sound 729-18_3.123), the reference for this record.
- `playboyb` (catalogued 2004, Bally/Oliver; `driver.c` dates it 05/05) is a seven-digit display conversion: `dispBy7`, one 2732 game ROM `play2732.u2` and the U6 `3032d7.bin`, the same sound ROM. It needs seven-digit display hardware and is recorded as compatible with display overrides. The known-working script runs it.
- `playboyc` (Free Play rev. 3) and `playboyd` (/10 scoring free play), both catalogued 2008 by Bally/Oliver, pair `play2732.u2` with the U6 ROMs `strekc.u6` and `strekd.u6` on the standard six-digit displays. They change firmware only and are recorded as identical.
- `sexygirl` is the Arkon conversion kit of 1980 (IPDB 2106): a wired playfield with the Playboy layout, a new backglass, and a projector that shows a pin-up picture on a screen in the playfield. Pinned PinMAME loads the Playboy production ROMs with the same CRCs under this name, so the driver runs this machine's firmware unchanged, and it is recorded as identical. The kit's own EPROMs, which IPDB says need an unusual MPU jumper setting, are not what PinMAME runs, and nothing retained describes how the projector is driven; a Sexy Girl recreation's projector is outside this record.

All four ROM sets the harness ran (`playboy`, `playboyb`, `playboyc`, `playboyd`) fire the same solenoid-test outputs in the same order, publish the same sixty lamps and thirteen solenoid addresses, and fire the same solenoids for the same gameplay stimuli; `playboy` and `playboyb` show the same forty switches in the switch test.

## Displays

Four six-digit player displays (controller indices 0-3, segment starts 2, 10, 18, 26), a two-digit credit display (index 4, start 35) and a two-digit match and ball-in-play display (index 5, start 38); the parts list counts five A1 display driver boards. On `playboyb` the player displays are seven digits starting at 1, 9, 17 and 25.

## Spatial placement

Every playfield device has a validated position in the frame of the retained table (`Playboy (Bally 1978).vpx`, bounds 952 x 1980.3). The table's playfield picture is a retouched picture of a whole bare board, and photographs of real boards, bare and with their parts, from above and from below, are registered to it (`tools/seeds/bally/playboy-1978-photo-register.json`). A device sits on the table object the script binds where that object lies within 0.02 of the opening in the real board, and on the opening itself where it does not. The spatial report lists every opening, its checks and the fits.

What the photographs show that the table does not:

- **Playmate targets.** The table's target walls stand about 0.023 to the right of the slots in the board. The positions are the slots.
- **Slingshots.** Each has two leaf switches behind its rubber, at both sides of the kicker's arm, wired in parallel. The table has one wall for each slingshot.
- **Grotto.** Its opening has a narrow rear part, in which the leaf switch 32 stands, and a wide front part above the bracket of the kicker 8. The table uses one kicker object for both.
- **Rebound switch 33.** An upright blade behind the middle of the drop target bank, in the stem of a T-shaped opening.
- **Drop target reset coil.** It hangs below the board, toward the front end of the bank, and no opening shows it. Views of three boards from below do not settle its place, so its position is a projection: the middle of the bank it lifts, measured on bare boards. The spatial report gives what the photographs say of the coil itself.
- **Panel tilt.** A weighted leaf switch on a bracket under the board, to the right of the outhole. The position is the bracket's front screw.
- **Lamps.** Each insert has one bulb. The star rollover button is lit from below by lamp 25, and lamp 59 is a bulb on the board below the apron's credit window.

**The crossed bumper handlers.** The script's `Bumper2_Hit`, the upper right bumper, pulses 38, and `Bumper1_Hit`, the bottom bumper, pulses 39. Figure V prints 38 beside the bottom ring and 39 beside the upper right ring, the playfield sheet names 38 BOTTOM BUMPER and 39 RIGHT BUMPER, and the ROM answers 38 with the bottom bumper coil (11) and 39 with the right bumper coil (10). The table hides the mistake because its Bumper objects kick the ball themselves as VPX collision objects; a recreation that copies the handlers and drives its bumpers from the ROM will kick the wrong bumper. The record places 38 on the bottom bumper and 39 on the upper right one.

**Figure V** is a second check only. The manual's drawing prints several numbers beside a lamp insert or a wall instead of the switch, among them the Playmate targets, the #5 key target and the right lane rollover, and its other numbers mostly lie within 0.07 of the positions here.
