# Austin Powers (Stern, 2001) — Recreation Knowledge

- **Machine ID**: `stern.austin-powers.2001`
- **Manufacturer / Year / Model**: Stern Pinball, Inc., June 2001, Model #74 (IPDB #4504, OPDB `G43BW-M3dKV`)
- **Controller Platform**: Sega/Stern Whitestar (`pinmame.whitestar`, `GEN_WS`) — CPU/Sound Board `520-5136-16`, I/O Power Driver Board `520-5137-01`, Display Controller `520-5055-03`, 128x32 DMD `520-5052-00`, optional UK-only Solenoid Expander Board `520-5192-00` (`SE_BOARDID_520_5192_00_J3`).

## PinMAME Drivers and Firmware Variants

All seven PinMAME drivers in `src/wpc/segames.c` (`46e1a01a0f73dc5ce163d98db1ae435883ecc450`) share `init_austin` (`INITGAME(austin, GEN_WS, se_dmd128x32, SE_BOARDID_520_5192_00_J3)`) and run on identical physical hardware:

- `austin` (CPU 3.02 / Display 3.00 English): parent driver used by both the retained VPX 1.01 table and all three LibPinMAME harness runs.
- `austinf` (3.02 French), `austing` (3.02 German), `austini` (3.02 Italian): localized display ROMs on identical hardware.
- `aust301` (3.01), `aust300` (3.00): earlier 3.x CPU revisions. Per Stern Technical Service Bulletin #128 (Sept. 25, 2001), v3.00 introduced **Adjustment 60: Washington D.C. Enabled** (factory default OFF) following September 11, 2001, replacing speech/display animations depicting the Laser Cannon blowing up Washington D.C. without altering gameplay or I/O.
- `aust201` (2.01 / Display 2.00): pre-Bulletin #128 production firmware on identical hardware.
- Stern Service Bulletin #133 (Apr. 1, 2002) documents an audio-gain resistor change (`R110` -> 33K, `R106` -> 10K on `520-5136-16`) to reduce low-volume hum; it does not alter any controller I/O.

## Polarity and Emulator Normalization

On Whitestar (`src/wpc/se.c`), `switch_r` complements `core_getSwCol` and `invSw` is zero, so public `1` is a closed matrix contact.

- **Mechanical switches**: normally open (`normally_closed: false`), except the two flipper EOS switches (`81` Right EOS, `83` Left EOS; confirmed N.C. on manual PDF p. 110 / printed p. 96) and Coin Door Memory Protect (`-3`; confirmed N.C. when door closed on PDF p. 112 / printed p. 98). Note that for `81` and `83`, PinMAME (`46e1a01a`, `core.c:1859-1870`) synthesizes and overwrites the public EOS bits from `FLIP_SOL(FLIP_L)`, publishing `1` at simulated full stroke (when the physical N.C. contact is open) — the reverse of Whitestar's normal `1` = closed-contact convention.
- **4-Ball Trough VUK Opto (`14`) and Stacking Opto (`15`)**: `austin-stacking-opto` proves public `1` is active: holding `11-14` at `1` with `15 = 0` for 25 s satisfies the 4-ball trough check with zero main-solenoid activity; raising `15` to `1` in attract mode immediately fires Trough Up-Kicker (`1`) six times (followed by Auto Launch `2` 220 ms after `15` drops to `0`, and both `1` and `2` on the second raise). Both rest open (`normally_closed: false`).
- **Spini-Me Opto Spinner (`34`)**: Pulse-Stretcher OPTO PCB `520-5212-00` (PDF p. 147) uses a slotted `QCK4` opto triggering an `NE555` monostable that drives `Q1` (`MMBT3904LT`) ON only when the vane interrupts the slot; the matrix contact rests open (`normally_closed: false`).
- **Center Ramp Enter Opto (`35`)**: `austin-gameplay` proves pulsing public `35` to `1` immediately fires Flash: Time Machine (`5`), Time Machine Magnet (`14`), and Time Machine Motor (`20`). Under Whitestar's complemented read path, active at public `1` establishes `normally_closed: false` on the matrix contact.

## Physical Mechanisms

1. **4-Ball Trough & Auto Launch** (`Q1` Trough Up-Kicker `26-1200`, `Q2` Auto Launch `24-940`; `Sw. 11-13` mechanical trough switches, `Sw. 14` VUK Opto, `Sw. 15` Stacking Opto, `Sw. 16` Shooter Lane). Four balls rest on `11-14` with `15 = 0`. Start fires `Q1` to serve a ball to `16`; `Q2` auto-launches during multiball/ball-save or after the trough-clearing kick burst triggered by stacking opto `15` (observed in `austin-stacking-opto`).
   - **Runtime observation on `Q24` (Optional Coin Meter) and `Q17-Q21`**: In both `austin-gameplay` (every coin on `5` and Start `54`) and `austin-single-coil-test` (step 24), `austin` 3.02 pulses public solenoids `17, 18, 19, 20, 21, 24` together (~200 ms pulses), which table recreations should account for when handling coin/start events.
2. **Dr. Evil Pop-Up Bash Target** (`Q19` Motor Relay Board `520-5010-00` -> 24v AC 6RPM CCW motor `041-5030-00` & cam `515-7160-00`; `Sw. 22` Up, `Sw. 23` Down, `Sw. 24` Bash Target). Rests down with `Sw. 23` closed and `Sw. 22` open. Energizing `Q19` rotates the cam to lift Dr. Evil until `Sw. 22` closes, exposing bash target `Sw. 24`. Exiting Portals returns Dr. Evil to `Sw. 23`.
3. **Time Machine Spinning Disc & Magnet** (`Q20` Motor Relay Board `520-5010-00` -> 24v AC 20RPM CCW motor `041-5079-00` & belt-driven disc `515-7142-00`; `Q14` Magnet `20-1/2-480` `090-5064-02`; `Sw. 35` Center Ramp Opto, `Sw. 18` Center Ramp Enter). Shooting the center ramp triggers `Sw. 35`, which spins the disc (`Q20`), flashes `Q5`, and pulses magnet `Q14` to catch and throw the ball back (or allow it past `Sw. 18` into the rear exit depending on mode/pulse duration).
4. **Laser Beam Swiveling Cannon** (`Q21` Motor Relay Board `520-5010-00` -> 24v AC 10RPM motor `041-5081-00`; `Q4` Laser Beam Eject `24-940`; `Q22` Laser Beam Diverter `29-1000`; `Sw. 43` Home, `Sw. 44` Enable, `Sw. 45` Loaded; Fire Button `Sw. 53` & Lamp `53` on front top molding). At rest `Sw. 43` is closed. When `Q22` diverts a ball from the left ramp into the cannon trough, `Sw. 45` closes; `Q21` sweeps the turret (`Sw. 43` opens, `Sw. 44` closes across the firing arc) and pressing Fire (`Sw. 53`) or timing out pulses `Q4` to fire the ball across the playfield.
5. **Toilet Saucer & Fat Bastard** (`Q8` Toilet Post `27-1500` 20v DC; `Sw. 21` Toilet). A ball entering the toilet bowl closes `Sw. 21`; in `austin-gameplay` closing `Sw. 21` flashed `Q32` (`Flash: Left Ramp (Low)`) and `Q8` fired ~1 s after `Sw. 21` was released.
6. **Spini-Me (Mini-Me) Opto Spinner** (`Sw. 34` Pulse-Stretcher Opto `520-5212-00`). Spinning the Mini-Me figurine interrupts the slotted opto and pulses `Sw. 34` via its `NE555` stretcher.
7. **Dancing Austin** (`Q7` `26-1200` 50v DC; `Sw. 52` `180-5119-02`). Solenoid `Q7` shakes the Austin figurine above the Scoop (`Q3` / `Sw. 46`).
8. **Orbit Diverter** (`Q23` `32-1800` 20v DC). Routes upper-orbit shots into the top lanes (`Sw. 47`/`Sw. 48`) and pop bumpers (`Q9-Q11` / `Sw. 49-51`).
9. **UK-Only Post Save** (Solenoid Expander Board `520-5192-00`, UK DIP setting on `SW300`; `Sw. 1` Left Cabinet Button, `Sw. 8` Right Cabinet Button). A UK machine has a ball deflector before each outlane (`500-5788-02`, `AUX 1` left and `AUX 3` right) and an up/down post between the flippers (`500-6293-00`, `AUX 2`).
   - **What the ROM does.** In CPU 3.02 the coil routine at `$A8B1` (ROM page 6) writes the latch at `$2006` (`U201`, AUX OUT): bit 0 from the timer `$015F`, bit 1 from `$0160`, bit 2 from `$0161`. The left button's handler (`$BA97`) starts bit 0, the right button's (`$BACD`) bit 2, and either starts bit 1 while the other button is held, all only when the setting at `$1E53` is on. So bit 0 is the left deflector, bit 1 the center post and bit 2 the right deflector. All seven ROM sets hold the same routine.
   - **Which pin.** The expander's schematic (PDF p. 149) has the same order: `CN1-1` (`J3-P9`) to `AUX 1` Left, `CN1-2` (`J3-P10`) to `AUX 2` Center, `CN1-4` (`J3-P11`) to `AUX 3` Right. The coil chart and the wiring page (PDF pp. 34-35) print `J3-P11` for `AUX 1` and `J3-P9` for `AUX 3`.
   - **PinMAME.** `init_austin` uses the board flag `SE_BOARDID_520_5192_00_J3`, which takes public **33-35** from the strobes of `$200B` (`U206`). The ROM holds those strobes high, so public 33-35 read a constant `1` on every machine and never follow the posts, not even in the Single Coil Test (steps 33-35). A recreation of a UK machine has to raise the posts from the two cabinet buttons itself.
   - **Not the outlane posts.** The UK deflector is a plunger that rises through a round hole. The adjustable outlane post is a fixed post with a rubber, which every machine has and which stands in the slot just behind the deflector's place. No fitted deflector or center post is on a photograph.

## Known Retained-Table Defects and Placements

The retained VPX table (`Austin Powers (Stern 2001) 1.01.vpx`, Javier / 32Assassin / Ninuzzu) has five documented defects that are recorded on the affected devices rather than as machine conflicts:

1. `SolCallBack(24)` plays a knocker sound (`fx_knocker`), whereas manual PDF pp. 34, 35, and 112 establish `Q24` as the 5v DC Optional Coin Meter (`091-5000-00`).
2. `Sub Sw26Hit` omits the underscore (`Sw26_Hit`), leaving standup `sw26` unbound in 1.01's script.
3. `Sw52` (Dancing Austin) is not bound in 1.01's script.
4. `FlasherLight27` / `F127a` is placed on the right side of the playfield `(776.1, 734.1)`, whereas manual PDF p. 33 places `#27 Flash: Left Ramp` on the upper-left side.
5. `Light54` (`DR. EVIL SPOTLIGHT X2`, 2x `#555` bulbs at Dr. Evil on PDF p. 37) is a single light between the pop bumpers `(695.4, 439.5)`, where the board has the insert of flasher `Q31`.

The register `tools/seeds/stern/austin-powers-2001-register.json` measures the playfield on photographs of an unused bare board from above and on the manual's drill drawing (PDF 109), G.I. wiring drawing (PDF 107) and location drawing (PDF 31 and 33). Every insert, G.I. socket, slingshot contact and the openings of Dr. Evil, the scoop, the ramp opto, the crank, the toilet post and the orbit gate are measured on the photograph and found on a drawing. Table objects are kept only where the board or a drawing puts the part at the same place.

The table is wrong or silent in these further places, so do not copy them from it: its triggers for the ramp gates `37`, `38` and `42` and its flap for the diverter `Q22` stand too far towards the player; its dome for `Q12` stands too far left; it has no trough switches; and it places 27 of the 37 playfield G.I. bulbs.

These parts rest on one of the manual's drawings alone: the ramp gates `37`, `38` and `42`, the switch `52`, the contacts of `81`, the dome of `Q12`, the diverter `Q22`, the sockets of the flashers `Q25-Q31` and the two UK deflectors. The trough switches `11-15` and `Q1` come from the trough's side view, laid along its slot on the board. The Time Machine's disc (`Q14`, `Q20`) comes from its side view, laid between a bolt hole and the opening for its belt, and agrees with the location drawing.

`spatial_placement` stays missing because these places are observed only:

- **Laser cannon.** `Sw. 43-45`, `Q4` and `Q21` are read on the location drawing, outside its controls.
- **Left end-of-stroke contact.** `Sw. 83` lies just outside the drill drawing's controls.
- **Spotlights.** The two reflectors of lamp `54` swivel on their brackets, and the manual itself says that the place of the G.I. spotlight on the right ramp varies (PDF p. 100).
- **UK center post.** Its hole on the drill drawing lies outside that page's controls.
