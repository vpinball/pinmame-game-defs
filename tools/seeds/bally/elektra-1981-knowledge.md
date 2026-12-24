# Elektra (Bally, 1981)

Coverage is **author ready**. The switch, solenoid and lamp names come from the game #1248 manual and
its schematic sheets, and the ROM's own solenoid and switch tests confirm how each printed number reaches
its public address. The positions come from photographs of the boards of several machines and from the
manual's location drawing.

## Identity and drivers

Elektra is Bally game #1248: IPDB 778, OPDB GRVld-MDE3l, made December 1981, 2,950 units
([IPDB identity](../../evidence/excerpts/bally.elektra.1981/ipdb-identity.md)). It is the first solid-state
game with three playfield levels: a main playfield, a raised top panel and a lower level (the "mini
playfield") under the main playfield.

Pinned PinMAME (`by35games.c` 1382-1406, revision 46e1a01a0f73dc5ce163d98db1ae435883ecc450,
[source](../../evidence/excerpts/bally.elektra.1981/pinmame-source.md)) declares two drivers:

- `elektra`: the production set, with U2 857-04 and U6 720-53, plus the Squawk & Talk sound ROMs 857-01, 857-02 and 857-03.
- `elektraa`: Oliver's 2004 free-play conversion (rev. 1). It replaces only U6 with 7536fn and changes no
  hardware, so it maps to this machine as identical firmware.

`INITGAME2(elektra, GEN_BY35, elektraDisp, FLIP_SW(FLIP_L), 8, SNDBRD_BY61, 0x80)` declares the following:

- eight auxiliary lamp columns (A9);
- the Squawk & Talk board;
- display flag `0x80`, the extra two-digit display.

## Displays

Displays 0-3 are the four seven-digit player displays, display 4 is credits (two digits from 35) and
display 5 is match/ball in play (two digits from 38). Display 6 is Elektra's own two-digit "ELEKTRA
UNITS" feature display, 6A1 in the backbox, at digits 44-45. Pinned `by35.c` strobes it from PIA1 port
B bit 7 (lines 339-341). The backbox sheet wires the same A4J4-8 line to 6A1. The seven displays are six
assemblies, all in the backbox: displays 4 and 5 are the two halves of the backbox sheet's CREDIT DISPLAY
5A1, and the player displays are 1A1-4A1.

The harness also reports an eighth display, index 7: a 128x32 layout that pinned `libpinmame.cpp`
generates from the segment data for any game without a dot-matrix display ("Additional DMD generated from
segment data"). The machine has no such display and the definition lists none.

## Switches

The [page 22 switch table](../../evidence/excerpts/bally.elektra.1981/manual-page-22.md) names all 40
matrix positions. Public = 8 x strobe + return + 1, and the ROM's switch test displays the same number.
The playfield sheet ([W-1192-33](../../evidence/excerpts/bally.elektra.1981/playfield-wiring-p44.md))
draws every contact normally open.

Several numbers carry more than one physical contact. The matrix cannot tell them apart, so a recreation
must wire every listed object to the same address:

| Switch | Contacts |
|---|---|
| 2 | two leaf switches left and right of the outhole |
| 15 | three normally open tilts ([page 5](../../evidence/excerpts/bally.elektra.1981/manual-page-5-tilts.md)): a panel tilt under the playfield, a plumb bob on the left of the cabinet and a ball (roll cage) tilt above it |
| 16 | two slam contacts |
| 21-23 | one top-panel target and one lower-level target each |
| 25, 26 | a spinner on the main playfield and a lower-level rollover button each |
| 27, 28 | three top-panel rollover buttons each |
| 29-31 | one middle red target and one lower-level target each |
| 32 | two 10-point rebounds |
| 38 | two shooter-lane rollover buttons |
| 39, 40 | two leaf switches behind each slingshot rubber |

On the cabinet sheet, CR10 feeds the plumb bob and roll cage tilts together from ST1. The panel tilt
hangs under the front right of the playfield and is the only one of the three with a position.

The [panel parts list](../../evidence/excerpts/bally.elektra.1981/manual-page-14-parts.md) gives target colours and parts: blue ASE-2911-83 for
33-37, green ASE-2911-85 for the top targets 21-23 and the lower 2X target 7, red ASE-2911-82 for the
middle targets 29-31, red ASE-2911-87 for the back target 20, and amber ASE-2911-86 for the six
lower-level targets on 21-23 and 29-31.

Other switches:

- **Switch 5** is a separate contact on the left flipper button ([cabinet sheet](../../evidence/excerpts/bally.elektra.1981/cabinet-wiring-p43.md)). The rules use it to rotate the flashing left blue target. PinMAME's synthetic left button is 84, and it does not copy that column into the matrix, so a recreation asserts 5 and 84 together.
- **Switch 17** is the lower-level flippers' E.O.S. input. [Figure V](../../evidence/excerpts/bally.elektra.1981/manual-page-23-figure-v.md) draws a contact at each lower flipper.
- **Switches 41-48** form column ST5 (wire 72, A4J4-8). That line is PB7, the same line that strobes the feature display. The playfield sheet draws unlabelled template symbols there, no sheet wires a contact, and the ROM's switch test shows nothing for them.

The diagnostic inputs are:

| Input | Diagnostic | Source |
|---|---|---|
| -7 | cabinet self-test button | wired from A4J3-1 |
| -6 | MPU S33 | pinned `by35.c` raises NMI from it |
| -5 | Squawk & Talk diagnostic | pinned `by35.c` and `by35snd.c` |

The [option-switch tables](../../evidence/excerpts/bally.elektra.1981/manual-pages-10-12.md) name all 32 DIPs. The rules on pages 8-9 ([transcription](../../evidence/excerpts/bally.elektra.1981/manual-rules.md)) say which game feature each liberal/conservative switch governs. With PinMAME's default option switches, the lower level needs 10 Elektra units.

## Solenoids

The [page 22 solenoid table](../../evidence/excerpts/bally.elektra.1981/manual-page-22.md) prints test
numbers 01-11. The ROM's solenoid test, observed in the harness, pairs them with public outputs:

| Test | Public | Device | Part |
|---|---|---|---|
| 01 | 6 | knocker | AR-26-1200 |
| 02 | 10 | top saucer | AO-27-1300 |
| 03 | 11 | right saucer | AO-27-1300 |
| 04 | 8 | left slingshot | AO-26-1200 |
| 05 | 9 | right slingshot | AO-26-1200 |
| 06 | 12 | in-line drop target reset | NO-26-1900 |
| 07 | 7 | outhole kicker | AO-27-1300 |
| 08 | 13 | lower-level saucer | AO-27-1300 |
| 09 | 17 | right outlane gate | GA-34-4000 |
| 10 | 18 | coin lockout | FO-36-7000 |
| 11 | 19 | K1 flipper-enable relay | |

Public 20 is the PB7 strobe described above and drives no coil. PinMAME publishes the continuous nibble
inverted and accumulated over its solenoid update, so 20 does not follow the individual strobes (in the
lower-level run it stays high from 8.3 s while display 6 keeps changing); read display 6 for the units. Outputs 1-5, 14 and 15 are unfitted. The
playfield sheet draws five unnamed coils whose supply line is unconnected; no parts-list entry or table
row matches them, so they are a drawing template.

The known-working v2.0.7 script binds output 18 to backglass lighting effects, and the retained 2020
script binds nothing to it. The manual's coin lockout is the machine's wiring; the v2.0.7 binding is a
table effect.

## Flippers and the solenoid expander

Elektra has six flippers on three levels:

- a main pair on the main playfield;
- a top pair, each top flipper fed through an N.O. contact on the main flipper of its side, so the two fire together;
- a lower-level pair.

PinMAME's synthetic outputs 46 (right) and 48 (left) each stand for all three windings on their side;
45 and 47 duplicate them. K1 (19) enables the flippers.

During the lower level, auxiliary lamp output 102 drives the solenoid expander A15. Its SOLENOID EXPANDER
RELAY moves the +43 V supply from the main and top pairs to the lower pair. The rest of the
[playfield sheet](../../evidence/excerpts/bally.elektra.1981/playfield-wiring-p44.md) for this circuit:

- the self-test push button for the lower flippers shorts line 82 to ground;
- a bulb loads that line, a #44 on the [A15 schematic](../../evidence/excerpts/bally.elektra.1981/flipper-relays-p49-p52.md); it stands beside the board under the playfield and lights nothing the player sees;
- each main flipper has an N.C. end-of-stroke contact across one winding; opening it at end of stroke leaves both windings in series.

Both retained scripts choose which pair moves from the lower saucer switch 8 instead of from output
102. That is not equivalent: in the lower-level run, 102 comes on at 68.6 s, but switch 8 opens only when
the lower ball leaves the saucer at 74.0 s, so in between the scripts still move the main and top
flippers while the machine has already moved their power to the lower pair. A recreation should
select the pair from 102, as the relay does. The
relay picks which pair inside 46 and 48 gets power, so the record does not list it as gating them;
K1 (19) is the only gate recorded. K1 sits on the solenoid driver A3 ([W-1183-37c](../../evidence/excerpts/bally.elektra.1981/flipper-relays-p49-p52.md)):
PB6 drives it through Q15, and its contacts join each cabinet flipper button to its flipper coil line.

## Lamps

The [lamp harness](../../evidence/excerpts/bally.elektra.1981/playfield-wiring-p45.md), the
[backbox sheet](../../evidence/excerpts/bally.elektra.1981/backbox-wiring-p46.md) and the
[auxiliary lamp driver sheet](../../evidence/excerpts/bally.elektra.1981/aux-lamp-driver-p48.md) give
every A5 and A9 output a connector pin and a name. The [A5 lamp driver schematic](../../evidence/excerpts/bally.elektra.1981/a5-lamp-driver-p47.md)
(W-1182-37) gives each A5 output its SCR. Seven A5 SCR lines also branch to a second connector row:
lamp 11 reaches SHOOT AGAIN on A5J2-21 and the N/U pin A5J1-26, and lamps 12, 27, 28, 43, 44, 59 and
60 each reach one N/U pin beside their named one.

The A9 board (AS-2518-52) has no fourth address line. Its MC14028 decoders therefore cover selectors 0-7,
and selectors 8-14 alias selectors 0-6 on the machine. Selector 7 (public 72, 88, 104 and 120) is
printed N/U on each decoder, and no SCR is fitted there.

Pinned `by35.c` keeps the four-bit selector and skips only selector 15, so PinMAME could publish
selectors 8-14 at their own addresses (73-79, 89-95, 105-111 and 121-127). No program strobes them: the
only loop that writes lamp data to the board counts the selectors from 0 to 7 in both ROM sets, and the
display interrupt latches 15. They are recorded as unused mirrors of the lamps that the board would light.

Outputs that are not plain lamps:

| Output | What it drives |
|---|---|
| 63 | G.I. flasher driver 1A17 ("TOP PANEL"): the general illumination of the main playfield and the raised rear board, 39 bulbs; on in play, off during the lower level |
| 118 | G.I. flasher driver 2A17 ("LOWER PANEL"): the lower level's 14 bulbs; on only during the lower level |
| 102 | the solenoid expander relay described above |

Each driver gates a triac on the power module that switches the 5.9 VAC return of its string
([playfield sheet](../../evidence/excerpts/bally.elektra.1981/playfield-wiring-p44.md),
[W-1253 b](../../evidence/excerpts/bally.elektra.1981/gi-flasher-p50.md)). The sheet has only these two
G.I. loads on the playfield and no string that is always on. When the lower level starts, the whole upper
playfield goes dark and only the lower level is lit. The
strings of the back box and of the coin door are not switched at all.

The backbox lamps are:

- the four Elektra run-up inserts A-D (9, 25, 41, 57, two bulbs each);
- the four clouds (119, 103, 87, 71);
- shoot again (11), ball in play (13), match (27), high score (29), game over (45), tilt (61) and a second tilt lamp (117).

Both scripts light the shooter-lane stars with 9 and 25. That is a proxy: the manual draws those lamps in
the backbox run-up insert.

The two tilt lamps divide the work. A tilt of the main game lights 61. A tilt while the lower ball is in
play lights 117 and not 61, until that ball is back in its saucer; 61 then lights for two seconds. The
[second pair of runs](../../evidence/runtime/by35/elektra-1981-lower-tilt.json) shows both. The ROM writes
the arrows of the lower targets as groups of four outputs, 68, 84, 100 and 116 on the left and 69, 85,
101 and 117 on the right, so 117 also comes on with lower-level target progress.

Outputs 47, 58 and 116 have no lamp. The sheets print their pins N/U, and photographs of the auxiliary
lamp driver show no wire on the pin of 116.

## Ball path and mechanisms

The two balls of the main game wait in the outhole, in the bare front wood under the apron:

- A drained ball rolls down a metal rail to the low end of a slanted cut-out, the ball trough, and rests on switch 1, whose white button stands there.
- Switch 2 has a contact on either side. A wire at the rail works the left one, and a wire bow that stands in the trough works the right one.
- The outhole kicker (7) lies on top of the wood to the right. Its plastic arm throws the ball at the low end into the shooter lane.
- A shot up the lane can reach the raised rear board through the top shooter-lane rollovers (38).

The main playfield has:

- the in-line drop targets: 18 in front, 19 behind it, then the captive ball and its back target 20;
- one reset coil (12) for both drops;
- the two spinners (25, 26);
- the middle red targets (29-31);
- the left blue targets (33-37);
- the right saucer (3, kicker 11);
- the slingshots (39, 40);
- the outlanes (13, 14), with a gate on the right outlane (17) that the middle red targets open.

The top panel carries:

- the top targets 1-2-3 (21-23);
- the rollover buttons (27, 28);
- the special rollover (24);
- the top saucer (4, kicker 10).

Multiball is two balls: a ball locked in the top saucer and a second in the right saucer release
together. Locking both awards an extra ball when self-test position 16 is set to 03 or 02; at 02 it
scores 25,000 instead if same player shoots again is already lit, and at 01 it always scores 25,000.

The lower level holds its own fourth ball in the lower saucer (8). The level runs like this:

1. With enough Elektra units, the next drain starts the lower level.
2. The upper G.I. 63 goes off, and 118 and 102 come on.
3. The lower saucer kicker 13 fires once and serves the lower ball.
4. The lower-level targets share 21-23 and 29-31 with upper targets, its rollover buttons share 25 and 26 with the spinners, and 7 is its 2X target. The left targets are 1, 2, 3 (21, 22, 23) from front to rear, and the right ones 4, 5, 6 (29, 30, 31) from rear to front.
5. With the option switches PinMAME defaults to (S14, S15, S16 and S24 OFF), the lower ball's return to 8 ends the level: the ROM fires 7, 12 and 18, restores 63 and clears 102 and the lower lamps.

Elektra time, the units on display 6, counts down during the level. The
[page 12 adjustments](../../evidence/excerpts/bally.elektra.1981/manual-pages-10-12.md) change how the level ends:

- with S15 ON, the lower outhole kicker serves the ball again until all Elektra time has run out;
- S15 OFF with S24 ON carries any remaining time to the next ball;
- S16 ON keeps play going after time runs out until the ball drains.

## Spatial evidence

Elektra has three boards: the main playfield, a raised rear board 69 table units above it and the lower
level 79 units below it. The [spatial report](../../reports/spatial/bally/elektra-1981.md) gives every
check. In short:

- **Main board.** The playfield picture of the known-working table (version 2.0.7) is a scan of a real board with its openings cut out, and it fills the table's bounds. Photographs of four boards from above and of two wired undersides confirm its openings and give the holes that it lacks.
- **Raised and lower boards.** The manual's [Figure V](../../evidence/excerpts/bally.elektra.1981/manual-page-23-figure-v.md) draws them in place. Fitted on 30 inserts, slots and stars of the main board, the drawing puts all of them within 0.004 of the measured openings. The boards' own photographs, of three machines each, then give their sockets and holes, and four photographs of assembled playfields show both boards where the drawing puts them.
- **Left targets.** The five targets stand in one long slot of the main board and divide it evenly. Bare boards give the slot's ends; the drawing puts the row about 0.015 too far right.
- **Front end.** The outhole, its switches and the credit indicator lie in the bare wood in front of the last insert. They are extrapolated from photographs of two boards each; the panel tilt is enclosed by the corner and the step of the wood.

The positions of the known-working table's own objects are not used. Its lights over the inserts serve as
a check that every lamp number is under the insert that its name asks for, except for two arrows of the
lower level that the table exchanges.

What to know when building a table:

- The slingshot coils (8, 9) and the drop-target reset (12) are placed at the middle of what they act on, the saucer coils at their saucers, and every flipper at its shaft.
- The bonus multipliers 2X and 3X (10, 26) are on the left of the playfield, 3X behind 2X, and 5X (42) is on the right.
- The credit indicator (59) is a bulb on a bracket at the left end of the front wood, under the apron.
- Lamps 7, 23 and 39 stand in the rear part of the openings of the middle red targets.
- **Lower right targets.** The arrow inserts print 4 at the rear and 6 at the front. Switch 29 and lamp 69 therefore belong at the rear, and switch 31 and lamp 101 at the front. Figure V numbers the targets the other way round, and both tables follow it, but the wire colours at the sockets and targets of two real machines agree with the inserts.
- **Raised rollover stars.** The numbers of the six stars (lamps 14, 30, 46 up the left lane and 62, 15, 31 down the right one) are not printed on the board. The lamp sheet puts #1 in the left lane, and the ROM's light patterns ask for one lane per three numbers; that #1 is the front star of its lane follows the scripts.

Both scripts carry table effects that are not the machine's wiring. The shooter-lane stars light with the
backbox lamps 9 and 25, and the v2.0.7 table lights the lower-level stars with 102 and 118. Both also
light the SPECIAL WHEN LIT insert below the bonus numbers with 53, the special rollover button's lamp,
and neither uses 51, which is that insert's own lamp. The older 2020 table pulses switch 23 from its
rebound wall; the known-working script pulses 32. The known-working script's left spinner pulses 25,
like the right one, where the switch table, Figure V and the 2020 script have 26.
