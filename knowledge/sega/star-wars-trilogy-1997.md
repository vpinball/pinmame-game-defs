# Star Wars Trilogy (Sega, 1997)

Coverage: **partial - every I/O address, controller binding, polarity, wiring detail, mechanism, variant and recreation
note is source-reconciled; the places of the three spotlights are observed only**

## Identity and evidence precedence

This is Sega Pinball's Whitestar machine of March 1997, model 56, IPDB 4054, designed by Joe Kaminkow and Joe Balcer.
The cabinet sides, instruction cards and manual call it The Star Wars Trilogy Special Edition; the backglass and cabinet
front say Star Wars. It covers three drivers of pinned PinMAME: `swtril43` (CPU 4.03, the root set), `swtril41` (4.01) and
`swtril30` (3.00). `segames.c` builds all of them from one record, `INITGAME(swtril43, GEN_WS, se_dmd128x32, 0)`: lower
flippers only, two extra lamp columns (lamps 1-80), a 128x32 DMD, no auxiliary driver board. All three share the sound
ROMs, and only 3.00 has its own display ROM. They are `identical` for the hardware. No archive of 3.00 was available, so
it was not run.

PinMAME's own notes and IPDB mention a "Collector's Edition" sold through the Neiman Marcus and Horchow catalogs, a
handful of machines with a special display screen. No source shows different hardware, so it has no record of its own.

The known-working table's embedded script decides controller callbacks and mechanism causality; the official manual (125
scanned pages without a text layer) decides construction, wiring, parts and positions on its drawings; pinned PinMAME
decides routing. Harness runs of `swtril43` read the ROM's own names and wire colours for coil
drivers 1-32, lamps 1-80, matrix switches 1-64 and the dedicated inputs 82, 84 and 88 from its service tests, and a scripted game on both `swtril43` and `swtril41` shows what the
switches it exercised make the ROM do; the trough inputs 13-15 stayed closed throughout.

## Controller platform and address topology

- **Switches.** Matrix 1-64 is sequential (column = (n - 1) / 8 + 1). 1, 8-11, 25-27, 33, 41, 42, 48, 63 and 64 are NOT
  USED. 2, 3 and 7 are coin-door positions with no switch by default; 4-6 are the right, centre (bill acceptor) and left
  coin slots; 53 is the Launch button, 54 Start, 55 slam tilt and 56 plumb bob. The dedicated inputs are -3 memory
  protect, -2/-1/0 the red/green/black service buttons (DS-6/7/8), 84 left button (DS-1), 83 left EOS (DS-2), 82 right
  button (DS-3) and 81 right EOS (DS-4). DS-5, public 88, is NOT USED. The country selector is SW300 positions 1-4.
- **Solenoids.** Public 1-32 are Q1-Q32 except the flippers: `se_solenoid_w` masks Q15 (left) and Q16 (right) off public
  15/16 and publishes them at 47 and 45, and `core.c` synthesizes 48 and 46 from those. Bind the left flipper coil at 48
  and the right at 46. Q19 is NOT USED. Q8 (token dispenser) and Q24 (coin meter) are optional equipment. 33-44, 49 and 50
  are unused.
- **Public 15 depends on the ROM set.** It is PinMAME's fast-flip / game-on state, and `se.c` knows the ROM byte behind it
  only for a driver named exactly `swtril43`. With `swtril41` it never changed in a whole game. A host that gates its
  flippers on 15 gets dead flippers on `swtril41`, and by the same code on `swtril30`.
- **Lamps** 1-80 run across each row (lamp = (row - 1) x 8 + column). 1, 2 and 14-16 are NOT USED.
- **G.I.** One relay, published as G.I. 0.

## Switch polarity and names

Whitestar's `switch_r` hands the CPU the complement of PinMAME's switch column and the driver's `invSw` is zero, so public
1 is a closed contact. Every matrix switch is a normally open contact. The trough opto 15 reads 1 with a ball in the beam:
the manual's theory text says a blocked receiver is a closed switch. The two X-Wing cam switches 35 and 36 are normally
open contacts that the cam holds closed at rest. The EOS contacts 81 and 83 are N.C. on the flipper assemblies, but
PinMAME rewrites both on every update from the flipper outputs 46 and 48, publishing 1 at the end of the stroke; a host
write is overwritten.

The manual contradicts itself in a few wiring cells, and the ROM's service tests settle each. The coil chart gives the ramp
magnet Q7 its group's YEL-VIO supply; it is VIO-YEL from J10-P3, fused by F20. Q4's control wire is BRN-YEL, not `BRY-YEL`.
The cabinet wiring page draws the Launch button lamp (10) on YEL/BRN; it is on YEL-RED.

Defects of the retained table that do not reach the machine: callbacks 30 and 31 light each other's flashers, so its
Super Jackpot flasher answers the Darth Vader output and the reverse; its 3-bank targets are bound to nothing; and its
right return lane never closes 61.

## Ball handling

- **Trough.** Four balls rest on the roller switches 12 (left), 13 and 14 and on the up-kicker opto 15. Q1 kicks the ball
  on 15 into the shooter lane.
- **Launch.** There is no plunger. The served ball rests on 16, and the lighted Launch button 53 makes the ROM fire Q2.
- **Drop targets.** Four targets (17 top to 20 bottom) stand in front of the Tie Fighter hole on the right. Q3 raises the
  bank; the trip coils Q20-Q23 each drop one target. In the harness a fallen target drew a Tie Fighter shake, F3 and a
  reset. The trip coils fired only in the coil test.
- **Bottom VUK.** A ball that passes the targets falls into the large under-trough, closes the reed 21 and rolls to the
  bottom ("Super") VUK. The hole in front of Han Solo feeds the same VUK through the small under-trough, which has no
  switch. The ball rests on 46 until Q6 shoots it up through a scoop into the big plastic ramp.
- **Top VUK.** The hole at the top centre. The ball rests on 45 while the player picks a Heroic feature; after about 7 s of
  F4, F5 and F6 flashes, Q4 lifts it onto a wire ramp to the magna-diverter.
- **Big ramp.** It crosses the rear of the playfield. The entrance reeds 22 and 24 and the exit reed 23 sit on the plastic.

## Loading and firing the X-Wing

This is the machine's central mechanism, and four parts work in sequence.

1. **Magna-diverter**, top left: a magnet (Q7) on a sliding carriage under a cover with two gun barrels. The magnet
   catches a ball from the big ramp or the top VUK's wire ramp. The slide coil Q25 then pulls carriage and
   ball sideways over the left ramp; Q7 goes off, the ball drops into that ramp and a spring returns the carriage. After a
   top VUK kick Q25 fired about 0.75 s after Q7 and Q7 stayed on about 0.9 s; after a big ramp shot it was 0.4 to 0.5 s and
   about 0.6 s. Without Q7 the ball follows the big ramp to its exit.
2. **X-Wing diverter**, on the left ramp: the small magnet Q17 comes on as Q7 lets go and draws the ball into the branch that
   feeds the cannon. With Q17 off the ball rolls to the left return lane.
3. **Cannon loaded**: the ball closes the reed 37 in the X-Wing's cannon. The ROM drops Q17 and energizes the relay Q18,
   which feeds 24 V AC to a 6 RPM motor. In the harness it did the same about 3.2 s after Q17 came on when 37 never closed,
   so the motor can also start with an empty cannon; what triggers that start was not settled. A crank swings the X-Wing out and back for as long as the relay is on.
4. **Shot**: HOME 35 opens as the X-Wing leaves its rest position at the far left, and ENABLE 36 opens once it has left the
   safety position. With 36 closed the Launch button does nothing; with 36 open it fires the cannon coil Q5, across the
   playfield at the drop target opening. The ROM stops the motor when 35 closes again.

When the game wants the cannon loaded, a shot into the big ramp (22) starts the same sequence. Operator adjustment 49
turned off disables the cannon and Q17. The retained table swings the X-Wing through 65 degrees in 260 steps, with 35 at step 0 and 36
from step 0 to 80; those numbers are the table's, since the manual gives no angles.

## Other toys

- **Tie Fighter** with a Darth Vader figure above the drop target hole, rocked by the coil Q26 against springs, four pulses
  for each fallen target.
- **Han Solo in carbonite** on the right wall, a fixed relief with four red LEDs on each side (49-52, 53-56).
- **Gun barrels** of the magna-diverter: one green LED in each (63, 64), which move with the slide.

## Flippers

Two flippers (500-5944-12 left, 500-5944-02 right, 22-1080 coils) get a 40 ms pulse on a button closure and then 1 ms every
12 ms while held, from one 50v supply; each N.C. EOS opens at full stroke. The ROM reads the buttons 82 and 84 and drives
both coils itself; PinMAME fakes no flipper output from a button.

## Lamps, flashers and general illumination

- **Inserts.** Mostly #555; 5, 20, 24, 38, 44, 48, 71 and 72 are #44.
- **Tie Fighter dots.** 17-24 and 41-48 are four rows of four dots, one row for each drop target.
- **Grid.** 3-8 are the six squares between the flippers that must all be lit for Return of the Jedi.
- **Flashers** are all #89: F3 two at the Tie Fighter, F4 one at the left centre, F5 one below the top VUK, F6 four across the
  Darth Vader artwork, F7 one at the centre and F8 four among the bumpers. Every one shines through an insert.
- **G.I.** One relay switches 6.3v AC to four fused circuits: upper left, lower left, lower right with the coin door, and
  upper right. The playfield has 34 bulbs: 31 in sockets on the board and three in small spotlights with reflectors that stand on
  brackets above it, at the left beside F-A-L-C-O-N, right of the top centre and at the right wall. The manual draws most sockets
  on its bottom view of the playfield but assigns none to a circuit. The backglass is lit by a fluorescent tube that no output
  controls.

  The brackets of the three spotlights can be turned, and three owners' machines have them differently, so their places are
  observed only (`tools/aimed_lamps.py` measures them):

- Left spotlight: held by a bracket above the board, so it can be turned. It stands differently on 3 machines, up to 0.073 apart; the limit is 0.03. The machines stand 0.006 (machine 137859), 0.001 (machine 167879), 0.074 (machine 212814) from the place (0.196, 0.261). With other controls on the photographs the distance between the machines is between 0.04 and 0.09, always more than the limit. Its place is therefore observed only. The screw of its bracket is at (0.125, 0.264), up to 0.018 apart on 3 machines. Over every lens that the photographs' controls allow the machines put it up to 0.032 apart, beyond the limit, so the screw doesn't settle the lamp.
- Spotlight right of the top centre: held by a bracket above the board, so it can be turned. It stands differently on 3 machines, up to 0.060 apart; the limit is 0.03. The machines stand 0.064 (machine 137859), 0.023 (machine 167879), 0.004 (machine 212814) from the place (0.679, 0.188). With other controls on the photographs the distance between the machines is between 0.04 and 0.09, always more than the limit. Its place is therefore observed only. The screw of its bracket is at (0.711, 0.219), up to 0.033 apart on 3 machines. That is beyond the limit, so the screw doesn't settle the lamp.
- Right spotlight: held by a bracket above the board, so it can be turned. It stands differently on 3 machines, up to 0.073 apart by the second reader and 0.049 by the first; the limit is 0.03. The machines stand 0.055 (machine 137859), 0.006 (machine 167879), 0.016 (machine 212814) from the place (0.907, 0.369). With other controls on the photographs the distance between the machines is between 0.04 and 0.09, always more than the limit. Its place is therefore observed only.

  A Sega picture that shows how the factory turned them, or photographs of two machines that put the same bracket screw within the
  limit over every lens, would settle the places.

## Rules a recreation meets

The ROM runs the rules; these are the ones that explain the hardware. FORCE stand-ups light one of five features at the
hole in front of Han Solo. Thawing Han Solo uses the bottom VUK. Dropping the targets destroys Tie Fighters until
multiball is ready; loading the X-Wing from the lit big ramp or the top VUK and firing it through the opening then starts
Star Wars Multiball. Big ramp shots light the F-A-L-C-O-N letters, and completing
them starts Falcon Multiball. When all six
indicators of the grid are lit, a shot into the top VUK starts the 60 second, four-ball Return of the Jedi. The 3-bank lights the
outlanes' Lightsaber Saver, and the slingshots move it. The lane under the X-Wing (34) scores the special and bonus X.

## Positions

Every playfield device has a position that a second source confirms; the spatial report lists the measurements.

- **Inserts, flashers and most switches** keep the coordinates of the retained table, which the numbers on the manual's location
  drawings confirm.
- **Holes and slots** (G.I. sockets, bumpers, slingshots, drop targets, flippers, the top VUK, the X-Wing's shaft) are measured on the
  table's flat scan of a bare board and found again on photographs of stripped boards and undersides or on the manual's
  bottom view.
- **Units below the board** (trough, launch coil, under-trough, bottom VUK, X-Wing drive, its relay board) are measured on the bottom
  view and found again on photographs of undersides. For the X-Wing's three switches and the third trough switch, the plans and
  the side view of the assemblies, laid over photographed parts, give a further check.
- **Parts above the board** are located on photographs taken at an angle: the gun barrels, the ramp magnet, the Tie Fighter's
  coil, the spotlights and the boards beside Han Solo.

Some positions are projections. The bumper switches sit on brackets beside their coils and are placed on the bumper; the
end-of-stroke contacts are placed on the flippers; the four trip coils and the reset coil of the drop targets are placed on
the targets they move, about 0.1 to the right of the coils. The four LEDs of each Han Solo board stand one above another, so all
four share the position of the board's foot. The photographs do not settle the places of the single LEDs. The gun barrels are placed at rest, and
the slide Q25 pulls them back. The right bumper stands 0.03 further right than in the retained table.

## Author construction checklist

- **Ball path.** Four-ball opto trough, shooter lane with auto launch, left and right orbits, the big plastic ramp across the
  rear, the left ramp with a fork to the X-Wing, the top VUK with its wire ramp, two under-troughs to the bottom VUK.
- **Targets.** The 4-bank of drop targets, five FORCE stand-ups, the 3-bank on the left, four bumpers, two slingshots.
- **Initial state.** Set 12-15, 35, 36 and -3 to 1 with four balls loaded. Leave 81 and 83 alone.
- **Bindings.** Q15 at 48 and Q16 at 46; 45/47 are power phases. Use 15 as game-on only with `swtril43`. Bind Q8 only with a
  token dispenser and Q24 only with a coin meter.
