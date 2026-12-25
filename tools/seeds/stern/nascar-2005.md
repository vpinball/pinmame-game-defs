# NASCAR (Stern, 2005)

Coverage: **partial - every I/O address, controller binding, polarity, wiring detail, mechanism, variant and
recreation note is source-reconciled, and every device of the standard machine has a validated place;
`spatial_placement` remains in `coverage.missing` because nothing shows where the three posts of the optional UK
kit stand**

## Identity and evidence precedence

This is Stern's Whitestar machine of August 2005, model I-0086, IPDB 5093, OPDB `G5YWX-MQ4VW`, designed by Pat Lawlor
and Louis Koziarz (mechanics by John Krutsch and John Filz). It covers the 12 `nas*` drivers of pinned PinMAME (`46e1a01a`): CPU 4.50
(`nascar`, `nascarl`), 4.00 (`nas400`, `nas400l`), 3.52 (`nas352`, `nas352l`), 3.50 (`nas350`, `nas350l`), 3.40
(`nas340`, `nas340l`) and 3.01 (`nas301`, `nas301l`), where the trailing `l` marks the Spanish display/sound set.
`segames.c` builds all 12 from one `init_nascar`, `INITGAME(nascar, GEN_WS, se_dmd128x32, SE_BOARDID_520_5068_01)`:
lower flippers only (`FLIP_SW(FLIP_L) | FLIP_SOL(FLIP_L)`), two extra lamp columns (lamps 1-80), no custom solenoids,
a 128x32 DMD and the 520-5068-01 auxiliary driver board for the optional UK posts. Stern Service Bulletin #160 (Nov.
8, 2005) documents that CPU V3.40+ reduced the Coil #5 (Garage Release) pulse strength compared with V3.30 and earlier
(`3.01`) to prevent bending the coil stop; all 12 drivers share unchanged hardware (`physical_compatibility: identical`).
The companion rethemes Grand Prix (2005, IPDB 5120, OPDB `G5YWX-MDxXX`) and Dale Jr. (2007, IPDB 5292, OPDB
`G5YWX-MQj9k`) are separate machines and carry separate catalog records.

Authority follows the runbook. Four hash-pinned LibPinMAME harness runs of `nascar` 4.50 (stacking-opto proof,
boot-active stacking opto, gameplay and a full 35-step Single Coil Test with captured DMD frames) prove runtime
semantics and public-address routing; Stern's official 230-page service manual (`780-5086-00`, July/August 2005) and
Service Bulletins #158-#161 establish construction, wiring, parts and factory location drawings; the retained Zedonius
1.01 / PMDsurround 1.02 VPX table (derived from JPSalas VP10 1.0, corroborated against JPSalas 1.2.0 and the pinned
corpus scripts) provides playfield coordinates and working callback structure; pinned PinMAME provides emulator
address topology.

## Controller platform and address topology

- **Switches.** Matrix 1-64 is sequential (column = (n - 1) / 8 + 1). Eight cells (9, 10, 22, 31, 41, 46, 63 and 64)
  are NOT USED; seven cells (1, 2, 3, 7, 8, 53 and 55) are optional (UK buttons, 4th-6th coin slots, optional slam tilt
  and optional tournament start). Dedicated inputs are -3 memory protect, -2/-1/0 the red/green/black service buttons
  (DS-6/7/8), 84 left flipper button (DS-1), 83 left flipper EOS (DS-2), 82 right flipper button (DS-3), 81 right
  flipper EOS (DS-4) and 88 (DS-5, NOT USED). Addresses 85-87 reach no input. Country selector is DIP bits 1-5.
- **Solenoids.** Public 1-32 correspond to Q1-Q32 except the flippers: `se_solenoid_w` masks Q15 (left) and Q16
  (right) off public 15/16, OR-accumulates every write across each VBLANK (initial 40 ms pulse and 1 ms/12 ms hold
  pulses alike) into public 47 (left) and 45 (right), and `core.c` synthesizes canonical 48 (left) and 46 (right).
  Bind the left flipper coil at 48 and the right at 46; 45 and 47 are their VBLANK-accumulated drive states (staying
  active alongside 46/48 until button release), not separate coils. Public 15 is PinMAME's
  fast-flip / game-on state (`sega.vbs`'s `GameOnSolenoid = 15`), driven from CPU address `0x04`. Public 33-35 are the
  UK 3X board's AUX 1-3 outputs (all three confirmed in Single Coil Test steps 33-35); 16, 36, 37-44, 49 and 50 are
  unused. Q25 and Q26 are the right and the left lower magnet, not the other way round; see below.
- **Lamps.** All 80 cells (1-80, row-major: lamp = (row - 1) x 8 + column) are assigned: 1-78 sit on the playfield,
  79 is the optional Tournament Button lamp and 80 is the Start Button lamp. No matrix cell is unused, and the back
  panel has no controlled lamps (G.I. only). All 79 standard lamps were observed lit in the gameplay run.
- **G.I.** One relay at public 0 switches four fused 5.7v AC circuits (F24-F27).

## Lower accelerator magnets: Q25 is the right one, Q26 the left one

The manual, the ROM's test captions and both VPX scripts name the two magnets the other way round. The ROMs' behaviour and
the wiring of production machines agree with each other and settle it:

- **I/O Power Driver schematic & PinMAME core:** Sheet 1 of board `520-5137-01` (PDF 151-152) and `src/wpc/se.c`
  (`se_solenoid_w`, `offset = 3`, `solmaskno[3] = 24`, mapping bits 0..7 sequentially to public 25..32 with no per-game
  remapping) are strictly sequential: `U4 1Q -> Q25 -> J6-P1 = public 25` and `U4 2Q -> Q26 -> J6-P2 = public 26`,
  ruling out emulator latch-order translation.
- **Manual & VPX scripts:** DR. 6, DR. 7, Page 95 (2-Coil Ball Accelerator), Page 106, Page 107, and the Triple Aux
  Driver Board schematic (Pages 152-153) all map `Q25` (`ORG-BRN` / `BLK-BRN`) to the **Left** lower accelerator magnet
  (immediately after `sw35`) and `Q26` (`ORG-RED` / `BLK-RED`) to the **Right** lower accelerator magnet (immediately
  after `sw34`). Note that the manual disagrees with itself on magnet plugs: Page 95 specifies a 2-pin plug
  (`500-6915-00`) for `6L` and a 3-pin plug (`500-6915-01`) for `6R`, whereas Page 153 lists `Qty. 3 (500-6915-00)` and
  draws all three magnet connectors as 2-pin. Both retained VPX tables (Zedonius 1.01 and ancestral JPSalas 1.2.0)
  follow the manual (`SolCallback(25) = "LMag"` and `SolCallback(26) = "BMag"`).
- **NASCAR ROM runtime evidence across V3.01, V4.00 and V4.50 (self-contradiction):** Dedicated harness runs of launch
  firmware `nas301` (3.01), `nas400` (4.00) and final `nascar` (4.50) all reproduce the exact same behavior. In Single
  Coil Test, step 25 displays `#25 LOWER ACCEL MAGNET LEFT / VIO-RED ORG-BRN` on the DMD (agreeing with DR. 6 and Page
  152) yet fires **public 26**, and step 26 displays `#26 LOWER ACCEL MAGNET RIGHT / VIO-RED ORG-RED` yet fires
  **public 25** (all selection and firing frames pinned in `tools/seeds/stern/nascar-2005-frame-readings.json`). In
  gameplay on all three ROMs, a counterclockwise ball passing `sw37 (L0) -> sw35 (L1)` fires **public 26**, and then
  passing `sw34 (L2)` fires **public 25**.
- **Production harness:** The owner of a Grand Prix, which has the same race track and driver board, replaced the burnt
  right magnet and found `ORG/RED` (Q26) on the left one and `ORG/BRN` (Q25) on the right one, against the manual
  (Pinside post #1971). A NASCAR owner answered with photographs of the underside: the plug at the left end, beside opto
  board 1 (`SW. 37`), has an orange wire that looks red, the other plug one that looks brown. The stripes cannot be read
  on them, so they agree without proving it. The Grand Prix owner wondered whether somebody had swapped the magnets. The
  ROMs of three releases fire the outputs in exactly this crossed order, so the crossing is the machine's own. See the
  excerpt `lower-magnet-harness`.

This definition therefore binds **public 26** (Q26, `ORG-RED`) to Lower Accelerator Magnet Left (`LeftMagnet`) and
**public 25** (Q25, `ORG-BRN`) to Lower Accelerator Magnet Right (`BottomMagnet`). A table that follows the manual, as both
retained ones do, pulses each magnet after the ball has passed the other one's opto.

## Switch polarity, initial state and quirks

Whitestar's `switch_r` and `dedswitch_r` both hand the CPU the complement of PinMAME's state and `invSw` is zero, so
public 1 is a closed contact for matrix switches, service buttons and flipper buttons (whereas synthesized EOS bits
81/83 use PinMAME's full-stroke convention described below).

- **All 64 matrix switches (including all 10 optos) are normally open (`normally_closed: false`):**
  - Trough optos 14 and 15 (`515-0173-00` / `515-0174-00`): Page 115 theory of operation explicitly proves clear beam =
    `OPEN SWITCH` and blocked beam = `CLOSED SWITCH`. In `nascar-stacking-opto` and `nascar-stacking-opto-boot-active`,
    raising public 15 to 1 with four balls on 11-14 triggered repeated trough kicks (Q1) and Auto Launch (Q2), while 0
    remained quiet.
  - Playfield optos 20, 21, 32, 34, 35, 37, 47 and 48 (`500-6775-00` x2 + `520-5239-01` Amp Bd): Page 148 schematic
    (`LM339M` comparator with receiver on inverting inputs pins 4/8 against non-inverting reference divider + `2N3904`
    output transistor) proves clear beam drives `-` above `+` -> comparator output LOW -> transistor OFF (open switch)
    and blocked beam drops `-` below `+` -> output releases HIGH -> transistor ON (closed switch). Confirmed in
    `nascar-gameplay` (`48 -> 47` fires Q20; `37 -> 35 -> 34` fires 26 then 25; `32` triggers Q28).
- **End-of-stroke switches 81 (Right EOS, DS-4) and 83 (Left EOS, DS-2) are physically normally closed
  (`normally_closed: true`), while PinMAME synthesizes both public bits:** Page 112 (2-Flipper Circuit Wiring Diagram)
  draws both physical EOS contacts N.C., resting closed and opening about 1/16" at full stroke so the CPU re-pulses
  40 ms if a shot forces the bat back. In PinMAME, `src/wpc/core.h` defines `FLIP_SOL(x)` as `(((x)<<24)|FLIP_EOS(x))`,
  so `init_nascar`'s `FLIP_SW(FLIP_L) | FLIP_SOL(FLIP_L)` bypasses `core_updateSw`'s wired-flipper copy branch (the
  ROM's writes to Q15/Q16 drive 45-48 directly) and enables lower-flipper EOS synthesis: PinMAME overwrites public `81`
  and `83` every VBLANK from the flipper drive timers, setting synthetic public `1` after `CORE_FLIPSTROKETIME = 2`
  VBLANKs (simulated full stroke, where the physical N.C. contact is open) and `0` otherwise. Do not try to drive
  `81`/`83` from table script under PinMAME.
- **Initial active (`initial_active: true`):** `-3` (Memory Protect, closed coin door), `11, 12, 13, 14` (four balls
  in the trough), and **`39` (`Car Mech Down`)**, which Page 98 explicitly states is closed when the Car Target Up-Down
  Scoop rests down (in `nascar-gameplay`, with 39 initialized closed and opened/reclosed by the scenario, hitting 40 and
  later supplying switch 39 reclosure triggered Q5/Q14, whereas supplying switch 39 open alone fired neither).

Documented manual misprints and library/table quirks (none of which are open conflicts):

- `sega.vbs` (`swSlamTilt = 55`) and PinMAME's default Whitestar keyboard port map Slam Tilt to 55, which on NASCAR is
  Tournament Start; optional Slam Tilt is 53.
- Pages 100-101 misprint `Q21` on the Right Ramp Diverter (`Q13` on DR. 6, DR. 7, Page 106, Page 107); Page 93 misprints
  `Q22` on the Right Track Exit Diverter coil body (`Q21`); Page 107 prints `(X2)` for Q30/Q31 flashers (`X3` on DR. 6,
  DR. 7, Page 79 and ROM Single Coil Test DMD); Page 150 prints `SW. 32` as `CN7-Pin 5 / CN5-Pin 6` instead of
  `CN7-P1 / CN5-P5`; Page 151 swaps `WHT-YEL`/`WHT-GRN` labels between `SW. 20` and `SW. 21`; Page 110 misprints Lamp
  24 as `Fule`; DR. 4's Opto footnote heading retains boilerplate `14, 15, 18, 23 & 24` while its body names the true
  ten optos `14, 15, 20, 21, 32, 34, 35, 37, 47 & 48`.
- **Retained table defects (Zedonius 1.01 vs. ancestral JPSalas 1.2.0):** Zedonius 1.01 fixes the CHAMP #1 lamp strip
  (`l31..l71`) vertically on the left matching DR. 5 and models `Rotor`, `Flag`, `FlasherT1/T2/T4` and 21 playfield
  G.I. lights, 18 of them near a socket, but replaces `GICallback` with a `GetBalls` timer and maps
  `NFadeL 130/131/132` onto `l60b/l60a/l40`
  (colliding with matrix lamps 60 and 40). JPSalas 1.2.0 preserves `GICallback` and separate flasher objects. Both
  scripts also swap Q25/Q26 against the ROM and the machine.

## Mechanisms and ball handling

- **4-Ball Trough (`500-6318-24-86`) & Track Exit Popper (`500-6850-00`):** Four balls sit on roller switches 11-13
  and VUK opto 14; Q1 kicks past stacking opto 15 into the shooter lane (switch 16, manual plunger + Q2 Auto Launch).
  Because the perimeter race track wraps around the bottom apron, drained balls drop into Plastic Under-Trough
  `545-6230-00`, trip Track Exit Popper switch 30, and are kicked by Q7 up into the raised 4-Ball Trough scoop (updated
  with longer screws in Service Bulletin #161).
- **Perimeter Race Track & Ball Accelerators (`500-6915-00` / `-01` + Triple Aux Driver `520-5235-03`):**
  - **Playfield pitch:** Factory Functionality Test Step 1 (PDF 15 / Page iii) specifies a **6.5°** playfield pitch
    for the perimeter race track and warns that pitching steeper than 6.5° can prevent the magnetic accelerators from
    propelling balls all the way around the circumference.
  - Upper 1-coil accelerator (right track): ball travels upward across `sw48` (bottom/vertical opto) -> `sw47`
    (top/horizontal opto) -> Q20 magnet fires.
  - Lower 2-coil accelerator (lower-left track): ball travels counterclockwise across `sw37` (L0) -> `sw35` (L1) ->
    left lower magnet fires (ROM public 26) -> `sw34` (L2) -> right lower magnet fires (ROM public 25).
  - Left (`Q22`, assembly ref. `500-6842-00` Items 1-12, flat blade subassembly `515-7430-00`) and Right (`Q21`,
    assembly ref. `500-6842-01` Items 1-12, curved blade subassembly `515-7431-00`) Track Exit Diverters route balls
    out of the perimeter track into play.
- **Rotating Car / Hauler Back-Panel Motor & Ramps:** `Q4` (`041-5093-00`, 10 RPM @ 20V DC) drives the upper-left
  "Windmill" impact plate (`535-9527-00`) inside the hauler at the top of the Left Ramp (`sw20` opto reports car
  position; a ball passing up the Left Ramp breaks `sw21`'s opto beam, asserting public switch 21 while present). Per
  the Functionality Test (PDF 15-16, Steps 13-16 and 24), during
  ordinary play the car spins: hitting the spinning car awards "move up 1 position" and returns the ball against the
  wire gate and left into Pit Lane, while missing it sends the ball into Truck Ramp Kicker (`sw23`, `Q3` kicker) behind
  the back panel, which kicks it onto the Right Ramp, where Right Ramp gate (`sw24`) and Right Ramp Diverter (`Q13`
  mini-coil) direct it toward the left flipper. During the Multiball lock sequence (Step 24, once all 4 RACE letters
  are lit), the rotating assembly parks itself across the Left Ramp to block and hold the first two balls in Pit Lane,
  then moves clear so the third Left Ramp shot enters the rear kicker (`sw23`/`Q3`) to start main Multiball.
- **Car Target (Garage) Up-Down Scoop (`PDF 119 / Page 98`):** Test Car target (`sw40`) and flanking standups
  (`sw36` x2) guard the scoop. When down, `sw39` (Car Mech Down) is closed; `Q14` (Garage Raise, 22-1080) lifts the car
  and latches it open (opening `sw39`, exposing `sw52` Garage VUK and `Q6` Garage Kicker), while `Q5` (Garage Release,
  23-800; strength reduced in CPU 3.40+ per SB #160) releases the latch so the car drops back down (closing `sw39`).
- **Pit Lane 3-Ball Lock (`500-6837-00`):** Three sequential lock sensors—`sw32` (Bottom Opto), `sw27` (Middle) and
  `sw28` (Top)—behind two independent 26-1200 release posts: `Q28` (Right post) releases a ball back onto the main
  playfield, and `Q27` (Left post) releases a locked ball onto the outer race track during Multiball (PDF 15-16).
- **Midway Eject (`500-6846-00`) & Hot Dog Sign (`500-6845-00`):** Left playfield VUK (`sw29`, `Q8` kicker) paired
  with the oscillating Hot Dog / Midway sign (`Q29` 32-1800 mini-coil).
- **Inner Orbit Post (`500-6841-00`):** Upper-center up/down post (`Q23`, 26-1200) stopping balls in the inner orbit.
- **3-Bank Drop Targets (`500-6794-01-86`):** Right-side drop targets `sw17` (Top), `sw18` (Middle), `sw19` (Bottom)
  with single reset coil `Q12` (25-1240; fired automatically in gameplay when all three drop).
- **Captive Newton Ball (`535-9523-00` plate bracket / `535-9522-00` wire-form retainer):** Two captive steel balls
  (in addition to the four trough balls = 6 total steel balls on Page 64/83) driving into `sw38` (Captive Ball Standup).
- **Bumpers, Slingshots & Flippers:** Three pop bumpers (`Q9/49`, `Q10/50`, `Q11/51` with white `#555` LEDs `7/15/23`),
  two slingshots (`Q17/59`, `Q18/62`, two parallel blade contacts each), and lower flippers (`Q15` at public 48 / `Q16`
  at public 46, 23-1100 coils with N.C. EOS `83`/`81`).
- **UK Post Save (optional):** Board `520-5068-01` drives AUX 1 (`33`, left outlane deflector `500-5788-02`), AUX 2
  (`34`, center up/down post `500-6293-00`) and AUX 3 (`35`, right outlane deflector `500-5788-02`), controlled by UK
  cabinet buttons `1` and `8`: the left button works the left deflector, the right button the right one, and both together
  the center post (Page 114). Do not confuse the deflectors with the **adjustable outlane posts**: those are fixed posts
  with a rubber, which every machine has in the short slot before each outlane; a deflector's plunger comes up through an
  opening of its own, which the bare production board does not have. Optional `Q24` is the 5v DC coin meter (pulsed by coins on `sw5` in gameplay).

## Lamps, flashers and general illumination

- **Controlled lamps (1-80):** 78 playfield lamps (`1-78`) plus optional Tournament Button (`79`) and Start Button
  (`80`). Lamp 8 (`SPECIAL & MILLIONS`, `#555` x2 on both outlanes) and Lamp 60 (`SPINNERS X2 (@ MAX)`, `#44` x2 on
  both spinners) each have `quantity: 2` (confirmed by DR. 5, both tables and Page 80's 63 IDC `#555` sockets). Lamps
  7, 15 and 23 are `#555 White LED` (`112-5024-08`); Lamp 32 (`PIT ROAD SIGN`) is `#44 Yellow` (`165-5053-06`). Six
  lamps (`3, 10, 19, 51, 59, 75`) carry different insert legends on Grand Prix.
- **Flashers (4 outputs, 9 `#89` sockets matching Page 79):** `Q19` Back Panel Upper Right (1 bulb, green Mini-Mars
  cover `550-5031-04`), `Q30` Left x3 (yellow Mini-Mars dome above left sling, center-left playfield, upper-left above
  left spinner), `Q31` Right x3 (yellow Mini-Mars dome above right sling, center-right playfield, upper-right beside
  Test Car), and `Q32` Test Car x2 (upper-left above left bumper and below Test Car scoop).
- **General illumination (`gi.relay`, public 0):** Four 5.7v AC fused circuits (Page 109): F24 Upper Playfield x9 (`B`),
  F25 Lower Playfield x6 (`Y`, including 2 `#555`), F26 Left/Right/Upper Playfield x5 + US Coin Door x2 (`G`, Euro x3),
  and F27 Upper Playfield x1 + Back Panel x10 (`V`, 6 clear + 4 yellow `#44`) = **33 standard US bulbs** (21 playfield +
  10 back panel + 2 US coin door). Backbox lighting is a separate 24" `F20T9CW` fluorescent tube. Note that Page 78's
  overall `#44` parts summary (54 clear + 7 yellow `#44` bulbs across 57 small bayonet sockets) exceeds the 16
  controlled `#44` plus 29-31 G.I. `#44` bulbs reconciled from DR. 5 and Page 109, consistent with Page 109's footnote
  that G.I. bulb quantities may change during production.

## Spatial status and why the record stays partial

Places come from two checks. The lamps and the switches and coils that stand at a playfield part keep the coordinate of the
table's object where the location drawings (DR. 4, DR. 5 and DR. 7) put the same part; that check covers all 80 playfield
lamps. All other devices are measured on a flat scan of a bare production board and the manual's drawings
(`tools/nascar_register.py`; every position and difference is in `reports/spatial/stern/nascar-2005.md`):

- **On the bare board:** the 21 G.I. sockets of the playfield, the six flasher bulbs that the table does not model, the
  three accelerator magnets, optos 34, 35, 37, 47 and 48, and the Track Exit Popper (30, Q7). The wiring diagram on
  Page 109 or a location drawing shows each at the same place.
- **Table objects that hold:** the flippers, slingshots, two bumpers, race-track diverters, drop-target bank, test car, garage targets,
  windmill wheel, Hot Dog Sign and the two Mini-Mars domes stand where the board, a drawing or a photograph puts them.
- **On one drawing alone:** trough switches 11-15 and up-kicker Q1, the Right Ramp Diverter Q13 and the end-of-stroke
  contacts 81 and 83. The drawing draws the part itself, between points that other sources confirm. The trough rollers are
  taken along the ball channel from the trough's side view on Page 83; the slot cut in the bare board ends within 0.01 of the
  drawn channel.
- **Back panel:** its ten bulbs stand upright at the rear edge. Photographs of one NASCAR and DR. 7 agree on each bulb's
  place along the panel within 0.015, and no other lens or read moves a bulb along it by more than 0.02.
- **Two bulbs** of the 33 light the coin door and have no place on the playfield.

The record remains `partial` with `missing: ["spatial_placement"]` because of the **three posts of the UK kit** (AUX 1-3,
public 33-35). DR. 6, Page 104 and Page 114 list them, but neither the coil map (DR. 7) nor the bottom view on Page 109 draws
them, and the bare board has no opening for them. The short slots before the outlanes hold the adjustable rubber posts of
every machine, not the deflectors. The small picture on Page 104 cannot place the kit: it puts the center post below the
drain opening, where the board has the rail and the exit channel, and the right deflector on the two holes of the lane guide.
UK boards may have been drilled differently, so the posts stay `optional` without a coordinate. A photograph of the outlanes
and the drain area, or of the underside, of a NASCAR or Grand Prix sold in the United Kingdom, or Stern's installation sheet
for the kit, would settle it.

## Author construction checklist

- **Ball path:** Set playfield pitch to **6.5°** (Functionality Test Step 1, required for the perimeter race track
  magnets). Build the 4-ball trough (11-14, stacking opto 15, Q1) fed by the under-trough Track Exit Popper (30,
  Q7), manual/auto shooter (16, Q2), perimeter race track with upper 1-coil (48/47, Q20) and lower 2-coil (37/35/34,
  public 26 left / public 25 right for the 4.50 ROM) accelerators, Left/Right Track Exit Diverters (Q22/Q21), Pit Lane
  3-ball lock (32/27/28, posts Q27/Q28), Midway Eject (29, Q8), Truck Ramp Kicker (23, Q3), Right Ramp Diverter (24,
  Q13), Inner Orbit Post (Q23) and 3-Bank Drop Targets (17-19, Q12).
- **Toys & scoring:** Build the Car Target Up-Down Scoop (Q14 raise, Q5 release, Q6 VUK, sw39 down, sw40 target, sw36
  x2, sw52 VUK), Rotating Car / Windmill (Q4 10 RPM motor, sw20 opto), Hot Dog Sign (Q29), 2-ball Captive Newton Ball
  (sw38), three pop bumpers (Q9-Q11 / 49-51), two slingshots (Q17-Q18 / 59, 62), two spinners (33, 42), three center
  standups (43-45), orbits (25, 26), outlanes/inlanes (57, 58, 60, 61) and lower flippers (48/46, N.C. EOS 83/81).
- **Initial state:** Initialize `-3`, `11-14` and `39` at 1; pulse `15` per trough kick.
- **Bindings:** Bind Q15 at 48, Q16 at 46, public 26 to Left lower accelerator magnet and public 25 to Right lower
  accelerator magnet, against the manual and the retained tables. Bind `GICallback` (not a ball-count timer) and keep
  flashers 30-32 separate from matrix lamps 60 and 40.

## Sources

- `manual.stern.nascar.2005`: SHA-256 `fdde9eedbd684f972413c14e724dc39a96107e205c737bc68594561988fa8c30` (Stern
  `Nascar_Manual.pdf`, 230 pages, `780-5086-00`); excerpts under `evidence/excerpts/stern.nascar.2005/`.
- `service-bulletins.stern.nascar.158-161`: Stern Service Bulletins #158-#161 (`sb158.pdf` through `sb161.pdf`).
- `vpx-table.nascar-zedonius-1-01` (`1bb18772...`) and its embedded script (`e78c4ee6...`), with the retained 925-file
  extraction and manifest (`7d720108...`) and retained `vpxtool export obj --units vpu` world-space export (`751b57e7...`);
  corroborated by ancestral table `vpx-table.nascar-jpsalas-1-2-0` (`506ea3e7...`) and pinned `vpxtable_scripts` corpus scripts.
- `vpm-script-library.sega-vbs`: `sega.vbs` (`d6e508aa...`).
- `runtime.nascar.service-tests-and-gameplay`, `runtime.nascar.nas301-lower-magnets`, and
  `runtime.nascar.nas400-lower-magnets`: eight LibPinMAME runs across V3.01, V4.00 and V4.50 (`pinmame64.dll` from
  `46e1a01a`), summarized under `evidence/runtime/whitestar/nascar-*.json` with DMD frames pinned in
  `tools/seeds/stern/nascar-2005-frame-readings.json`.
- `drawing-callouts.nascar.2026-12-16`: `tools/seeds/stern/nascar-2005-callouts.json`.
- `register.nascar.2026-12-24`: `tools/seeds/stern/nascar-2005-register.json` and `nascar-2005-cameras.json`, with the
  bare-board scan `scan.nascar.bare-playfield`, the owners' photographs `photos.nascar.pinside` and the dealer's picture
  `photo.grand-prix.uk-dealer`, all retained under `nascar-2005-positions-2026-12-24` with a pinned manifest.
- `forum.pinside.nascar-lower-magnet-wires`: posts #1971 and #1972 of the owners' club.
