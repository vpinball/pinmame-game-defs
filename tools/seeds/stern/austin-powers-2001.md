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
9. **UK-Only Post Save Up/Down Posts** (Solenoid Expander Board `520-5192-00` on I/O Board `J3`, UK DIP setting on `SW300`; `Sw. 1` Left Cabinet Button, `Sw. 8` Right Cabinet Button). Per `se.c:845-851` (`(data & 0x38) >> 3`, high = coil on) and I/O Board schematic Sheet 4 (`U206`, PDF pp. 131-132), `J3-P9` (`BSTB`) = public **33**, `J3-P10` (`CSTB`) = public **34** (`AUX 2: Center Up/Down Post`, `23-1100`, `500-6293-00`), and `J3-P11` (`DSTB`) = public **35**. However, **the manual contradicts itself on Left vs. Right**: PDF pp. 34-35 wire `J3-P9` to `Q3`/`AUX 3` (Right) and `J3-P11` to `Q1`/`AUX 1` (Left), whereas the `520-5192-00` schematic on PDF p. 149 wires `CN1-1` (`J3-P9`) to `Q1`/`AUX 1` (Left) and `CN1-4` (`J3-P11`) to `Q3`/`AUX 3` (Right). This disagreement is recorded as `conflict.uk-aux-posts-33-35-pinout` pending a UK-DIP harness run. On non-UK machines without `520-5192-00`, `BSTB`/`CSTB`/`DSTB` idle high, so public `33-35` read `1` continuously in PinMAME.

## Known Retained-Table Defects and Remaining Spatial Blockers

The retained VPX table (`Austin Powers (Stern 2001) 1.01.vpx`, Javier / 32Assassin / Ninuzzu) has five documented defects that are recorded on the affected devices rather than as machine conflicts:

1. `SolCallBack(24)` plays a knocker sound (`fx_knocker`), whereas manual PDF pp. 34, 35, and 112 establish `Q24` as the 5v DC Optional Coin Meter (`091-5000-00`).
2. `Sub Sw26Hit` omits the underscore (`Sw26_Hit`), leaving standup `sw26` unbound in 1.01's script.
3. `Sw52` (Dancing Austin) is not bound in 1.01's script.
4. `FlasherLight27` / `F127a` is placed on the right side of the playfield `(776.1, 734.1)`, whereas manual PDF p. 33 places `#27 Flash: Left Ramp` on the upper-left side.
5. `Light54` (`DR. EVIL SPOTLIGHT X2`, 2x `#555` bulbs flanking Dr. Evil on PDF p. 37) is modelled as a single light parked in the pop bumpers `(695.4, 439.5)`.

**Remaining `spatial_placement` blockers keeping `coverage.status = "partial"`**:
- Flashers `Q5` (Time Machine, 1 manual bulb vs 2 flanking table lights `F105`/`F105a`), `Q27` (Left Ramp, wrong-side table light), and `Q31` (Pops X2, 2 manual bulbs vs 1 table light `FlasherLight31`) lack verified playfield socket placements.
- Lamp `54` (`DR. EVIL SPOTLIGHT X2`, 2 physical bulbs) lacks verified placements for both sockets.
- Optional UK-only Aux coils `33-35` are not modelled in the US-layout table or drawn on PDF p. 33.
- General Illumination channel `0` comprises 37 playfield bulbs (plus 10 backbox light-board bulbs and 2 coin-door bulbs, 49 total on PDF p. 107), whereas the retained table models only 27 playfield `GILights`.
- All retained-table placements remain `observed` pending independent drawing-callout verification (`tools/drawing_callouts.py`) or a second independent factory-layout table.
