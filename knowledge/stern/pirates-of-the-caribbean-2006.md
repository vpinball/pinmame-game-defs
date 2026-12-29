# Stern Pirates of the Caribbean (2006) - recreation knowledge

Canonical definition: `machines/partial/stern/pirates-of-the-caribbean-2006.json`
(`stern.pirates-of-the-caribbean.2006`). Spatial audit:
`reports/spatial/stern/pirates-of-the-caribbean-2006.json`. Manual transcriptions:
`evidence/excerpts/stern.pirates-of-the-caribbean.2006/`.

The record is `partial` for one reason: the places of two general-illumination lamps above the
playfield are observed, not validated. "How sure the places are" at the end names them and says what
would settle them.

## Identity, and the year trap

The physical machine is a **2006** Stern production game. Two independent sources agree:
the retained service manual's own printed page 3 carries `(c)2006  820-6384-00 Rev A`, and
pinned PinMAME's own catalog dates the earliest firmware in the `potc` clone tree
(`potc_108as` through `potc_115gf`) 2006, with the `300*`/`400*` revisions 2007 and the
`600*` revisions 2008.

PinMAME's clone-tree parent is `potc_600af`, the 2008 V6.0 English/French firmware, and the
generated stub this definition replaces therefore recorded the machine year as 2008. Under
this project's identity rule a later firmware revision does not create a new physical game,
so the physical record is 2006 and the parent driver's own 2008 year is carried only on that
driver's record.

The pinned OPDB snapshot and ROM crosswalk identify this machine as IPDB 5163. Direct IPDB access was unavailable during the original curation pass, and the physical year still does not depend on that database: the service manual and pinned PinMAME catalog independently establish 2006.

The physical family is the twenty-eight-driver `potc` clone tree: `potc_600af` plus
twenty-seven language and firmware clones (four each of V1.09, V1.10, V1.13, V1.15, V3.00,
V4.00 and V6.0, plus the single V1.08 and V1.11 Spanish revisions). Every one of them shares
the one static `potcGameData` struct that `sam.c`'s `INITGAME` macro produces, so no
controller address, switch polarity, lamp, solenoid or playfield fact differs between them.

## Platform: Stern S.A.M., with every profile rule re-derived from source

Every address rule of `controllers/pinmame/sam.json` was derived again from pinned source for this
game (`src/wpc/sam.c`, `src/wpc/core.c`, `src/wpc/core.h`, `src/wpc/vpintf.c` and
`src/libpinmame/libpinmame.h`), and every rule matched, so the profile is used unchanged.

Two of the profile's prose notes are imprecise; both are recorded in the definition's
controller-profile source record and neither affects an address rule.

The rules that matter, all confirmed from pinned source rather than by analogy with any WPC
or Whitestar profile:

- **Sequential public switch numbering, not column-times-ten.** SAM imports its machine
  driver from `PinMAME`, which sets `MDRV_SWITCH_CONV(core_swSeq2m, core_m2swSeq)` with
  `core_swSeq2m(no) = no + 7`. Public switch `N` is therefore internal switch-array column
  `(N + 7) / 8`, bit `(N + 7) % 8`. That places the 8x8 playfield matrix at public 1-64,
  `swMatrix[9]` (dedicated D-1 to D-8) at 65-72, the never-written `swMatrix[10]` at 73-80
  (which is why the profile's address rules skip that range), and the flipper column
  (`CORE_FLIPPERSWCOL = 11`) at 81-88. `swMatrix[0]`, the upper dedicated byte D-17 to D-24,
  lands at public **-7 through 0**.
- **The manual prints the switch matrix as four drive rows by sixteen return columns**,
  numbered sequentially `SW. #1` to `SW. #64` across each drive row in turn. That matches
  PinMAME exactly, because `sam.c` reads two internal columns per strobe
  (`MAKE16BIT(swMatrix[2 + stb*2], swMatrix[1 + stb*2])`, four strobes). Printed drive row 1
  is public 1-16, row 2 is 17-32, row 3 is 33-48, row 4 is 49-64.
- **The start button lives inside the playfield matrix range.** `SAM_COMPORTS` puts the
  Start Button and Tournament Start on internal column 2 bits 7 and 6, which are public 16
  and 15, and this manual independently prints `SW. #15 TOURNAMENT START` and `SW. #16 START
  BUTTON` with the black `CABINET` tag. Do not assume any address in 1-64 is a playfield
  switch.
- **The lamp matrix is row-major, the opposite axis order from Whitestar's switch matrix.**
  Public lamp `N` is printed row `(N - 1) / 8 + 1`, column `(N - 1) % 8 + 1`: ten ground rows
  (`Q33`-`Q42`) by eight drive columns (`IC-U17`-`IC-U10`), with rows 9 and 10 driven from
  the Aux Lamp strobe's two data bits and carrying public 65-80. This was re-derived from
  this manual's own printed grid, and `sam.c` confirms it independently by naming lamps 24,
  32, 40, 48, 56, 64 and 72 as the H, E, A, R, T and two Heart Chest LEDs of board
  `520-5258-00` - which is column 8 of rows 3 to 9.
- **The four flipper coils are ordinary numbered solenoids, with no 45-48 remap.** Whitestar
  moves physical Q15/Q16 off public 15/16 onto legacy flipper addresses; SAM does not.
  `sam.c` writes only `coreGlobals.solenoids` and the physical-output array and never touches
  `coreGlobals.solenoids2`, and `coreGlobals.hasModulatedFlippers` is never set for SAM, so
  public 45-48 are dead. This machine's two flipper coils are public 15 and 16, and the
  retained script confirms it directly with `SolCallBack(15) = SolLFlipper` and
  `SolCallBack(16) = SolRFlipper`. One address carries both the power pulse and the hold: the
  board drives 40 ms of power then a 1 ms pulse every 12 ms, which is why `sam.c` gives
  solenoids 13-16 a 14 ms `switchDownLatency`.
- **The I/O board's solenoid latches are not in address order.** `SOL_B` (0x02400021) is
  public 1-8, `SOL_A` (0x02400020) is 9-16, `SOL_C` (0x02400022) is 17-24, and `FLSH_LMP`
  (0x02400023) is 25-32. Irrelevant to a consumer, but worth knowing before reading a trace.
- **Public solenoids 33-66 always exist and this machine drives none of them.** `INITGAME`
  hardcodes `hw.custSol = 16` for every SAM game, so `coreGlobals.nSolenoids` is always 66
  and LibPinMAME's `ChangedSolenoids` contract always covers 51-66. Address 33 is PinMAME's
  synthetic game-on / fast-flips state, read from one byte of game RAM at
  `samlocals.fastflipaddr` (`0x0105a7fe` for any driver whose short name starts `potc_600`)
  and explicitly declared `CORE_MODOUT_NONE`. 34-36 return the same bit through `core_getSol`
  but are zero in both aggregate paths a consumer reads. 37-44 mirror internal indices 41-48,
  which `sam.c` never writes. 49-50 are PinMAME's own ball simulator. 51-66 belong to an
  auxiliary driver board: `potcGameData` declares `SAM_NO_AUX`, so none of `sam.c`'s six
  auxiliary-board write paths is enabled and nothing ever writes them. The manual's Coils
  Detailed Chart Table stops at `#32`; the ROM's coil test goes on to `#33`-`#35`, the optional
  ticket outputs described below, for which PinMAME publishes nothing.
- **One general-illumination channel, not five.** `coreGlobals.nGI = 1` and `sam.c` drives
  `coreGlobals.gi[0]` from bit 0 of the latch at 0x0240002B with its own comment
  `Bit 0 drives GI relay`. Every physical illumination string behind that relay switches
  together. The retained script matches: its `UpdateGI` ignores the string number entirely.
- **The EOS switches are synthesized from the buttons.** `sam.c`'s dedicated-switch read
  copies each flipper button bit into the adjacent EOS bit
  (`data |= (data & (bit8|bit10|bit12|bit14)) << 1`) with the comment "SAM is not using
  standard VPM flipper coils, so the EOS simulation does not take place, and the ROM reports
  technician errors". Public 81 and 83 are real switches on the flipper assemblies
  (`180-5149-00`), but a recreation does not need to drive them independently.
- **The printed D-numbers run backwards against the public addresses inside each flipper
  nibble.** `sam.c` reverses each nibble of the flipper column, so public 81/82/83/84 are the
  manual's D-12/D-11/D-10/D-9 and public 85/86/87/88 are its D-16/D-15/D-14/D-13. All four
  of the latter are printed `NOT USED` and are additionally structurally unreachable: this
  game's `hw.flippers` is `FLIP_SW(FLIP_L) | FLIP_SOL(FLIP_L)`, so `core.c`'s
  `locals.flipMask` evaluates to `0x0f` and `core_updateSw` never writes the upper four bits.

## Machine layout in one paragraph

Two flippers, three pop bumpers at the rear right, two slingshots, three top lanes on the right
ramp, left and right orbits, a left ramp that ends at a motor-driven "Plunder" disc with six
stand-up targets around it at the rear left, a six-target "Pirate" bank, an eject hole beside the
pop bumpers, a Jack scoop that feeds the right wire ramp, a skill-shot hole in the right ramp, a
treasure chest on the right that holds a ball under its lid, and the main toy: a model ship at the
rear left that sinks into the playfield and folds its masts. The compass ring of twelve inserts
around a two-bulb "Four Winds" centre, the five HEART letters and two Heart Chest dots on LED
board `520-5258-00`, and the JACK and KEY letter sets are the main insert groups.

## Mechanisms

The definition's `mechanisms` array has every assembly. This section explains the ones that are easy
to get wrong. The coil timing comes from two runs of the V6.0 ROM (`potc_600af`): its own ship test, and
a game played by switch pulses (`evidence/runtime/sam/pirates-of-the-caribbean-potc_600af-ship-test.json`
and `...-gameplay-probe.json`).

### The sinking ship

A 24 V gear motor on public solenoid 21 moves the ship through a linkage and a clutch. Its direction
comes from a relay board on public solenoid 27 (`511-5024-03`):

| Motor 21 | Relay 27 | Ship |
| --- | --- | --- |
| on | on | sinks |
| on | off | rises |
| off | any | stands still |

The manual's ship test text says that the relay is on in both directions. The ROM does not do that: in
its ship test it drives 27 only while the ship sinks, and the retained script's `SolMotorDir` agrees.

Two micro switches (`180-5189-00`) report the ends: public 63 (Ship Home) while the ship is up and
public 62 (Ship Fully Sunk) while it is down. Between them neither is closed. The motor does not work
either switch; the ship does when it arrives. The two attitudes in between that the retained script
steps through are its own modelling.

The masts fold. Coil 5 in the hull raises the sails and a latch then holds them; coil 28 releases the
latch. The ROM's order is:

1. **Power-up:** 21 runs alone until 63 closes, then 5 pulses. The ship starts at home with its sails up.
2. **Sinking:** 5, 21 and 27 come on together, which takes the load off the latch. 28 comes on while 5 is
   still on and goes off after it, so the sails fold. 21 and 27 go off when 62 closes.
3. **Rising:** 21 runs alone. When 63 closes it stops, and 5 pulses to raise the sails.

A ship that sinks with its sails up gets stuck; the clutch then keeps the motor from burning out (PDF
41). When the ship is down, a spring post, which is no output, rises in the hole so that a shot at the
Kraken still counts (PDF 103).

Public 61 (Ship Made) is an opto pair in the lane under the ship. It sees the ball, not the ship's
position. Public 29 (Ship Pin) is a post that rises in that lane past the gate and stops the ball; it
rests down. Public 32 is the ship's flash lamp.

### The Plunder disc

Public solenoid 6 is a 12 V motor (`511-5024-04`) that turns the disc for as long as it is on. **No
switch reports the disc's angle.** The ROM only knows whether a ball came in, from the opto pair 11, and
whether it left, from the opto pair 4. Post 23 keeps the ball in the disc: it rises when the coil is on
and drops when it goes off. In the retained run the motor starts when the left ramp's gate 10 is passed,
and the post comes on the moment 11 is crossed and stays on for about 3.3 s. The six stand-up targets
around the disc are public 42-47 (`180-5133-02`).

### The treasure chest

Coil 4 pulls the lid open through a link, and the lid falls shut when the coil goes off. The opto pair 3
counts the balls that hit the chest. A ball that rolls under it closes micro switch 6 and stops at a post. That
post rests **up**, held by a spring; coil 19 pulls it **down** to let the ball out, so it works the
other way round from posts 23 and 29. In the retained run, after five hits on 3, the lid opened about
0.8 s after 6 closed and stayed open for about 5 s, and coil 19 fired about 1 s after 6 opened.

### The trough carries two different switch constructions

The game needs four balls. The three upper ones rest on roller micro switches (`180-5119-02`, public 18,
19 and 20). The lowest rests in the up-kicker, where an opto pair (public 21, annotated `(VUK OPTO)`)
sees it. A second opto pair above it (public 22, `(STACK OPTO)`, named `TROUGH JAM`) sees a ball that is
stacked on the first. With four balls home, 18-21 are closed and 22 is open. Solenoid 1 lifts one ball
into the shooter lane. It works no switch itself: the retained script pulses 22 for the ball that passes
that opto on its way out.

### Optional equipment

Coil 24 is the board's only 5 V output. PDF 165 wires a coin meter to it, and the ROM pulses it once per
coin. An auxiliary driver board in the backbox (`520-5068-01`) drives an optional ticket dispenser and
ticket meter. The ROM's coil test lists its outputs as `#33` Ticket Advance, `#34` Ticket Meter and `#35`
Ticket Enable. PinMAME publishes no state for them: its public solenoid 33 is the synthetic game-on
state. The dispenser reports back on dedicated switch D-19. The knocker is a sound; there is no knocker
coil (PDF 43).

## What the retained table is and is not good for

The retained recreation is a thin, non-VPW community build: 1,229 extracted files and a
**32,543-byte** script, against the 240-290 kB VPW-authored scripts several other games in
this run used. It is judged on what it actually models. Where it models an address with a
plausibly placed object, that object supplies the coordinate; where it does not, no
coordinate was invented. Its `AllLamps` collection does cover 78 of the 80 lamp addresses
(everything except the two cabinet button lamps), which is better coverage than the thin
tables used for Creature, The Getaway and The Simpsons Pinball Party managed.

Three specific things about it are worth knowing before trusting it:

1. **It has a real script defect on Plunder 1.** `Sub sw43_Hit` is defined twice - once
   pulsing switch 42, once pulsing switch 43 - and `sw42_Hit` is not defined at all, so only
   one of the two definitions can survive and public switch 42 goes unreported at runtime.
   The table does contain a correctly positioned `sw42` HitTarget object, which is what this
   record's placement uses. This is a defect in the recreation, not evidence about the
   physical machine.
2. **Its pop-bumper switch bindings are rotated.** The factory order is 30 left, 31 right and 32 bottom,
   nearest the player; the ROM's switch and coil tests, the manual's switch and coil pages and the coil
   location drawing agree on it. The script pulses 30 from the bottom bumper, 31 from the left one and 32
   from the right one. A recreation should follow the factory order.
3. **It duplicates several emitters as co-located render doubles**, and its flasher light
   counts exceed the manual's printed bulb quantities. The excluded objects are enumerated in
   the spatial audit's `excluded_objects`.

## Back panel

A panel stands upright behind the rear edge of the playfield. Printed page 91 (`Back Panel Assembly`,
PDF 115) and the G.I. page (PDF 123) show what it carries, from left to right:

- ten clear `#44` G.I. bulbs ("THE TOP TEN CLEAR BULBS ARE G.I.s; NOT CONTROL LAMPS");
- seven red `#44` lamps, public 33 to 39, the matrix's `BACKPANEL #1 (L)` to `#7 (R)`;
- three green `#44` lamps, public 78 to 80, named after the three top lanes in front of them;
- two clear `#89` flash bulbs, one of flash lamp 22 and one of flash lamp 30.

They are placed at the rear edge, `y = 0`, with their position along the panel. Two of them at the same
`x` sit at different heights.

## Flashers

The game fits five flash-lamp outputs, and three sources agree on which: the manual's Test Flash Lamps
note ("This Game: Q20, Q22, Q30, Q31 & Q32"), the coil chart's `#89 Bulb` rows and pinned `sam.c`'s own
`potc` block.

Output 22 has two bulbs, one under the playfield near the rear edge and one on the back panel. Output 30
has three, two under the playfield and one on the back panel. Page 91 labels both of the panel's `#89`
sockets `Q22 FLASH`. The right one is output 30's: the coil location drawing (PDF 11) puts one `22` and
one `30` on the panel, the printed quantities two and three only add up that way, and the drilled
playfield has the holes for the other three bulbs. The second label is a misprint.

## General illumination

One relay (public G.I. 0) switches 55 placed bulbs on four fused circuits, and it is on from power-up:

| Circuit | Emitters | Bulbs |
| --- | --- | --- |
| 1 | 1-13 | 11 at the playfield's upper left and the 2 ship spot lights |
| 2 | 14-26 | 12 at the right and the chest's spot light |
| 3 | 27-39 | 10 on the back panel and the 3 LED modules of the right ramp |
| 4 | 40-55 | 16 at the middle left and the lower playfield |

Circuit 3 also feeds the coin door, two bulbs on US doors and three on European ones, which are not placed.

## Contact polarity: settled by the ROM's switch test

Pinned Stern S.A.M. source populates no inverted-switch mask: `INITGAME`'s positional
initializer leaves `wpc.invSw` at its C zero default, and no S.A.M. game in `sam.c` assigns it.
This manual identifies seven opto switches - 3, 4, 11, 21, 22, 60 and 61 - and never states
normally-open or normally-closed for any switch. That gap was recorded as
`conflict.sam-invsw-never-populated` until the ROM settled it on 2026-10-01.

The S.A.M. switch test names a switch and marks it in its 16x4 grid while the ROM reads it as
active. A control run of the Avengers Limited Edition ROM shows that this is the ROM's logical
reading rather than the raw public level: that game's Loki lock optos, which its known-working
script drives active-low, sit in the grid at public 0, and opto 49 shows NONE while held at 1
and LOKI LOCK 1 (BOT) once it returns to 0. In hash-pinned runs of `potc_600af` (V6.0) and
`potc_110af` (V1.10), every Pirates switch starts at 0 with an empty grid, and each of the
seven optos is named and marked only while it is held at public 1, exactly like the ordinary
Left Lane switch 1. Holding the stack opto 22 at 1 also makes both ROMs pulse the trough eject
twice, as they do to clear a jammed ball. So the ROM reads all seven optos active at public 1,
the known-working script drives them that way, and a recreation never inverts them. `sam.c`'s
matrix read returns the complement of `coreGlobals.swMatrix`, because the S.A.M. inputs read a
closed contact low, so public 1 is the CPU's closed-contact reading. Each opto's matrix contact
therefore rests open: the seven optos record `normally_closed: false`. Evidence:
`evidence/runtime/sam/pirates-of-the-caribbean-potc_600af-switch-test-optos.json`,
`...potc_110af-switch-test-optos.json` and the control
`evidence/runtime/sam/avengers-limited-edition-switch-test-loki-control.json`.

The same test was then run over every other switch address of `potc_600af`. The ROM names each switch only
while its public address is held at 1, so every ordinary contact rests open too (`normally_closed: false`).
Where the manual's cabinet wiring prints the contact, it prints N.O. The two end-of-stroke switches are
the exception: the flipper circuit page draws them normally closed, opening when the flipper is
energized. PinMAME derives their public state from the buttons, so it does not show this. Check opto
polarity this way on every S.A.M. game rather than assuming it: the Avengers LE's Loki optos read active
at 0.

## Coin-door adjustment buttons

`sam.c` disagrees with itself about which red adjustment button is public -2 and which is -1. Its
comment block says that D21 is Plus and D22 is Minus, while its keyboard input-port table puts Minus on
the bit that becomes -2. This manual agrees with the input-port table, so -2 is Minus and -1 is Plus. The
record keeps this as the ignored conflict `conflict.coin-door-adjust-button-order`.

## How sure the places are

Every place but two has a second source that confirms it. Most are objects of the retained table that the manual's location
drawings confirm; the rest are measured on the drilled playfield, the drawings and photographs, as the
spatial report lists.

Six G.I. lamps stand above the playfield, where no drawing or bare board shows their place: the two
LEDs under the blue hoods (37 and 38), the LED of the ramp's narrow island (39), the two ship spot lights
(12 and 13) and the chest's spot light (26). Photographs of two machines place the part that holds each
lamp, and the way from there to the lamp is measured separately.

Over every lens that the photographs allow and every mixture of two readers' reads, the holding parts of all
six agree on the two machines within the limit of 0.025. With all reads moved in the worst directions at once,
those of 26 and 39 differ by 0.026. Emitter 39 lies under an opaque decal and shows on no photograph; its
place rests on its screw and the manual's drawing.

**12 and 13** stay observed. They can be turned, and the plate that was measured sits at the reflector's neck
and turns with it. The plates agree on two machines within 0.007, but two readers could not make out which way
the reflectors point, so the bulbs' places rest on one reading. Clear photographs of the two reflectors, or of
the screws that hold them, on two machines would settle them.

## Two things worth carrying to the next Stern S.A.M. game

1. **Derive the lamp axis order from the game's own printed grid.** S.A.M.'s lamp matrix is row-major
   over ten rows by eight columns, while its printed switch matrix is four drive rows by sixteen returns.
   `sam.c`'s own per-game block names lamp addresses on specific boards and is a cheap independent check;
   here it agreed on all seven.
2. **`hw.custSol = 16` is a macro constant, not a per-game decision.** Every Stern S.A.M. game
   enumerates public solenoids 51-66 whether or not PinMAME drives an auxiliary board. `gameSpecific1`
   selects which, if any, of `sam.c`'s six auxiliary write paths is enabled. Read that field before
   deciding whether 51-66 mean anything on a given machine.
