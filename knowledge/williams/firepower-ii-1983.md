# Firepower II (Williams, 1983)

Coverage is **author-ready**. Addresses, wiring, controller read paths, displays
and mechanisms come from the factory manual, the pinned source, photographs and
isolated L-2 ROM runs. The placements come from photographs of two bare boards,
three wired undersides and three playfields, fitted to the playfield picture of
a retained table; `reports/spatial/williams/firepower-ii-1983.md` lists them.

## Identity

Williams model 521, IPDB 857, OPDB GRWYk-Mb5OV. The visually checked cover is
16-521-101, July 1983. IPDB says August 1983; Pinside says June 1983. These
month differences do not alter canonical year 1983. The old OPDB attachment's
1983-01-08 is retained as an identity link, not evidence of a January release.

Only fpwr2_l2 belongs to this original Williams record. wldtexas belongs to
unknown-manufacturer.wild-texas, a separate physical_conversion, IPDB 5500,
unknown manufacturer and null year. Tony Turner's IPDB hardware account and
Theonlylilo's successful Pinside repair describe changed coils/flippers and
a replacement single-EPROM MPU. The retained MPU photo shows the changed
CPU layout. Shared PinMAME init/routing and clone ancestry do not establish
physical identity. No OPDB identity has been invented for the conversion.

## Controller and complete address dispositions

System 7, GEN0x10000, s7_dispS7. Switches and lamps use column-major
(column-1)*8+row numbering. The complete transcriptions preserve all 64 cells,
wire colours, connector pins, drive transistors and Table 4 footnotes.

Services -7/-6 are Advance/Auto-Up; -5 CPU diagnostic; -4 sound diagnostic.
-3 is generic Master Command Enter scaffolding. The normal production
adjustment interface is the coin-door service pair. Matrix 1-49 is wired
except 21 Not Used. Matrix 50-64 is Not Used. 13 is a virtual lane-change
copy of right button 82: core_updateSw overwrites direct 13 writes every
frame. Button 84 is left. Generic flipper-column 81/83/85-88 is unused.
Transport holes -2..0 and 65..80 are not invented inputs.

DIP 1/2 are fitted sound-board switches entering s67s_cmd_w. DIP 3-8 is
undeclared. The emulator exposes F/D bank bits 9-24 through s7_dips_r:
Enter held selects inverted nibbles on PA4-7. They are optional virtual
configuration inputs, not sixteen fitted CPU switches. The CPU BOM item 24
lists DS1/DS2, 8 STD DIP switches, quantity 2; the assembly view of the same factory drawing has no such footprints. Logic
PDF 24-25 wires those PA pins to the IC34/IC35 diagnostic display. The
independent production photo 50056 shows that display and resistor packs
without visible DS1/DS2 banks, supporting the no-fitted-banks disposition.
DIP resistor packages IC28/29/37 are not switches. These transport bit
names are not factory software adjustment numbers.

Outputs 1-25 include coils 1/2/3, the Type 83 flash lamp 4, power-board GI relay 11,
bell 15, two parallel coin-lockout loads 16, six specials 17-22, and game-on 25.
Table 4 marks 5-10/12-14 Not Used; Test 02 still pulses them. 23/24 are swept
PIA slots without fitted circuits on the six-special-driver board.
25 enables specials and driver-board Z1 flipper returns. K1 and Z1 differ.
45/46 follow right 82 and 47/48 follow left 84 while 25 is enabled. These are
used virtual power/hold callback states that assert together; they model
neither separate physical coils nor EOS timing. Custom 51-60 is unavailable
because this game has no custom callback; 26-44/49-50 are transport holes.
Lamps 61-64 are Not Used; 65-96 is absent auxiliary-column space (lampCol0).
System 7 publishes no separate GI channel. Output transitions do not fit loads.

Four seven-digit player displays map callback 2/3/0/1. Four single-digit
fragments at 4/5 and 6/7 form ball/match and credits. s7_dispS7 offsets are
1/9/21/29 and 0/8/20/28 respectively. Photographs verify physical segmented
displays. Synthetic DMD 8 is an emulator render, not fitted hardware.

## Ball movement and mechanisms

The ball ramp is a slanted channel below the apron. Its opening runs from the
drain at (0.525, 0.953) to the thrower at (0.877, 0.854). A drained ball lies on
leaf switch 9 at the left end, and outhole coil 1 kicks it along the ramp. Two
balls wait at the right end: the first on the wire of microswitch 10, the second
on that of 11. Thrower 2 puts the first ball into the shooter lane, where it rests
on 12 until the player's plunger launches it. The ROM serves with 2 on Start and
repeats 1 while 9 is held. A host ball move is not ROM feedback. Hold occupancy
contacts while a ball rests there and release them when it leaves. The source
script models 9, 11 and 10 with two balls.

Saucer 23 holds the first ball while 2 serves the second. Release 24 fires 3
before 23 is cleared, starting two-ball play. During multiball, saucer entries
score 5,000 and eject immediately (manual operation). A coil does not directly
close a ball-presence contact. The passive orbit runs from the spinner 18 at the
left past the gate 19 at the rear left and leaves through the wire arm 40 at the
rear right; completion fires flash lamp 4. The passive ramp crosses the playfield;
gates over its two ends work 14 and 15. It awards its lit value, mystery or extra
ball; there is no ramp actuator. The upper orbit's wire
ball preventer is passive (photo 60457), with no invented output.

FIREPOWER letter targets 25-33 are standups, not a resettable drop bank.
16/17 are separate scoring standups; 20/22 are upper rebound contacts.
The IPDB feature count uses different categories; it is not a reason to
delete documented contacts. A-B-C-D 34-37 advance 2x/3x/5x and right-flipper
lane change. Letter groups light jets and the timed bonus-holdover orbit
award; repeated completions light return lanes, ramp extra ball and specials.
Operation and construction excerpts retain the award progression.

Four jets and two slings have separate scoring and direct-power contacts.
PinMAME synthesizes specials 17-22 from 47/48/41/42/43/44; these are not
public power-switch inputs 65-70. Each relation was exercised in gameplay.
Two flippers use dual-wound SFL-19-400/30-750-DC coils and local EOS contacts,
cabinet-switched through Z1. Physical geometry, tuning and pulse duration
remain consumer/table parameters; they are not invented from callback width.

Ordinary matrix contacts are normally open in the factory schematic;
the uninverted read path and Test 03 closure display agree with that
construction. Ball occupancy is not a normally-closed contact. New controlled
runs show plumb 1 warns twice through GI 11 then tilts on the third closure;
playfield 49 tilts immediately. Slam 7 ends play on its first closure and
resumes the attract sequence. These are exact L-2 observations under the
retained initialized settings, not universal adjustment thresholds.

## Lighting and source contradictions

Backbox 1-5 and 40, playfield Shoot Again 6, and separate Bonus Holdover 8/23 are
preserved. PDF 51 BACKBOX labels for 45-48 conflict with the game-specific
location drawing, the undersides and the photographs from above; the lamps are on
the playfield. Reprints within the manual are one source.

Ball in Play is lamp 40, on the insert board behind the backglass. A photograph of
the back of that board shows six sockets with a diode along the lower edge. The
glass names them, from the left as the player sees them, Game Over, Highest Score,
Shoot Again, Ball in Play, Match and Tilt. Five are soldered to one bare column
wire. The Ball in Play socket has its own yellow-green wire, the colour of
column 5; 40 is column 5, row 8. Figures 1 and 2 name 40 Ball in Play. PDF 41 draws
it on column 1 and row 6, the circuit of playfield Shoot Again 6, and PDF 51 marks
40 NOT USED; neither fits the photographed board. The ROM lights 40 on Start and
clears it on tilt. The retained scripts omit 40.

Flash 4 is one large clear bulb under the orbit's arrow at the rear right, beside
a small board with two resistors, on two photographed undersides. Table 4 and
Figure 5 print Flash Lamps in the plural. The repeated 8L2 designation also labels
thrower 2; connector pins preserve separate circuits.
K1 on the power board opens the common 6.3 VAC GI leg when energized; four
fused branches serve two playfield groups (one also cabinet) and two insert
groups. Each is 5 A slow-blow. Z1 on the driver board gates flipper returns.
The GI excerpt transcribes all four branches. PDF 35/41 swap insert fused
pins; PDF 35/48 versus 50 disagree on playfield colours/pins. These are wiring
details, retained literally without turning public device identity into a
conflict. Table 4 versus solenoid schematics also disagrees on 19/21/22 pins,
colours and an omitted 22 footnote; structured values follow the game table.

The playfield has 22 general-illumination lamps. Each stands in a hole of the
board in a socket without a diode: two in the rear corners, three in the island
left of the lanes A-B-C-D, two between the lanes, one in the island right of them,
two each behind the targets F-I-R and E-P-O, five along the right side, one at
the left edge and two in each slingshot. The undersides show 21
of them; the front hole of the left island is under the harness there and shows its
socket from above.
The jet bumpers' bulbs are matrix lamps 41-44, not general illumination.

## Recreation artifacts and evidence

Two exact pinned corpus scripts remain candidates; the supplied table has
not been confirmed to launch or play. Newer 1.1 has ChangedLamps 6-39/41-60, virtual render
doubles and callbacks 1/2/3/4/11/15. It writes unfitted 57/58 for flippers
and clears 57 on left release. S7 library writes 82/84 correctly first.
The older script says unverified and pulses 39 from both outlane handlers;
left outlane is 38. These are script defects, not physical source conflicts.

Newer 1.1 also sets vpmNudge.TiltSwitch=7. The inspected installed s7.vbs
routes the mechanical-tilt key to core.vbs DoMechTilt, which pulses that
configured switch. Controlled L-2 runs distinguish 7 slam from 1 plumb and 49
playfield tilt. Repair the recreation's nudge/plumb route to 1. The separately
retained installed libraries are hash-pinned; no exact table library version
or successful launch is claimed.

The PDF was retained 2026-10-29T23:57:07Z, SHA256
c601834cd57c8cf01423355304d487f3143d92ef1374187344d264eab7e6e6d8.
Complete table transcriptions and native drawing crops are in the excerpt
folder. Source-owned originals remain external. The retained-input manifest
pins 72 source files, native frames, photo/page metadata and 16 gallery
resources with original attribution/rights. Sources include exact URLs,
acquisition times and hashes; none grants redistribution of originals.

Runtime evidence pins the ROM archive/member identity, 46e1a01a native build,
explicit initialization trace/NVRAM and every scenario/raw run. Each run
uses a fresh directory seeded only with that initialization NVRAM.
Test 02 pairs selectors 1-25 with public outputs; slow Test 03 displays 1-49
and blank 50-64, including scanned but physically unused 21. The initial
450 ms sweep missed multiplexed numerals; its 2200 ms successor is distinct.
A repeated pulse masks lane-change overwrite; the one-shot control and
button 82 display establish the actual copy path. Keyboard/simulator are off.

## Placements

The frame is the playfield picture of the read-only FirePower II (Williams 1983)
1.1.vpx, SHA256 225acbf289239139e069886ebc1c7ba9754905a348ca2aba9f1a3822b1564eeb,
bounds x 0..1000 and y 0..2000, normalized in player view. `spatial-method.md`
describes the fits, names the part that stands for each device and lists what was
not used.

The playfield tilt 49 is a leaf switch below the board at the front left. The
placement marks the weight at the end of its long blade, the part that moves when
the board is struck. It lies outside the controls of every picture, but two
machines show it in the same place within 0.0141 and both pictures pass the
hold-out of the extrapolation rule. The contact stack stands about 0.07 of the
width to the right of the weight and 0.05 of the length nearer the player; its
place is only rough. The retained table draws nothing for this switch.

Contacts are placed where they stand, not where the table's script senses the
ball: 14, 15 and 19 at the holes under their gates, 18 at the hole beside the
spinner and 40 at the pivot of its wire arm. A recreation puts its gates and the
spinner across the lanes beside these points.

The embedded Windows-1252 script has SHA256
7a177b7170ea7113eccd11ba0c8ba232b534dcd92162495dc44b77bfdcf17922.
Its dampener scales x/y once, whereas the corpus version scales x/y/z twice.
I/O bindings agree. The contributor confirms the exact table has not been tested
in play.
