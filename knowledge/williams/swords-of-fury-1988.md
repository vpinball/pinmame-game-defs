# Swords of Fury (Williams 1988)

Coverage: **author ready.**

## Physical identity and software

Williams model 559 is the June 24, 1988 physical machine, verified against IPDB 2486 and the factory operations/parts manuals. The OPDB identity remains `GrPzV-MDxj7`. It has four flippers, a five-target M-A-G-I-C mini-playfield row with five individual reset coils, three spinners, seven Avenger standups, two slingshots, two powered diverters, an outlane kickback, eject/lock fixtures, and a three-ball trough. No pop bumper or motorized toy is fitted.

The five pinned drivers are `swrds_l1`, `swrds_l2`, `swrds_lg2`, `swrds_rr1`, and `swrds_rr1b`. They select one `swrdsGameData` (`GEN_S11B`, `s11_dispS11b1`, mux 12, `FLIP_SWNO(58,60)`, no per-game flags or custom solenoids). L-1 and L-2 are production revisions. LG-2 is the German U27 L-2 upgrade with the L-1 U26, whose chip label G2 differs from its displayed L-2. The Richrom/Lionman revisions change firmware on the 1988 physical hardware; one suppresses swords sounds. Firmware dates are not new machine dates. Available ROMs were checked member-by-member against the pinned source, including inherited sound ROMs in the parent archive; no German gameplay run is claimed without a matching archive.

## Controller contract

Switches and lamps use sequential column-major addresses 1-64. Preserve every matrix cell, including blank/unused rows. The four service switches are-7 Advance,-6 Auto-Up/Manual-Down,-5 CPU Diagnostic and-4 Sound Diagnostic. One country jumper is DIP 0. The System 11 CPU reads the switch matrix directly and this game supplies a zero inversion mask. Physical construction and ROM-active level must be read together; no consumer-wide inversion should be added.

The cabinet flipper buttons are public 82(right) and 84(left), copied on every update to matrix 60/58. A host write to 60/58 is overwritten. The remaining six positions 81-88 are enumerated as unreachable by the ROM's eight-bit column strobe. The driver's cabinet wiring does not synthesize EOS inputs. Synthetic outputs 45/46 and 47/48 describe right/left flipper state while game-on 23 enables; the cabinet buttons operate two bats per side. These outputs do not create four extra independently controlled physical coils.

Solenoids 1-8 are the A side of the relay-multiplexed driver bank;25-32 are its C side, selected by relay 12. Keep factory printed A/C names and public addresses distinct. Special drives 17-22 are derived from the selected System 11 PIA permutation and checked against the game's own service order. General illumination is an ordinary solenoid-group output 10, not a separate GI callback. The same output energizes relay boards on the playfield and insert board; an energized relay blacks out GI. The address enumeration also disposes the driver-specific/custom/synthetic ranges through 64; a quiet trace alone is not used to call an address unused.

Four physical seven-digit score displays occupy controller indices 0-3 and segment starts 1,9,21,29. The upper pair is alphanumeric and the lower pair numeric; all four are in the backbox. `s11_dispS11b1` aliases `s11_dispS11a`.

## Physical evidence and source distinctions

The operations manual's parts lists, wiring matrices and schematics control physical fitment. Its switch 2 parts-list row says Not Used, while its own matrix positively identifies the German Score Board and the ROM uses that name. Input 2 therefore remains optional German cabinet hardware. This game does not set `S11_MUXSW2`, so it must not be relabelled as A/C feedback. Center coin 5 is explicitly Not Used(USA) and is optional rather than silently dropped.

Lamp 8 and 25 have visibly blank matrix cells, while the complete factory lamp location list explicitly prints (Not Used) for both. The excerpts preserve these distinct source readings. Seven bindings 6,7,16,41,42,51,52 each have an explicit two-lamp mark: one on the playfield and one on the backglass. Jackpot lamps 57-64 are backglass-only. A bloom light or VR proxy is not another bulb.

The retained bord table binds `swrds_l2`, credits rothbauerw, Uncle Paulie, Sixtoe and Apophis, and includes upper-playfield/VR changes through 005. It was supplied by the user and retained byte-for-byte, but was not launched in VPX during curation. Controller claims are cross-checked with the real ROM's service/gameplay probes. Its geometry is observed recreation evidence, not automatically a factory measurement. The older local 1.5 script credits takut/HauntFreaks and expressly says the table was not verified; it is a lead, not independent validation.

Output 11's table callback is commented out even though the factory fits the backglass swords flashers. Decorative VR effects on 25/30/32 and synthetic 46/47 do not establish extra backglass flashers. The bell-like sound at 7 is a table substitution for the factory knocker/optional ticket circuit. These are consumed-table omissions/substitutions, not unresolved disagreements about the physical machine.

## Spatial evidence

The optional German score-board input 2 reads active at 1 in the ROM's Switch Levels test, and neither the driver nor the board read path inverts it, so its contact is open at rest. Holding it closed for a whole game stalls play in a harness run, so a game without the board must leave it at 0.

Player-view coordinates use x0 left/x1 right and y0 rear/y1 apron. Exact retained bounds are 0,0 to 952.9412,1976.471 VPX units. Table coordinates are produced by the repository extraction helper with six-decimal rounding; the retained source and extraction manifests make them reproducible.

Four kinds of evidence place the devices, and the curator recomputes all of them on every run:

- **Factory drawings.** The coil, switch and lamp location drawings (operations manual PDF 41, 42 and 45) were read without sight of the table. A table object is confirmed when its own callout ends within 0.07 of it. Two balloons on PDF 41 are misprints: 20 at the bottom diverter is 17, and 17 at the left outlane arrow is 16. The rear 63 on PDF 42 stands where 61 is missing.
- **Holes and inserts in the wood.** A scan of a bare playfield and photographs of another one from above and below show the drilled holes. They place the 18 general-illumination sockets of the main playfield, the flash lamps 16, 25-31 and the 10-point switches 37 and 40, whose table objects have no position of their own. The holes cut into the table's baked playfield picture agree with them.
- **Undersides with their mechanisms.** Photographs of two games show the tips of the trough switches 12 and 13. The three switches stand one ball apart; the retained table and the drawing spread them wider.
- **Raised parts.** Where a part stands above the wood, the sight lines of several photographs are crossed. This places the red-capped lamps 46-48, the bulbs of lamp 37 and flash lamp 32, the tube switches 15 and 16, the ramp switches 38 and 46, spinner 39 and the three bulbs of the mini-playfield. Every one of them was read twice, and the spatial report shows how little it moves when the reads and the lenses change. The faces of the five drop targets (lamps 17-21), the rear flash lamp 9 and the loop's gate were located the same way, but they rest on the drawing's callouts.
- **The ROM.** Passing the loop in both directions tells which of its two switches belongs to which direction, see below.

The retained table crosses two pairs. Its lights l38 and l39 stand under the wrong inserts: 3X (lamp 38) is the rear one, as the playfield's lettering and the drawing show. Its loop triggers sw61 and sw62 are on the wrong legs: with the right COLLECT lamp lit the ROM pays only for a pass that closes 62 first.

The general illumination has 21 bulbs on the playfield side: 18 in the main playfield and three on the left of the mini-playfield. The retained table lights 15 for the main playfield.

Coil effects are projections onto the part or ball that the coil moves. They do not locate a winding. Drop-target, trough and slingshot switches are projected onto their own fixture. FL_* light glows and f*_render flashers are not sockets.

**The top loop has one gate, not two triggers.** It hangs over the right leg and carries both switches: the one with white-green wires is 61, the one with white-blue wires 62. A ball from the right closes 62 first, a ball from the left 61. The ROM takes the direction from the first closure and needs no second one.

**The tube switches 15 and 16** are screwed to plates beside the wire rails, and only their wires reach between them. Their positions are the plates'. The ball rolls about 0.09 to the right, near x 0.867, where the retained table has its triggers.

Where the published points disagree with the factory drawing by more than 0.07 (switches 12, 13, 38, 39 and 46, flash lamp 32), the photographs of the machines decide, and each device's note gives the distance.

IPDB photos 70430 (Olivier Rannou, partly stripped playfield) and 31484 (James Greenhalgh, upper playfield) and Pinside gallery photo 4086267 (backglass) were inspected privately. The photographs that carry measurements are listed in the excerpts `playfield-photographs.md` and `playfield-photographs-2.md`. Photographs and original manuals and tables remain outside Git; only factual excerpts, compact derived evidence and hashes are committed.

## Mechanism recreation

The following mechanism descriptions are generated from the reviewed semantic seed; table velocity, travel speed, random variation and animation timings are recreation tuning unless a source explicitly measures them.

The factory wiring table explicitly gives top-center output 9 two flashers (one playfield, one insert board), output 11 three insert-board swords flashers, output 26 two playfield flashers and output 27 one insert-board plus one playfield flasher. The abbreviated location list omits the playfield branch at 9. Wiring-table AE-23-800 versus parts-list AF-23-800 at 1/2/4 and opto-board C-11844 versus operations C-111844 are retained as wiring/part details, with structured data following the game wiring table or dedicated assembly table.

## Portable evidence

The machine source records link reviewed factual transcriptions under `evidence/excerpts/williams.swords-of-fury.1988/`. The compact `evidence/runtime/system-11/swords-of-fury-service-and-gameplay.json` pins 17 complete traces and scenarios. It preserves source/ROM/native identity and diagnostic text without ROM bytes. Run `tools/verify_swords_of_fury_runtime.py` with the review-artifacts root to independently reconstruct the controller contracts. The two loop-direction runs are kept beside them and described in the excerpts `loop-order.md` and `loop-single-closures.md`. The literal curator seed, the measurement seeds and the evidence binding register under `tools/seeds/williams/` reproduce the definition and pin all retained originals, complete extraction, manual renders and raw probes. Source roles remain distinct: factory physical construction, pinned emulator transport, ROM behavior, and observed/candidate table geometry.

### Outhole, Three-Ball Trough and Manual Shooter

Three installed balls. Outhole 10 kicks via 1 into the trough; trough 11/12/13 are right/middle/left. Feeder 2 serves the right-hand ball to shooter 14; remaining balls gravity-feed. Assert occupied switches while a ball rests, update only on actual movement. Manual spring plunger launches the served ball; no ROM-controlled shooter coil. The retained table initializes 11..13 closed. Ball search/retries are ROM behavior, not proof a coil directly closes a sensor.

### M-A-G-I-C Individually Reset Drop Targets

Five upper mini-playfield targets ordered M,A,G,I,C from left to right. Each target latches down and asserts its opto until its OWN reset:17->15,18->5,19->8,20->21,21->22. Reset raises target and clears its opto after physical travel. Do not reset the whole row from one coil or pulse the switches. The lowered row lets a ball enter the rear payoff return; progressive ROM reset timing changes time on the mini-playfield. Initial reset, restart, incomplete resets and stuck-target search are handled by ROM; a coil callback alone is not proof of completed travel. Parts Information PDF 17 identifies C-11844 as the opto board, not the complete bank assembly; its OP1..OP5 use 5490-10159-00 opto interrupters. Operations PDF 42 prints C-111844, retained as the parts-list discrepancy.

### Top Left Eject Hole

Ball rests in top-left eject hole 54 until coil 4 ejects it into the mini-playfield route. Hold 54 while captured, release when ball leaves. Retained SolLock clears 54 on kick; table random velocity is tuning, not factory data.

### Left Slot Lockup and Upper Entry

Upper-left entry 56 leads to the left-slot lockup 55. Hold 55 while captured. Coil 6 kicks the ball up the left route; the retained script clears 55 on ejection. Entry 56 is a separate passing sensor, not directly actuated by the coil. Ball routing, not switch naming, distinguishes this from top eject 54.

### Left Outlane Kickback

Ball in left outlane 57 can be returned up the lane by kickback 14 when lit. Hold/contact follows ball location; a kick changes velocity and switch releases only when the ball leaves. Lamp 49 indicates availability; output 16 is a separate local flasher. The table's velocity/lift parameters are recreation tuning.

### Bottom Diverter

Coil 17 moves the bottom diverter finger; deenergizing returns it by spring. Script bottomgate.RotateToEnd on 1 and RotateToStart on 0. Tube switch 16 senses passing balls, not diverter end position. No separate end-stop feedback is declared; route balls from actual gate pose and geometry, not from a synthetic sensor.

### Top Diverter

Coil 19 moves the top diverter finger; deenergizing returns it by spring. Script topgate.RotateToEnd on 1 and RotateToStart on 0. Tube switch 15 senses passing balls, not diverter end position. No separate end-stop feedback is declared; route balls from actual gate pose and geometry, not from a synthetic sensor.

### Left Slingshot

Left rubber impact closes scoring switch 63; the kick contact and coil 18 supply rebound. Scoring contact differs from the direct special-solenoid kick contact; retained table animates rubber locally and pulses the scoring switch. Do not infer a ROM-fired coil callback merely from that animation.

### Right Slingshot

Right rubber impact closes scoring switch 64; the kick contact and coil 20 supply rebound. Scoring contact differs from the direct special-solenoid kick contact; retained table animates rubber locally and pulses the scoring switch. Do not infer a ROM-fired coil callback merely from that animation.

### Right Cabinet Flipper Pair

One cabinet right button drives the lower-right and mini-playfield right bats. Lower pair coils are FL11630/50VDC; upper-left and mini-playfield right use FL11753/50VDC. Cabinet wiring and EOS contacts manage power/hold; PinMAME only publishes synthetic pair [45, 46] from button 82 when 23 enables. Hold button for raised bats, release for spring return. EOS is not a separately host-driven public sensor on this driver. Script SolRFlipper moves both bats; geometry and speed remain table-owned.

### Left Cabinet Flipper Pair

One cabinet left button drives the lower-left and upper-left bats. Lower pair coils are FL11630/50VDC; upper-left and mini-playfield right use FL11753/50VDC. Cabinet wiring and EOS contacts manage power/hold; PinMAME only publishes synthetic pair [47, 48] from button 84 when 23 enables. Hold button for raised bats, release for spring return. EOS is not a separately host-driven public sensor on this driver. Script SolLFlipper moves both bats; geometry and speed remain table-owned.

### Spinners, Avenger Targets and Ramp/Loop Paths

Three spinners are 23/24 in left loop and 39 at left entry; pulse per actual rotation. Seven Avenger standups 26..32 spring back after impact. Upper/lower right 10-point contacts 37/40 are separate from spinner 39. Ramp/tube/return-lane switches pulse as balls pass, while resting lock/trough contacts hold. The top loop has one gate at its right leg with two switches: 62 closes first for a ball that comes from the right and 61 first for one from the left. The ROM reads the direction from the first closure and needs no second one, so a recreation can use one gate and close the switch of the side the ball comes from; the retained table uses two crossed triggers instead. Passive gates, rubber, rails, the centre mini-post and manual plunger require table geometry but no additional controller actuators.
