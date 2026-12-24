# Williams Grand Lizard (1986)

Williams model 523, IPDB 1070, April 1986. The three production drivers grand_l1,
grand_l3 and grand_l4 share physical hardware. The L-4 root retains U26 L-3
and U27 L-4; L-3 changes U27 and L-1 uses its own game pair. All share the same
CPU/sound topology and physical playfield. OPDB identity is G4XPZ-M7Zob.

The definition is complete: every device is named, counted and placed. The
"Settled questions" section says how the last open points were closed.

## Controller and physical construction

The pinned emulator is 46e1a01a0f73dc5ce163d98db1ae435883ecc450.
GEN_S11X chooses the System 11 controller contract, eight matrix columns,
64 lamp channels and no custom outputs. There is no A/C multiplexer, printer
or sound-overlay expansion. Every public switch/solenoid/lamp address has an
explicit disposition, including unused ranges. Switches are ordinary contact
circuits; s11's uninverted read with no invSw mask presents a closure at 1.
Factory switch parts and photographs identify leafs, buttons, tilts and
microswitches; normally_closed is never inferred from a table object's initial
occupancy.

Cabinet buttons 82 (right) / 84 (left) drive the synthetic flipper states.
FLIP_SWNO(0,48) copies only right 82 to lane-change 48; zero means no left copy.
Matrix 47 is factory Not Used despite the table's gratuitous left-key write.
Both upper/lower flippers on one side move together. 45/46 and 47/48 are virtual
paired states, not independent CPU coils or measured winding timing.
Physical EOS and lane-change contacts are separate parts. The preliminary
power sheet omits upper-left and draws EOS contacts incorrectly; final
production tables/assembly distinguish all four coils and closed-rest EOS.

The standard display layout has four seven-character player rows and four
separate one-digit controller callbacks. Ball In Play/Match uses starts 0/8
(indices 4/5), Credits 20/28 (indices 6/7). Player starts are 1,9,21,29.
These are backbox devices.

## Ball handling and mechanisms

Three balls begin in the trough. Outhole 10 and kicker 1 collect the drain;
positions 12 (feed end lower-right), 13 (center), 14 (rear upper-left) advance as
balls roll; feed 8 serves shooter 11 for the mechanical plunger. The parts list
reverses Left/Right words for 12/14 against the explicit matrix positions;
the list and its spelling remain transcribed. The wires on the machine follow
the matrix.

Playfield Tilt 9 is a long leaf with a weight at its end, below the front left
corner of the playfield. A hard nudge closes it.

The four-target flash bank D-10883 has two independent pair resets 3/4 for
20/21 and 22/23. The rear three-bank D-9355 has one reset 2 for 25-27. Targets
latch down and keep their switches closed until physically raised. Reset
plungers/plates, guides, retract springs and microswitch adjustment determine
actual recovery; no electrical coil-to-sensor relationship is invented.

The lock lies under the left (A) ramp but is a shot of its own. The ball passes the
three LOCK arrows to the right of the ramp's mouth, follows the bend round under the
ramp and rolls forward down the lane at the left wall. The first ball rests in the
eject hole on 34, the next two behind it on 33 and 32.
Output 5 drives the release-end C-8492 eject cam. Three locked balls, or one/two
plus top release target 24, starts multiball. The ROM supplies retries/rules;
the recreation must move balls and update serial occupancy realistically.
32 and 33 are microswitches whose bent wires reach into the slot of the lane, 34 has
a flat lever over the eject hole.
The script's sw34 kick direction/speed and magnet strength 12 are tuning,
not physical factory measurements. Held sensors may trigger retries or startup
switch reports; the game can compensate scoring after 60 balls without a switch.

The lizard head stands over the point where the two ramps meet. Below it a
U-shaped bracket carries the two eye flash bulbs, outside its sides, and the
microswitch of the ramp tongue (42). A ball shot into the left ramp opens the
gate of switch 31 at its front end, one shot into the right ramp that of 29. Either
climbs to the rear, turns into the head, runs over the switch's wire and comes out of
the mouth down the forked tongue onto the upper playfield. The rules award the ramp
only when the ball has gone up "and through the Lizard head", so 31 or 29 comes
first and 42 completes the shot. A ball that falls back closes only the first one.

Slingshots 17/18 have physical trigger contacts separate from scoring 43/44.
PinMAME's ssSw map deliberately uses the scoring bits to emulate the triggers
when enable 23 is on. Output 19 is a right flasher, not a third bumper: this
machine has no pop bumpers. Contacts, kick arms and rubber tension return the
ball and open the switch after impact; exact motion is table-owned.

Magna-Save outputs 9/10 drive relay 5580-09613-00, which powers A-8447 magnetic
assemblies near the left/right outlanes. 45/46 are cabinet request buttons.
L-I-Z earns left units; A-R-D earns right units. Isolated ROM depletion runs
settle left lamps 42-44 and right 45-47: three requests exhaust one group and
the next two no longer energize its relay. The manual drawing and retained
table visual bindings place those number groups on the wrong sides; physical
side/order follow the matrix, rule descriptions, separate relay responses and
the corrected lamp map. Do not reproduce the mirrored visual shortcut.

## Lamps, flash lamps and general illumination

Lamps 1-6 are backglass indicators and 51 is unfitted. Game Over (1) has two
bulbs in parallel, the other five one each. The table comments out
five backglass assignments and 51; commented code does not establish absence.
Lamp row/column connectors, transistor identifiers and all 64 literal matrix
labels are preserved in the excerpts. Light overlays and copied LightNb glow
helpers in the table are not bulb sockets.

| Output | Bulbs | Where |
| ---: | ---: | --- |
| 6 | 2 | beside the lock lane under the left ramp |
| 7 | 2 | behind the L-I-Z targets; beside the left return lane |
| 12 | 2 | rear left corner; in front of the three drop targets |
| 13 | 4 | two behind the lizard's eyes; two at the top centre of the backbox insert board |
| 19 | 2 | behind the right standup target; beside the right return lane |

GI 11 interrupts backbox/cabinet lighting through power-supply relay contacts
and 3J8-6/7. It switches 35 bulbs of the insert board and one bulb above each of
the two coin mechanisms. The playfield GI branches 3J8-8/9 to 8J4 bypass that
relay. The table's PFGI dims the playfield rendering as an artistic shortcut.

The playfield's own general illumination is always lit while the machine is on.
No output switches it, so the definition has no device for it. Its 27 sockets
are here for a recreation that wants them (x from the left, y from the rear):

| Socket | x | y |
| --- | ---: | ---: |
| gi-g01 | 0.414 | 0.038 |
| gi-g02 | 0.729 | 0.044 |
| gi-g03 | 0.872 | 0.037 |
| gi-g04 | 0.531 | 0.062 |
| gi-g05 | 0.651 | 0.072 |
| gi-g06 | 0.172 | 0.079 |
| gi-g07 | 0.15 | 0.11 |
| gi-g08 | 0.853 | 0.119 |
| gi-g09 | 0.916 | 0.159 |
| gi-g10 | 0.076 | 0.171 |
| gi-g12 | 0.194 | 0.221 |
| gi-g14 | 0.774 | 0.256 |
| gi-g15 | 0.857 | 0.28 |
| gi-g16 | 0.84 | 0.329 |
| gi-g17 | 0.674 | 0.334 |
| gi-g18 | 0.121 | 0.34 |
| gi-g20 | 0.447 | 0.375 |
| gi-g21 | 0.374 | 0.389 |
| gi-g22 | 0.639 | 0.381 |
| gi-g23 | 0.783 | 0.41 |
| gi-g24 | 0.441 | 0.439 |
| gi-g25 | 0.067 | 0.441 |
| gi-g27 | 0.862 | 0.561 |
| gi-g28 | 0.182 | 0.67 |
| gi-g29 | 0.216 | 0.738 |
| gi-g30 | 0.729 | 0.67 |
| gi-g31 | 0.696 | 0.739 |

Coin-lockout output 16 drives two lockout coils in parallel, Coinco 404603-2,
one beside each of the two coin mechanisms.

## Settled questions

- **Order of the A-R-D targets.** The manual's switch drawing puts 40 at the rear
  left and 38 at the front right. The row wires on three machines, the inserts and
  the retained table all say the reverse: 38 (A) rear left, 39 (R) middle, 40 (D)
  front right. The table's objects carry the letters in reverse, but they pulse the
  right addresses.
- **Flash bulbs.** The manual's drawing does not count them. Photographs of three wired
  undersides show two sockets on each of 6, 7, 12 and 19, joined by a wire. Four insert
  boards show the two bulbs of 13 in the backbox. One owner has written the bulb
  types beside the holes of the bare board, with the same result.
- **Coin lockout.** The cabinet diagram draws two windings. Four photographed coin doors
  have two coin mechanisms with a lockout coil each.
- **Ramp tongue switch.** The head hides its wire on every photograph. The manual draws the
  bracket and the ramps to one scale, and cameras fitted to two machines locate the
  parts around it. The table's trigger lies 0.017 from the result.

## Evidence

The production 52-page manual and preliminary 34-page schematic manual are
retained with immutable hashes under the external manuals root. Full matrix
and parts tables, source-contract excerpts and tightly cropped wiring regions
travel with this contribution. Two retained local VPX builds share the
3rdaxis/Slydog43 ancestry, so they do not confirm each other. Their script mappings
agree with the pinned corpus script, the manual and the ROM runs.

Positions come from owners' photographs of bare boards, undersides and assembled
machines, fitted to a flat picture of a bare playfield and each confirmed on a second
page. The spatial report lists every read, check and projection. Runtime traces use fresh
state directories; host-written switch readback is not presented as ROM evidence.
