# SlugFest (First Model), Williams 1991

Coverage: **partial**, with only the placement of a few parts open. SlugFest is a pitch-and-bat game and not a
pinball machine: a motor rolls a ball at the player, who swings a bat at seven card targets behind the field. Its
inputs, outputs, mechanisms and both ROMs are settled. The section on positions at the end names the parts whose
place rests on a single source.

## Physical identity and firmware

The April 1991 manual 16-60001-101 and verified IPDB 3281 page establish Williams
SlugFest first model 60001, manufactured March 1991, two players, a WPC Dot Matrix
bat/baseball redemption game. Its original card dispenser is A-14471. The blue
Double inserts, white base squares, red instruction banner under the glass and
red cabinet trim distinguish this version in photographs. The retained user-supplied
VPX is DancingCan's 1.2, with Roccodimarco, Tab and Destruk ancestry and the embedded
VPW physics/sound credits. It selects `sf_l1`; no differently named table or edition
supplies its coordinates.

Pinned PinMAME `97aa922bf8e4b6970126192ec1ac1fb0305a4f62`, `bowlgames.c:477–502`,
groups production `sf_l1` and its `sf_d1` LED Ghost Fix on the same `sfGameData`,
`wpc_mDMDS`, WPC-DMD generation `0x4` and three sound ROMs. The LED fix changes
lamp timing, not the physical inventory. This project's shared pre-Fliptronic
controller profile is named `pinmame.wpc-alpha`; that profile name does not turn
this game's 128x32 DMD into an alphanumeric display. It has no physical flippers,
no copied matrix-flipper inputs, no declared custom mechanism handler and no
extra lamp columns. The DMD occupies the rear upright speaker/display assembly;
its callback index is 0.

The parts supplement 16-9190-B explicitly gives model 60021 a separate operations
manual 16-60021-101 and says its assemblies are identical except for the dispenser.
Original A-14471 and revised A-14471-1 share the gear motor and board but have
different magazine/pressure/lock parts and original A-14315/A-14316 versus revised
A-17231/A-17232 optical parts. Model 60021 also has documented artwork changes.
IPDB 6023's model 60121 lacks sufficient retained documentation for a validated
hardware/year/ROM compatibility claim. These are related physical versions, not
duplicate owners of `sf_l1`. This record's baseline remains 60001; full reproduction
of later dispensers and ticket conversion is not claimed.

Amendment 3 changes screen A-14563 to A-14811 from serial 730516; Amendment 4
changes hinged door A-14612 to A-14940 from serial 731027. These first-model
production changes are not new ROMs. Amendments 1/2 change pricing/redemption
defaults and presets: the later factory baseline is 25c per inning/$2 for nine
innings, one card per quarter or six tickets per quarter. The ROM's operator
configuration controls awards; do not implement one obsolete default in table
physics. The ticket dispenser is an alternative operator configuration, not a
second card motor on the same playfield.

## Controller contract and physical construction

The definition enumerates all dedicated inputs 1–8, all 64 matrix positions 11–88,
the generic flipper column 111–118, eight CPU option bits, solenoids 1–50, all 64
controlled-lamp positions 11–88 and GI callbacks 0–4. Every unfitted printed matrix
cell remains visible. The two blank lamp cells 87/88 are recorded as blank in the
excerpt, separately from explicitly printed Not Used switch and coil cells.

Controls 25/26/31–38 are on the separate control panel. Button 26 requests the bat,
37 starts one player and 38 two players. Four pitch buttons 32/33/34/35 request
fast/change-up/curve/screw; one-player mode lets the ROM choose a pitch. 31 is
Pinch Hit, 25 Steal Base/Run, 36 Throw Out Runner/Boo. Dedicated switches 1–4 are
coin chutes; 5–8 are credit/escape, volume-down/down, volume-up/up, test/enter.
Coin door 22 is held active while running the table, and constant 24 is held active.
Unjammed 28 is an operator acknowledgement button, normally released. The table's
held-active healthy-state substitution is a table defect, not a construction fact
or a canonical startup requirement.

The WPC matrix is read directly. `sfGameData` masks 54/55 and 61–63, so the active
high public states for those optical events represent normally-closed matrix
contacts. Prize 23 is optical but unmasked; its positive prize event reaches a
normally-open matrix contact. The pitcher assembly proves optical construction
for 54 even though the switch-location table puts motor part 14-7959 in its part
cell. Do not apply controller-wide inversion again. Physical optical-beam rest,
mechanical parking and the public `initial_active` setting are separate concerns.

Switches 41–47 are seven consecutive left-to-right target contacts. The switch
locations list transposes center/3R on 44/45, but its drawing, the matrix and the
actual `41 + targetIndex` script handlers agree that 44 is center and 45 is the
first target to its right. This is a settled source misprint, not an unresolved
conflict. Target 1R/2R wording in the lamp table is retained literally in its
excerpt; no physical order is reversed to accommodate a label.

Coil 1 powers the bat; 2 is the one under-playfield pitch magnet; 7 is the cabinet
knocker. 21 is the center-ramp motor. 22/23/24 are three electrical drive branches
of **one** 14-7959 pitch motor: the game's own A-14381 regulator drawing shows
their separate resistor paths joining one motor. Do not instantiate or count
three motors. 27 is the original card-dispenser motor. 28 is its low-card lamp,
despite being transported through a solenoid callback. 17–19 are #806 flashers in
the rear upright Bleachers Assembly; 20/25/26 are #912 ramp flashers on the
playfield. Bleacher controlled lamps 11/21/31 are independent #555 circuits,
not copies of the flasher callbacks. The retained AllLamps collection omits all
three; that is a table omission, not evidence of absent hardware.

Outputs 29/30 are virtual mirrors of WPC_GILAMPS bits 5/6, the state of the CPU board's general-purpose header J111.
The manual's tables list no device for them. Output 31 is the physical RLY1 on the
fitted rear-cabinet A-12697-1 Power Driver Board. The game's manual names relay
part 5580-08994-01; its schematic shows T7 through R208/Q99 driving the coil.
The BOM says 4PDT while the drawn symbol says DPDT; neither reading establishes
additional contacts or fitted flippers. Pinned code exports the controlling
WPC_GILAMPS bit 7 at 31, observed during native service navigation. There is no
game-on output 19. Output 32 is an unused constant-zero virtual state channel.
Core code can fabricate virtual 45–48 from generic buttons 112/114 with 31 enabled,
even though this machine has no flippers. These must not be interpreted as bat
power/hold windings. Leave 112 and 114 at 0. The other six positions of that column, 111, 113 and 115–118, belong to nothing in this
game. Outputs 32–44 and 49/50 have no fitted device through this game's declared
pre-Fliptronic/no-simulator paths.

## Mechanics and ball conservation

Six physical balls and approximately 7° playfield slope are factory requirements.
The rear/back-row trough 51 and front strike trough 52 feed adjustable passive
return ramps and the lowest trough leading to one pitcher. The cabinet trough
must be higher than the playfield trough when clamped down. A recreation must
conserve six balls through visible pitching, rear capture, strike return and
grandstand routes; creating a new ball per pitch hides jams and corrupts occupancy.
The game's switch-location table fits part 5647-12133-08 at both trough contacts.
The factory Red Parts Catalog 16-9190-B, printed 6-12, identifies this exact
component as a microswitch. The shared component table establishes its type;
the game's own manual establishes where it is fitted. See
[the complete component table excerpt](../../evidence/excerpts/williams.slugfest-l-1.1991/component-microswitches.md).

The A-14356 pitcher encloses a motor-driven pitch plate between curved guides and two spring-steel covers. It rotates
clockwise seen from the left, with a timing cam in opto 54. The beam is clear while the arm points to the front, which
is the rest position, and blocked while the plate swings round. One turn throws one ball.

The ROM picks the speed by switching the motor's three circuits:

| Pitch | Button | Circuits | Magnet 2 |
| --- | --- | --- | --- |
| Fast Ball | 32 | 22 | no |
| Changeup | 33 | 24 | yes |
| Curve | 34 | 23 and 24 | yes |
| Screw Ball | 35 | 23 | yes |

This table holds for a two-player game, where the second player pitches. In a one-player game the same buttons only ask
for the next pitch. Nine presses of 32 in a row gave circuit 23 six times and 24 three times, five of the nine with the
magnet. The motor stays on until 54 has been blocked and is clear again, and stops 0.04-0.18 s later. The magnet
comes on up to 0.06 s after the beam has cleared and stays on for 0.20-0.48 s. If 54 never changes, the ROM gives
up after 0.81 s on circuit 23 and does not try again by itself. T.13 steps through all eight combinations of the
three circuits, the pair 23 and 24, and the magnet.

Too much guide pressure keeps a slow ball from feeding, and a badly set upper cover or deflector throws a fast ball into
the air. The retained script's forces, ball radius and delays are its own tuning. So are the speeds of the test's cam:
only the order of the events and the ROM's reaction times above are findings.

A-14464's bat coil pulls its drive arm and roller linkage against an extension spring and swings the bat around its
shaft. The spring returns it to an adjustable stop. The coil assembly is called A-14789 on that page and A-14499 in the
driver table. Button 26 is a command and not an end-of-stroke switch. In the run with the home runs the ROM drove coil 1 for 0.13-0.14 s, starting
0.02-0.04 s after the button. The retained table moves its bat straight from the button and only watches coil 1.

A-14290's motor and cam move the center ramp up and down. The motor turns one way only, counter-clockwise seen from the
left, and each move is half a turn. The cam has two openings for opto 55, a long one and a short one, and the motor
stops in one of them: in the short one when the ramp is down, in the long one when it is up. Opto 55 is therefore clear
at both ends and blocked in between. Three runs of T.12 with a modelled cam show what the ROM needs:

- Longer blocked part on the way from the short to the long opening: eight moves without an error. Every Move Ramp Down
  ended in the short opening and every Move Ramp Up in the long one, and the motor stopped 0.01-0.09 s after the beam
  had cleared.
- The two blocked parts exchanged: the motor ran on for 2.28-2.70 s and every move ended in Error, Not Down or Error,
  Not Up.
- Beam held clear: the motor gave up after 0.93-1.02 s with the same errors.

An owner's picture of the cam disc shows a small square opening beside the end of a longer curved one, which agrees. The
real angles and speed were not measured; a recreation that keeps the order and the unequal lengths satisfies the ROM.
The cam tried in the first run has openings of 0.30 and 0.12 of a turn and blocked parts of 0.18 and 0.40, at one turn
per second.

After the start-up notice the ROM runs the motor once and stops it in the short opening. Pinch Hit 31 raises the ramp
0.12 s after the press, and the home run that followed lowered it. Keep a failed move as a fault: the ROM sees only
the beam and not the height of the ramp.

Seven A-14452 target panels in A-14150 rotate independently and actuate their own
A-14697 switch wires. They are not a drop-target bank and have no reset coil.
The ROM owns which lit result scores. A rear wireform/deflector routes a returning
ball. A-14446's three shaped grandstand return ramps have independent left,
middle and right opto paths 61/62/63 using A-14315 emitters/A-14316 detectors.
They sense a ball on its way into the return and not the height of the ramp. Each of them scores a home run: in the
retained runs 62 did so with the ramp down and 61 with the ramp up; 63 was not tried.

The original A-14471 card dispenser pushes one card at a time out of a pressure-loaded magazine. Gear motor A-14469 pulls
a piston along a guide rod through cable and pulley A-14527, and an extension spring returns it. Optical switch 23 sees
the card leave and 27 reports low stock. Button 28 on the dispenser's board is pressed after a jam is cleared.

A home run paid two cards with factory settings. The ROM starts motor 27 0.15 s after the grandstand beam, stops it
0.16-0.24 s after the card reaches 23, strikes knocker 7 once and starts the next card. Without a card it tries eight
times, 1.87-2.02 s on and 0.95-1.07 s apart, and then flashes lamp 28 while the game goes on. Pressing 28 starts eight
more tries 0.05 s later. Lamp 28 is off normally, steady for low stock and flashing for a jam or an empty magazine.
A.6.06 chooses whether the game stops on dispenser errors.

The magazine holds about 1,030 cards and counts as empty with around 30 left. Card thickness and the one-card gap at
the chute matter: a wrong gap lets the next card hold back the one that is leaving, and humidity or unsuitable cards
stop the feed. The retained table's stock of 15 cards and its delays are its own. A recreation should close 23 only
when a card really passes, and never for the motor command alone.

The knocker is a cabinet striker with no ball route or sensor. Three control
speed branches, a magnet, a knocker and a card-low lamp must not be conflated
with interchangeable coils merely because they share the solenoid transport. The ROM strikes the knocker once for each
card.

## General illumination

The ROM's T.6 prints wires, connector pins, fuse and driver of each string, and agrees with the manual but for one pin:
the manual puts the Outfield string on J121-11, which is the pin of Infield Bottom. The ROM gives pin 10.

| Callback | String | Lamps |
| --- | --- | --- |
| 0 | Infield Top | upper row of eight on the inside light panel A-14611 |
| 1 | Backbox | backbox; the manual gives no number |
| 2 | Pitch Lamps | four at the pitch buttons of the control panel |
| 3 | Outfield | twelve on the target board A-14150, two in each gap between the targets |
| 4 | Infield Bottom | lower row of eight on the inside light panel |

The inside light panel stands in the cabinet in front of the playfield's front edge and shines over the infield. The
manual lists it with the cabinet parts. An owner whose lower row stayed dark while the upper one worked shows that the
rows are separate strings. The retained table's light cohorts are its own and no inventory of sockets.

## Spatial evidence and remaining work

The retained extraction is exact:3,636 files/741,886,310 bytes, manifest
`3e31614714de9b6d84f5817b5188c73ae1536f4165015f98329f12eda0c91730`.
It is reproducible with the repository manifest helper, including every sorted
relative POSIX filename, size and SHA-256. The table bounds are 0,0 to 1100,2000;
coordinates use x left 0/right 1, y rear 0/front 1, rounded to six places.

The table's insert lights are up to 0.049 away from the real holes, so the record does not use them. All 53 insert lamps
are measured on photographs of a bare board, a removed overlay and wired undersides, and checked against the factory
drawing and pictures of other machines. Five machines are involved. Lamp 68, home plate, rests on the bare board and the
drawing alone.

Bat coil, pitch motor, ramp motor, magnet, front trough switch 52, pitch opto 54 and both tilt switches are located from
below on the undersides of two or three machines. The tilt switch near the front edge is 56 and the one at the left side
is 57.

These positions are measured but rest on one source, and they alone keep the record partial:

- Flash lamps 20, 25 and 26. They hang in brackets below the playfield and lie over the HIT THE HECKLER window in front of
  the ramp, where they light its words. One picture shows them. On three other undersides brackets and the ramp's rail
  hide the sockets. A second picture from below into that window, with its frame visible, would settle them.
- Target switches 41-47, the twelve Outfield lamps and the grandstand optos 61-63 on the raised target board. The switches
  use the table's card faces and the rest the factory drawing laid on those seven points. Pictures of the card panels
  agree only to 0.02-0.03. A square picture of the board from above, together with the playfield's rear inserts, would
  settle them.
- Rear trough switch 51 lies just outside the points that the pictures can be fitted to, and ramp opto 55 moves by more
  than the limit with the lens. One more wired underside that shows the rear edge straight on would settle both.

The bleachers, backbox, control panel and inside light panel belong to the cabinet and have no playfield position. Table
objects beyond the front edge are never moved onto the playfield.

Sources, excerpts, hashes and scenarios are portable in the definition. Manuals, the table, ROMs, pictures and raw runs
stay in the external evidence folders.
