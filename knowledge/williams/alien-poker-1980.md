# Alien Poker (Williams 1980)

Coverage is **author-ready**. Addresses, names, wiring and mechanisms come from the Williams
booklet, the pinned PinMAME source, retained runs of the `alpok_l6` ROM and the known-working
script. The placements are measured on the retained table's playfield picture, which photographs of
two bare boards confirm, or on photographs fitted to it. The six production drivers are separated
from Oliver Kaegi's physical multiball conversion, which has its own record.

## Identity, variants and source roles

The October 1980 Williams booklet 16P-501-103 identifies model 501. Verified IPDB 48 and OPDB
G4yen-MD12Y identify the same production game. Pinned PinMAME 46e1a01a declares GEN_S6,
System 6A seven-digit displays and a common init for L-2/L-6, French speech and the free-play fixes.
French sets replace speech ROMs; the ff patch restores the knocker when Adjustment 18 selects
free play. These changes do not add hardware. The 2006 catalog date on alpok_b6 is a firmware
date and does not establish a second factory manufacture year.

The retained JPSalas 1.0.1 table (metadata date 29.12.2017) supplies runtime bindings and exact geometry;
its embedded script runs alpok_l6. The pinned vpxtable_scripts sidecar has matching parsed I/O
signatures but different bytes. The standalone sidecar is a later/different script and is not
substituted into the extraction. Manuals govern physical fitment/wiring, PinMAME source governs
transport, and actual ROM display responses settle diagnostic roles. Production photographs
corroborate count, side and order. Original manuals, images, table and ROM bytes remain external.

## Switches, polarity and service controls

All 64 matrix positions, five negative service inputs, eight synthetic flipper positions and
18 published DIP positions have explicit dispositions. Factory 44–64 are unused; a stale ROM
display is not evidence of non-fitment. Numeric and zero-padded switch aliases remain available.
The matrix is sequential, column-major; it is not column-times-ten notation.

The System 6 read path returns the raw row byte and alpok has zero invSw. In the retained Test 03,
each fitted contact 1–42 is independently closed at public 1 and the ROM displays its own number.
That read path plus active-level proof establishes normally-open construction for contacts 1–42. The original
drop-target contacts are mechanical sliders over horseshoe PCBs, not optos or ordinary leaf
contacts. They remain closed while the target is fully down. Cabinet tilts include the plumb bob,
ball-roll and slam inputs; playfield tilt 31 is a separate assembly.

Right cabinet input 82 is copied into matrix 43 on every core update; a consumer drives 82.
A single-write held probe proves the copy and synthetic 45/46 pair. Left 84 drives 47/48 without 43.
The factory contact behind 43 is a second leaf pair on the base plate of the lower right flipper,
beside the end-of-stroke pair. Photographs of four machines show it with its own diode and the
matrix wires WHT-ORN and GRN-BLU. Its blades stand apart while the flipper rests, so it is normally
open. Two owners also describe it on that flipper. Figure 4 draws a dashed 43 beside the *upper*
right flipper, which has no such pair in any of the photographs; the photographs are followed.
The other flipper-column positions have no fitted function in this driver. The table redundantly
writes 43 before s6.vbs writes 82; that is a table defect with no separate effect, not a conflict
about the physical machine. Hardware EOS switches act locally on the cabinet-wired flipper coils;
the synthetic pairs do not measure winding current or EOS timing.

The coin-door controls are Advance(-7), Auto-Up/Manual-Down(-6) and High Score Reset 8.
CPU diagnostic(-5), sound diagnostic(-4) and Master Command Enter(-3) are board controls.
Manual-Down/Advance enters diagnostics; Auto-Up advances tests, Manual-Down steps within a test.
The manual's Master Command 8/7/6 are public DIP 17/18/19: zero audits, restore defaults, auto-cycle.
The lower CPU function bank is explicitly unused; unassigned positions gain no invented function.
Sound options 1/2 are the two modeled sound-board command bits. The booklet does not name their
game-specific settings, so none is invented. The service pushbuttons read 1 only while pressed, so
their contacts are open at rest.

## Outputs and display roles

All 23 standard/special/game-on outputs, synthetic 45–48 and 64 lamp cells are enumerated.
Sound lines 9–13 are meaningful command lines. Output 16 is the cabinet coin-lockout
coil; output 23 enables the flipper relay and special circuits. Lamp 49 is explicitly unused. No separate
System 6 public GI group is fabricated for the table's local illumination effects.

Figure 3 reverses left/right jets 18/19; Table 3, the driver's switch slots and isolated gameplay
agree on 18=right and 19=left. The literal print is preserved. Full connection/part-number columns
are transcribed; no connector pin is borrowed from a generic/sister-game chart. The booklet calls
the sound board's ROM “Sound ROM 2,” while the selected driver loads sound3.716; the filename is
recorded without assuming the printed board label and dump name use the same numbering.

Player displays are indices 0–3, seven digits at segment starts 1, 9, 21, 29. Ball-in-play tens/units
are indices 4/5 at starts 0/8; credits are 6/7 at 20/28. The s6.c layout comments reverse those names.
The ROM proves the roles: coin makes 6/7=03; Start makes 6/7=02 and 4/5=1 with a blank tens digit. Coil test shows selector
01–22 at 4/5 and test 02 at 6/7; switch test shows the contact number and test 03 respectively.
All eight exported layouts are backbox/service display subdivisions, not eight physical glass
assemblies: the two one-digit pairs together form the four-digit credit/ball window.

## Mechanisms, ball paths and failures

The production game uses one ball. It drains under the apron, closes switch 9 and is kicked by coil 1 into
the feed path to the shooter lane. The manual plunger launches it. BallRelease in the VPX is
the final shooter-lane proxy; Drain is a virtual ball-transfer object. The real outhole is a
slanted opening under the apron, a little right of the middle. The blade of switch 9 reaches into it, and coil 1
stands beside it. Oliver's before-conversion photo confirms the original single coil.
Startup/new-game ROM activity releases/drops the bank and resets targets; held contacts after
an attempted reset can provoke retries. No measured mechanical timings are claimed.

Three saucers hold the ball on Spade 15, Club 22 or Heart 29 until coil 2, 15 or 3 ejects it back to
the open field. They advance P-O-K-E-R and other awards; production has no added multiball trough
or lock-release apparatus. A ball or stuck contact that remains after an ejection can be retried.
Kick angles, strength, physical travel and animation delays are table-owned tuning.

The five diamond targets run 10, J, Q, K, A, with contacts 42, 34, 26, 18, 10. Outputs 4, 5, 6, 7, 8 individually
raise the corresponding target; 21 releases/drops the whole bank. Each target slides through
guides, is retained upright and falls with spring bias; its full-down horseshoe contact remains
closed until raised. Original bank photographs show five separate coil/plunger mechanisms and
the perpendicular shared release. A generic D8362 common-lift bank from the parts catalog is
structurally different and must not be substituted. No unsupported assembly part number is assigned.

The factory rules reset an out-of-order drop individually, reduce its lit value and enable the
Spade saucer to increase it. In-order completion earns the lit Royal Flush value. Original owner
rebuild reports document friction/hanging just above playfield level, contact/PCB wear and weak
springs allowing rebound upright. These are attributed failure observations, not factory repair
procedures. Replacement NMP sensors in the same thread are outside factory construction.

Four jet assemblies pair 35→17(center), 37→18(right), 36→19(left), 38→20(bottom); left sling 13→22.
The scoring switch and dedicated special trigger belong to the same mechanism, with game-on 23
gating the response. The coil strikes the ball, and the mechanism returns mechanically. The
retained gameplay isolates these address pairs. Its first bumper step overlaps startup resets;
those extra resets are not attributed to the bumper.

Left button 84 operates the left flipper; right 82 operates both right flippers and lane change.
The spinner is passive and pulses 17; lamp 18 shares its spinner award with Royal Flush 3X. Its
crank reaches the switch through a hole beside the blade.
The playfield tilt 31 is a leaf switch with a long weighted blade, screwed to the underside between
the lower flippers.
Open-field returns, fixed rebound surfaces, the four King lanes and the manual shooter complete
the ball path. The recreation owns geometry, rubber response, spring strength and coil tuning.

## Lamps, general illumination and positions

The eight-by-eight factory lamp matrix supplies all identities and wires. Lamp 37 feeds two
extra-ball arrows, at the Heart Ace saucer on the right and the Club Ace saucer at the rear. Lamp 18
feeds the Royal Flush 3X insert and the spinner's 1000 when lit insert. Both have two placements.
Every other cell has one lamp. The table's second bumper lights, flash helpers, reflections and
insert overlays are not extra sockets.

Lamp 56 lights the credits window in the apron: a single socket below a round hole in the bare wood,
near the left end of the apron. The table's `l56` stands in another place.

An insert lamp is placed at the insert's opening in the board. The bulb stands in a socket below it.
Coils are placed at the part that they move, and each leaf switch at its hole in the board.

General illumination is not switched. The booklet's solenoid table has no relay for it, and System 6
publishes no channel for it, so the record has no G.I. device and does not place its bulbs. The bare
boards show their holes, most of them under the plastics.

See the machine's spatial JSON for exact hashes, object names, transformations, projections and
checks; the committed compact runtime evidence is recomputed from retained raw traces by
tools/alien_poker_runtime.py. The original source and extraction manifests use distinct roots.
