# Williams The Getaway: High Speed II (1992)

Coverage: **partial**. Everything needed to rebuild the game is recorded except the string of about half the
playfield's G.I. sockets.

Sequel to Williams High Speed (1986, a different physical machine on an earlier, unrelated
electromechanical/System-6 platform, and out of scope for this record). The Getaway: High Speed II
runs on WPC-Fliptronic hardware (`GEN_WPCFLIPTRON`, pinned `src/wpc/sims/wpc/full/gw.c`) with a
128x32 dot-matrix display, one lower flipper pair, and a single upper-right flipper feeding the
"Supercharger", a loop in which three coils accelerate the ball.

## A note on the pinned driver's own reliability

`gw.c`'s header comment is explicit: its author, Steve Ellenoff, states he did not have access to the
physical machine and "guessed most of it from a Playfield picture and the rulesheet." This matters for
curation because it means the driver's `#define` comment labels (`swOpto1`, `sRSling`, and so on) are
not automatically trustworthy device-identity ground truth the way they are on most other curated WPC
titles, even though the driver's numeric public addresses (ordinary WPC column-times-ten-plus-row
matrix notation) are still real hardware. Two corrections came out of checking the labels against
other sources, and they run in opposite directions:

- Solenoids 5 and 6 are reversed in the driver's comments (`sRSling 5`, `sLSling 6`) against two
  independently-agreeing manual pages (Solenoid/Flasher Locations and the Solenoid Table wiring page),
  both of which print item 5 as "Left Slingshot" and item 6 as "Right Slingshot." The manual wins; see
  `device.left-slingshot`/`device.right-slingshot` in the definition.
- Switches 84 and 85 are the other way round: the manual's Switch Locations and SWITCH MATRIX pages
  label 84 "Opto Made Loop" and 85 "Enter Left Ramp," but the ROM's own switch test names 84 ENTER
  LEFT RAMP and 85 OPTO MADE LOOP, as the driver's guessed labels and the retained known-working
  script do. Here the driver is right and the manual has the two names transposed; see below.

## The Supercharger accelerator loop

The machine's signature mechanism is an electromagnetic accelerator at the rear left. Three coils
(A-15685) stand in a row in the **A-15300 Accelerator Tray**, each around the ball path, and pull the ball
through one after the other. A photograph with the cover open shows the three coils; there is no motor and
no wheel. The ball runs through them from left to right, round the curve at the rear right and back along
the rear edge to the diverter on the left.

- Optos 81, 82 and 83 look across the path in front of coils 25, 26 and 28.
- The **A-15189 Accelerator Board** carries the three opto circuits, the three coil drives and three
  Enable inputs. The ROM's solenoid outputs 25, 26 and 28 are only those Enables: in a harness run they
  stay on for the whole ball and drop on tilt. The board's schematic (printed 3-13) gates each coil drive with
  its opto and its Enable and has no timer: a coil pulls while the ball breaks its beam and its Enable is on.
  Do not wait for a ROM pulse per lap. No source gives the length of a pull.
- Opto 85 (Opto Made Loop) marks a completed loop and 84 (Enter Left Ramp) a ball coming up the left ramp.

The ROM looks after this mechanism, and a recreation should leave it the inputs to do so:

- If an opto stays open, the ROM reports "Opto #n is stuck open" and keeps that magnet off until it is fixed.
- It checks the diverter against the ramp-entrance opto and the right ramp against its switch, and reports
  "Diverter Error" or "Ramp Error" when they do not follow their coils. Adjustments A.2 15 and A.2 16 tell it
  that the diverter or the ramp is broken. The ROM then never fires the diverter, so every ball runs on to the left
  ramp and none enters the Supercharger, or it leaves the ramp up.
- Service test T.12 steps through the eight combinations of enabled magnets and shows the three optos. T.13
  times a circling ball; the manual says a "Last Time" steadily above 145 may point to a fault, and gives no unit.

To recreate it, add speed as the ball passes each opto while the matching Enable is on. The retained script
adds +11, +15 and +19 to the ball's sideways speed at 81, 82 and 83 and ignores the Enables.

The diverter sits on the **A-15297 Accelerator Entrance Ramp**. One coil (A-14701) turns its pivot shaft.
Diverter High (1) is the coil's high-power winding and Diverter Low (10) its low-power one, so they are
one device to a recreation. The retained script moves the flap from solenoid 10 alone: on
swings it across the exit and keeps the ball in the loop, off swings it 43 degrees away and lets the ball run on
to the left ramp. The manual calls the loop position "open".

Three red domes stand in a row on the cover, each with a #906 bulb. The retained script lights the left one
with flasher 21, the middle one with 18 and the right one with 23, and an owner who ran the ROM's flasher test
names the same order. The left dome flashes together with the two "Left Ramp" bulbs on the playfield, the right
one with the "Flipper" bulb. Owners see the middle one blink on every lap of the ball.

### Switch 84/85 identity: settled by the ROM

Both switches sit on the A-13901-1 board and both are printed as opto interrupters, so their
*construction* and *polarity* were never in doubt (PinMAME's `gwGameData` inverted-switch mask covers
exactly 81-85, a clean match against the manual's opto part sweep). Which physical position each
address senses was. The manual's Switch Locations and SWITCH MATRIX pages print 84 = "Opto Made Loop"
and 85 = "Enter Left Ramp"; the pinned driver's guessed `#define`s (`swLRampEnt` = 84,
`swOptoLoopMade` = 85) and the retained known-working script (`SW85_Hit` in its `'supercharger` block
with a distinctive `"sc_loop2"` sound, `SW84_Hit` among the `'Ramp Triggers`) pair them the other way.
Those two could not settle it alone, since a table author routinely copies switch numbers from the
public driver source.

The ROM's own T.1 SWITCH EDGES test does settle it. In hash-pinned harness runs of the production L-5
and L-1 ROMs from empty NVRAM (`tools/harness-scenarios/wpc-fliptronic/gw-switch-edges-84-85.json`,
evidence `evidence/runtime/wpc-fliptronic/getaway-gw_l5-switch-edges.json` and
`getaway-gw_l1-switch-edges.json`), setting public 84 to 1 makes the top line read **ENTER LEFT RAMP**
with this matrix position's wires WHT-YEL GRN-GRY, and public 85 reads **OPTO MADE LOOP** with
WHT-GRN GRN-GRY, while the controls behave as expected (45 R BANK MID, 81 OPTO 1). The ROM's name table
and its game logic are one firmware written for the physical machine, so 84 is the left-ramp entrance
opto and 85 the loop-completion opto, and the definition labels them that way. The two printed pages
carry the names transposed; each device's note says so.

## Ramp lift mechanism

The **B-12576 Ramp Lifting Mechanism Assembly** raises and lowers the entrance of the right ramp, driven by
solenoids 2 (Up Ramp) and 3 (Down Ramp). Lowered, it takes a ball coming round the upper loop onto the right
ramp and over to the lock on the right; the ROM lowers it when a lock or the Jackpot is lit. Raised, it lets
the ball pass underneath and finish the Speed Loop. The manual's shot maps (printed II, IV and V) show both
positions, and PinMAME's `gw_handleBallState` simulates the same choice. Its own
exploded-parts page lists a microswitch, part `5647-12001-00` -- the *exact* part the Switch Locations
page prints for switch 54 (Ramp Down), confirming switch 54 is this mechanism's own built-in position
sensor rather than a separate playfield object. The retained script's `SolRampUp`/`SolRampDown`
handlers set `Controller.Switch(54)` directly in the same code that toggles the moving ramp's
collidability and rotates a diverter flap, with no independent trigger object for the switch -- and
the pinned driver's own `gw_handleMech` function implements the identical causal pairing in C
(`core_setSw(swRampDown, ...)` keyed off `core_getSol(sRampUp)`/`core_getSol(sRampDown)`), the one
mechanism on this machine where the guessed driver and the manual agree completely.

## Three-ball visible lock

Balls can be held on the wire right ramp at Top/Middle/Bottom Lock (switches 74/75/76). These are
ordinary switches of the A-15103 wire ramp (`5647-12693-21`), not optos.
A post holds them. Solenoid 4 (Locker / Disappearing Post, A-15127 assembly) pulls the post down and lets the
balls go; it comes back up when the coil is off. The retained script drops it for 400 ms per pulse and models
the lock with the standard `cvpmVLock` helper class.

## Kickback

The retained script's kickback handler (solenoid 8) fires a literal VPX `Plunger`-type table object
(`Plunger1`) positioned immediately next to switch 25 (Left Outlane) in the retained geometry -- not
the shooter-lane plunger, which is a separate `cvpmImpulseP` instance bound to solenoid 12 and switch
78. This confirms the B-11873 Kickback Assembly is a left-outlane mechanism, consistent with its
manual placement.

## Gear shifter: a cabinet lever

Switches 33 (Gear Shifter Low) and 34 (Gear Shifter High) belong to the **20-9710 Up-Down Shifter**, a
cabinet-mounted gear-shift lever with its own internal microswitch and bayonet-base bulb. Its own
manual page carries no item-number balloons or parts table at all -- only the illustration and a
"Cabinet shown for reference" caption -- and no object anywhere in the retained VPX extraction has
"gear" or "shift" in its name. The retained script drives these two switches purely from two unrelated
keyboard keys (`LeftMagnaSave` for 33, `PlungerKey` for 34); the physical lever mechanism has no table
geometry in this recreation. It hangs in a cutout of the cabinet front, where other games have the plunger,
so neither switch has a playfield position. Moving the lever either way, up (34) or down (33), launches the
ball at the start of each ball: there is no plunger rod, only the plunger kicker coil (solenoid 12). During
play either way shifts gear, and in Video Mode up speeds the car up and down slows it.

## Upper-left flipper: confirmed not fitted

Three independent, game-specific sources agree the machine has no upper-left flipper (only lower-left,
lower-right, and upper-right):

1. The Switch Locations parts list lists only two flipper cabinet-button items -- a double switch
   (right side, serving both the lower-right and upper-right leaf switches from one paddle) and a
   single switch (left side, lower-left only). No `A-15205-L` (upper-left leaf switch) part appears
   anywhere on the page.
2. The Left Flipper Circuit diagram (printed page 3-10) labels its second coil block **"UPPER LEFT
   (NOT USED)"** in so many words, while the companion Right Flipper Circuit diagram labels both of
   its coil blocks with no such annotation.
3. The Flipper Circuits wire table (printed page 3-21) prints the Upper Left Flipper Button Switch
   wire as **"Black/Blue(NU)"** -- the manual's own explicit Not Used suffix.

`gwGameData`'s `FLIP_SW(FLIP_L | FLIP_UR) | FLIP_SOL(FLIP_L | FLIP_UR)` independently agrees: no
`FLIP_UL` bit is set. A later, generic duplicate of the Switch Matrix page near the end of the manual
lists Fliptronic positions F7/F8 without any Not Used annotation of its own, but this is the same
reused Fliptronic-II-controller silkscreen template every WPC-Fliptronic game's manual carries
regardless of that specific game's actual flipper count -- the three game-specific sources above
settle fitment decisively, not this generic block.

## Solenoid 31 and the undeclared fast-flip address

The retained known-working script binds `SolCallback(31) = "FastFlips.TiltSol"`, the nFozzy
`cFastFlips` convention for reading PinMAME's synthetic fast-flip flipper-enable signal. Pinned `gw.c`
never calls `wpc_set_fastflip_addr`, so per `src/wpc/wpc.c`'s `core_gameon` fallback PinMAME publishes
public solenoids 29-31 as a mirror of bits 5-7 of the `WPC_GILAMPS` register instead of a fast-flip
RAM flag. That looked like a contradiction, but bit 7 is not a lamp bit: the same `wpc.c` comment
records that before Fliptronic it drove the real game-on relay, and this ROM still drives it as its
game-on state.

A hash-pinned gameplay run of `gw_l5` (`tools/harness-scenarios/wpc-fliptronic/gw-flipper-enable-31.json`,
evidence `evidence/runtime/wpc-fliptronic/getaway-gw_l5-flipper-enable-31.json`) compares public 31 with
the ROM's own flipper response. In attract mode 31 is 0 and the Fliptronic lower-right button (112)
fires nothing. Start raises 31 for ball 1, and the button then fires flipper power 45 and holds 46. The
third plumb-bob pulse tilts the game and drops 31, and the button fires nothing again; when the ball
drains and ball 2 begins, 31 rises and the button works once more. The Supercharger's Enable outputs 25,
26 and 28 rise and fall with it. So the script's binding reads exactly the state it expects, and a
recreation can use public 31 as this game's flipper-enable signal.

## General illumination

Five printed illumination strings: strings 1 and 2 (public 0 and 1, #44 bulbs) feed the playfield only;
strings 3 to 5 (public 2 to 4) feed the backbox insert panel, and string 5 also a cabinet connector.

Neighbouring bulbs mostly hang on different strings, so when one string is dark the playfield is lit in patches: at
the right of the bottom, the slingshot's upper bulb, its lower bulb and the bulb under the guide plate alternate, and
so do the four bulbs down the left lane. When multiball starts the ROM uses this. String 2 goes dark, comes back an
eighth of a second later as string 1 goes dark, and the two alternate about four times a second while the display says
SHOOT THE SUPERCHARGER. The bulbs in the jet bumpers belong to the same strings.

The manual gives no list of sockets and no count per string, and the retained script lights one collection of 25
lights for both strings. The definition places the 15 sockets whose string is proved, by recordings of that light show
and at four sockets by the string's own heavy wires (string 1 brown and white-brown, string 2 orange and white-orange):
the inner hole of the right guide plate (0.6881, 0.8213), the hole inside the left lane at (0.0817, 0.4386) and the
socket in front of the right ramp (0.7990, 0.2992) are on string 2, the socket beside the lower lamp board
(0.6948, 0.7625) is on string 1. The other sockets exist but are not placed, because their string is open.

Photographed machines do not agree at some sockets. Whether the factory wired them differently or a later repair did is
not known, so these sockets stay open:

- Four sockets stand left of the jet bumpers. On photographs of nineteen machines the front one (0.2423, 0.2280) has
  string 1's heavy brown pair on ten (six clear, four only probable) and string 2's heavy orange pair on two (one
  clear, one probable); on the other seven it could not be read. The three sockets behind it are too well hidden to be counted.
- The lower bulb of the left slingshot (0.2108, 0.7626) is on string 2 on one photographed machine and on string 1 on
  another.

Two pictures of the playfield in a dark room, each with only one string plugged in at J120, would settle every socket of
the machine they show.

## Flashers

The bare playfield has exactly nine large lamp holes, one for each #89 flasher bulb: 17 (two on the right),
19 (left guide plate), 21 (two on the left), 22 (two on the left edge), 23 (right lane) and 24 (right guide
plate). The Solenoid Table counts one bulb for 17, but the location drawing points two callouts 17 at two
of these holes. The drawing's leaders for 19 and 24 end on the small hole of each guide plate; a photograph
shows the flash socket in the large one, further out.

## Traffic light

Lamps 73, 74 and 75 are the red, orange and green lenses of the A-15283 Stop Light, one above the other in
a housing that stands on the right of the playfield. They differ in height and share one playfield position, a projection:
the pivot of the table's lenses. The bulbs sit on a board about an inch behind the lenses.

## Physical family

The five-driver clone tree rooted at `gw_l5` covers fourteen total drivers in the pinned catalog: the
L-5 production ROM (this definition's primary binding, matching the retained known-working table's own
`cGameName`), the D-1/D-2/D-3/D-5 "LED Ghost Fix" display-timing revisions, the L-1/L-2/L-3 earlier
production firmware, five prototype ROMs (P-B, P-C, P-D, P-7, P-8),
and `gw_l5c`, a 2017 community "Competition MOD" patch (rev. L-5 patch bc43) for the identical physical
hardware. Every driver shares the same static `gwGameData`/`init_gw` pair; all fourteen are physically
identical.

## Recreation checklist

- Start with three balls in the trough: switches 56, 57 and 58 on, 55 (outhole) off. The levers of 56 and 57
  turn into the slot from two microswitches on opposite sides; 58, nearest the release, is a leaf switch with a
  rod. The outhole coil (16) sends a drained ball into the trough; the release coil (11) feeds the shooter lane (78).
- The gear lever, not a plunger rod, launches the ball, moved either way: 34 is up, 33 is down.
- Start with the coin door closed (22 on) and switch 24 on.
- Drive the ramp from coils 2 (up) and 3 (down) and set 54 while it is down. Down leads to the right ramp and
  the lock, up lets the ball finish the loop.
- Hold up to three balls at 74, 75 and 76; coil 4 drops the post and releases them.
- Speed the ball at 81, 82 and 83 while 25, 26 and 28 are on; steer it with the diverter (1 and 10).
- Treat 81 to 85 as already normalized by PinMAME.
- Use public 31 as the flipper-enable signal.
