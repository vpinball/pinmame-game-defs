# Pharaoh (Williams, 1981)

Coverage is **partial**: only the placement of switch 38 is not confirmed. Addresses, names, wiring, polarity, displays and mechanisms come
from the instruction booklet (`16P-504-103`), the instruction and drawing set (`16P-504-101`), the
pinned PinMAME source, four retained runs of the `pharo_l2` ROM and the pinned VR Room v2.0.3
script. Placements are measured on playfield pictures that photographed bare boards confirm, or on
photographs fitted to them, and each except switch 38 is confirmed on another picture.

## Identity

Williams game 504, IPDB 1778, OPDB `G41vn-MD1jB`, System 7, two-level playfield. IPDB gives May
1981 and 2,500 units (confirmed); OPDB `manufactureDate` is `1981-05-01`. The instruction booklet
is `16P-504-103` (June 1981) and the instruction and drawing set is `16P-504-101` (June 1981).

Two PinMAME drivers belong to this physical machine:

- `pharo_l2` (1981, Williams): factory L-2 ROM set (4 CPU ROMs, `sound12.716`, and 4 speech ROMs
  `speech4.532`-`speech7.532`). Its 9 members in the authorized ROM archive match pinned `s7games.c`.
- `pharo_l2b` (2019, Williams, clone of `pharo_l2`): Tomb Sound Fix MOD. Replaces only
  `speech7.532` with `speech7f.532`; all CPU, sound, and remaining speech ROMs and hardware bindings
  are identical (`physical_compatibility: "identical"`).

## Controller and address dispositions

System 7 (`0x10000`), `s7_dispS7`, `INITGAMEFULL(pharo,s7_dispS7,0,0,16571, 20,24,44,0,0,0)`.
Switches and lamps number `(column - 1) * 8 + row`.

- Service inputs: -7 Advance (`7SW75`) and -6 Auto-Up / Manual-Down (`7SW74`) on CPU `1J4`; -5 CPU
  `SW1` DIAGNOSTIC START pushbutton (NMI); -4 sound board `SW1`. -3 Master Command Enter (`SW2`
  ENTER) is drawn on the CPU Board Assembly Drawing inside a boxed block labelled `NOT USED` and is
  recorded `unused`.
- Matrix switches: 1-10 are cabinet switches (`7SW1`-`7SW8` plus `7SW9` Left Magnet Button and
  `7SW10` Right Magnet Button); 13-36, 38-44 are playfield switches (11 upper, 20 lower); 11-12, 37
  and 45-64 are printed NOT USED, and columns 7-8 end at `8J1-6`/`8J1-7` printed NC.
- Flipper buttons: `pharo_l2` declares `FLIP_SWNO(0,0)`, so PinMAME copies cabinet flipper buttons
  82 (right) and 84 (left) into no matrix switch (confirmed by Test 03) and fabricates 45/46 and
  47/48 while game-on 25 is set. 81, 83 and 85-88 are unused.
- DIP 1-2 are sound board `DS1` (2-position); DIP 9-24 are CPU board `DS2` (Master Command Function)
  and `DS1` (Master Command Data), drawn inside the `NOT USED` block on the CPU Board Assembly
  Drawing and recorded `unused`.
- Every matrix contact is normally open: the switch wiring sheet's TYPICAL cell is an open contact
  with a diode, the cabinet sheet draws `7SW1`-`7SW10` open, `s7.c` reads uninverted with no mask,
  and Test 03 shows each held public 1.
- Lamps 1-64 are all fitted. 1-7 and 36-42 (14 lamps) are backbox insert-board lamps (`9B1`-`9B7`,
  `9B36`-`9B42`; `9B1` Shoot Again has two bulbs in parallel). 8-35 and 43-64 (50 lamps) are
  playfield lamps (18 upper, 32 lower). 65-96 are unused auxiliary columns.
- Solenoids 1-7, 9-19 and 21-22 are fitted as Table 4 prints them. 8, 20, 23 and 24 have no load
  (Test 02 sweeps 01-24). 25 is game-on (flipper relay `Z1` and special enable). 45-48 are synthetic
  flipper states. 51-60 are unavailable.
- General Illumination: Power board `K1` special relay has all coil pins printed N.C., so Pharaoh
  switches its three G.I. zones via dedicated relays: Solenoid 3 (`9L3`, backbox), Solenoid 4
  (`8L4`, upper playfield), and Solenoid 5 (`8L5`, lower playfield). `9L3`'s normally-closed contact
  is drawn on the insert board sheet; `8L4` and `8L5` have no contact drawn in the retained sheets,
  and the VR Room script (`UGI`/`PGI`) and gameplay run show that energizing 3, 4 or 5 turns that
  G.I. zone **off**.
- Coin-door `7SW76` Memory Protect Interlock (`1J4-1`) has no PinMAME input.

Four seven-digit player displays map to controller indices 2, 3, 0 and 1, and credits / ball-in-play
to 6/7 and 4/5.

## Ball path and mechanisms

Two play balls plus one captive ball under the upper-right plastic (switch 41). A game starts only
with both play balls on ball ramp switches 38 and 39 (or at most one in ballshooter trough 40).
Start asserts game-on 25, pulses all four 3-bank drop target resets 9-12, and fires ball ramp
thrower 2 to serve the ball from 39 into shooter trough 40. A drain closes outhole 36 and ball
release 1 kicks the ball onto the ball ramp.

Four 3-bank drop target assemblies: Upper Left (17-19, reset 9), Upper Center (21-23, reset 10),
Lower Center (25-27, reset 11), and Lower Right (29-31, reset 12). In the gameplay run, completing
both upper 3-banks resets both together (9 and 10); each lower bank resets on its own completion
(11 and 12) and earns Magna-Save units for its side.

Two Magna-Save electromagnets (`8L28` left, `8L29` right, part `20-9297`, fused by `8F2`/`8F1` 8A)
are switched to ground by relays 21 (`8L21`) and 22 (`8L22`) when cabinet buttons 9 or 10 are held
with Magna-Save units lit.

Two tomb shooters and two eject holes: Slaves Tomb (33, shooter 6) on the upper playfield starts 5X
Stop & Score and energizes G.I. relays 3 and 4; Hidden Tomb (43, relay 7 switching `8L30`
`SG-23-550-DC` via `8F3` 8A) on the lower left starts 3X Stop & Score and resets lower banks 11-12;
Upper Eject Hole (34, kicker 13) flashes upper G.I. relay 4 and Lower Eject Hole (35, kicker 14)
flashes lower G.I. relay 5. Either eject hole locks a ball for 2-ball Multi-Ball when the lock lamp
is lit.

Three slingshots are special solenoids: Upper Kicker (17, switch 20, special `8SW65`), Left Kicker
(18, switch 24, special `8SW66`), and Right Kicker (19, switch 44, special `8SW67`).

Four flippers (lower and upper on each side, all `SFL-19-400/30-750-DC` with EOS contacts) are
switched by dual-contact cabinet buttons `7SW72` (right) and `7SW73` (left) through relay `Z1`.

## Sources that disagree, and what the record follows

None of these is a conflict: each is a misprint, wiring-sheet label difference, or script defect.

- The Playfield Lamp Wiring Diagram (`16P-504-101` p. 24) prints its `Bulb No.` list in row-major
  order (across Figure 1's rows), while its own location grid, the insert board, and PinMAME use
  column-major `(col - 1) * 8 + row`.
- Figure 1 col 3 row 4 (lamp 20) misprints `Lower Center 3-Bank` (duplicating lamp 19); the lamp
  wiring sheet's bulb list prints `Lower Right 3-Bank`. Figure 1 col 5 row 3 (lamp 35) prints
  `Lower Eject Hold Arrow`; the bulb list prints `Lower Eject Hole Arrow`.
- Figure 5 cell 21 misprints `Upper Center 3-Bank Center Target`; Figure 3 and sheet 26 print
  `Left Target`. Sheet 26's location grid misprints cell 44 `NOT USED`, contradicting its own list,
  Figures 3/5, `s7games.c` (`ss19 = 44`), and the gameplay run.
- Playfield Solenoid Wiring (`16P-504-101` p. 25) labels `8L11` `LOWER LEFT` and `8L12` `LOWER
  CENTER`, whereas Table 4, Figure 2 and the gameplay run confirm `11` Lower Center and `12` Lower
  Right. It also draws `2P13` pins for special switches 17-19 permuted relative to Table 4 Note 2.
- Insert Board Wiring (`16P-504-101` p. 19) prints `9P2-2` (Sol. 3) as `GRY-VIO`; Table 4 and
  Solenoid Wiring print `GRY-ORN`.
- The lamp sheet's location grid prints `UPPER` for lamp 43, but its connection list carries column 6
  to the lower playfield on `8P5-8`, and the insert is on the lower board's left lane.
- VR Room v2.0.3 script line 3884 binds `l14a` to lamp 11 instead of 14 and omits lamps 44 and 45
  from `Lampz.MassAssign` (table defects).

## Runtime evidence

Four runs of the authorized `pharo_l2` ROM on the `46e1a01a` LibPinMAME build, each in a fresh
state directory: initialization from empty CMOS (stopping in Diagnostic Mode `04` / `00` / `2504 2`),
Test 02 (Solenoid Test stepping 01-25), Test 03 (Switch Test showing 01-44 and blank for 45-64 plus
`FLIP_SWNO(0,0)` on 84/82), and a scripted gameplay run exercising start, all three special kickers,
all four 3-bank resets, both Magna-Save relays, both tomb shooters, both eject holes, all three G.I.
relays, outhole release and ball roll tilt. Compact evidence lives in
`evidence/runtime/system-7/pharaoh-1981.json` and pinned display frames in
`tools/seeds/williams/pharaoh-1981-display-readings.json`.

## Placements

The retained VR Room table draws both boards on its own bounds, and photographs of bare boards confirm
those pictures. A photo register fits owners' photographs and the booklet's Figures 2 and 3 to them:
drilled blanks, stripped boards, wired undersides, and machines with and without their plastics. Every
placement except one is confirmed on a second picture; `reports/spatial/williams/pharaoh-1981.md` lists
the figures.

- **Switch 38 is the open point.** It is the left of the two ball ramp switches and is worked by the second
  ball. Two photographs from below show its lever, but outside their controls and 0.0295 apart, so it
  stays `observed` at the table's coordinate. A photograph of the ramp from below, or from above without
  the apron, that also shows controls around it would settle it.
- The front of the lower board is bare wood under the apron. The outhole, the shooter end of the ball ramp,
  the shooter lane's slot, the tilt's hole and three other parts at the edges lie outside the controls of the
  photographs; two different boards agree on each, and the report gives the figures.
- An insert lamp is placed at the insert's opening in the board; its bulb stands in a socket below it. Lamp
  45 has two sockets, one at each end of the oval inside the captive ball's lane.
- Solenoids 4 and 5 are relays. Their placements are the general illumination bulbs that they switch: ten
  sockets on the lower board, and four sockets and three brackets on the upper one. Neither the booklet nor
  the drawing set gives a count, and some bulbs on the right side of the upper board are not placed.
- Relay 7 and relays 21 and 22 are placed at the shooter slot and the magnets that they switch.
  Figure 2's leaders for them end elsewhere, perhaps at the relays themselves.
