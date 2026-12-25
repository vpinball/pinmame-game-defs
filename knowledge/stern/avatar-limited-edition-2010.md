# Avatar Limited Edition (Stern, 2010)

Coverage: **partial - the bulbs of the bottom arch's two flashers (output 27) have not been seen, whether lamps 20 and 44-46 are fitted is open, and the parts on the ramps and the shooter lane's metal strips have only observed positions; everything else is validated**

## Unresolved placements

- Output 27, the pair of flashers in the metal bottom arch. Their placements are the middles of the two blue windows, measured on photographs beyond their controls, and no picture shows the bulbs behind them: not the service manual, whose charts and drawings are the Pro's, not the archived pictures of IPDB 5653, not the owner and dealer photographs found. Resolution path: a photograph of the underside of the Limited Edition's bottom arch, or of the arch taken off, that shows its two sockets.
- Lamps 20 and 44-46 (1X, 2X, 4X, 8X). The ROM drives them and names them, and the bare Pro board has no insert for them, but nobody has traced their wires on this edition. A photograph of its underside shows no socket that could be theirs, and none lights in one with every insert lit. A real machine's single lamp test names them with their wire pairs, and IPDB prints 'All previously unused lamps are not fully-functioning', which can be read either way. Resolution path: a Limited Edition in the single lamp test at lamps 20, 44, 45 and 46, noting what lights, or its lamp harness traced from J13 pins 4, 5 and 6 with J12 pin 6, and J13 pin 6 with J12 pin 3.
- The parts on the ramps. The two blue domes of Q31 and the exit gate, switch 52, are triangulated from photographs that show them 1.0 to 11.7 in beyond the parts of the board that fix the pictures. The sight lines meet within 0.44 in, and the ramp's assembly drawing (manual page 19) names the same parts at the same places without dimensions, but the factory's plans of the board do not draw the ramps. Resolution path: a photograph from above that shows these parts and, further out, parts whose places are known, such as the corners of the board; or the bare ramp measured against its mounting holes.
- Two parts of this edition alone. Switch 41, the gate at the entry of the ramp, and the metal detector's strips along the shooter lane (public switch 72) are triangulated from photographs that show them 2.8 to 8.8 in beyond the parts that fix the pictures. Resolution path: a photograph from above whose controls reach past them, such as the corners of the board.

## Identity and evidence precedence

This definition covers `avr_101h` and `avr_120h`, the 250-unit Limited Edition/Premium physical machine identified as IPDB 5653, model I-00B6, released on 2010-12-02. The exact `avr_120h` ROM service tables and real-machine diagnostic dump establish LE-specific names. The exact known-working Pro VPX script is ground truth for shared controller behavior and mechanisms; no independently proven LE VPX table was found, so LE-only causality is additionally validated through exact-ROM service tests, owner/service documentation, and the physical edition record. The official manual controls common wiring and construction facts.

## Four-ball set and ceramic Na'vi detection

The LE still uses four balls, not five: three steel balls and one ceramic Na'vi ball. Trough switches are 18-21, jam opto 22, up-kicker output 1, and shooter switch 23 with manual plunger plus auto-launch output 2. Two exposed metal rails, one on each side of the shooter lane's groove near its front end, are dedicated D8/public switch 72. A steel ball bridges and closes them; the nonconductive ceramic ball leaves them open, which tells the ROM to begin Na'vi double scoring. Preserve per-ball material identity through every drain, trough shift, and serve so detector and magnet response remain correct.

## AMP three-bank, suit, magnet, and marching legs

The AMP bank moves targets 42-44 together between switch 46 up and 45 down under output 5. Exact diagnostics show output 5 asserted from 46 while moving toward 45; the proven table supplies the 25-step Z range and collision gating. The AMP suit uses motor 19 plus direction relay 13 between switch 58 up and 57 down. Starting at 58, the exact service test asserts 13 and 19 and reports movement toward 57. Magnet output 3 influences steel balls without centering them. LE adds unsensed right/left marching-leg actuators on outputs 4/12; alternate their pulses so the suit physically walks rather than treating them as lamps.

## Motorized transporter pod

The transporter is a separate LE playfield mechanism, not the Link lock animation. One motor is driven through reversing relay output 14. Switch 47 is down and switch 48 up. Exact `avr_120h` service tests prove both directions: from 48/up, output 14 deasserts while moving toward 47/down; from 47/down, it asserts while moving toward 48/up. Endpoint switches stop travel. Build the pod's moving collision/cover geometry with a single reversible motor path; do not invent a second motor output or an auxiliary-board channel.

## Link lock and shared playfield

Switch 14 reports the Link lock. Output 6 raises its pins and output 7 controls the latch; this ball-retention mechanism is separate from transporter output 14. One captive ball uses inverted/normally-closed switch 39. LE adds left ramp entrance switch 41 before common ramp exit 52. Spinners are 9/40, orbits 10/35, flippers outputs 15/16 with public button/EOS pairs 84/83 and 82/81, pops 9/30, 10/31, 11/32, and slings 17/26, 18/27.

## Lamps, flashers, and controller capacity

LE adds two flashers on output 27 behind the blue windows of its metal bottom arch. Manual PDF page 41 proves eight J13 lamp-column drives against ten J12 lamp returns; the JSON records both wires/pins for every matrix address. Output 8 is the factory-included shaker. Lamps 25 and 65-80 are unused. The ROM also names four scoring lamps, 20 and 44-46 (1X, 2X, 4X and 8X). The bare Pro board has no insert for them and no picture of a Limited Edition shows them, but their wires have not been traced, so leave them out or keep them invisible until that is settled. Q20-23 and Q25-32 are flashers. The common scanned manual is Pro-only for Q4/Q12/Q14/Q27: its board schematic proves their Q/control pins but its coil chart leaves their power feeds blank, so the definition does not invent LE wire colours or voltages. PinMAME declares `SAM_GAME_AUXSOL12`, but exact diagnostics and physical evidence show no installed Avatar auxiliary controlled devices; public 51-66 are explicit unused emulator capacity. Synthetic game-on 33 has no coil, and legacy public queries 34-36 alias it rather than naming separate devices.

## Where the parts are

The retained table models the Pro with a few shortcuts, so build these parts from the measured positions rather than from its objects.

- The ramp starts at the left, runs along the rear and turns forward at the rear right corner. Its exit switch 52 is a rollunder gate on that corner, not a rollover further down the straight. The two blue domes of Q31 stand on the ramp's right rail about three inches above the board.
- Each slingshot has two leaf switches in parallel, one on either side of its kicker.
- The trough has roller micro switches at 18, 19 and 20. Switch 21 and jam switch 22 are the two beams of the dual opto boards at the exit end: 21 crosses the ball that rests on the kicker, 22 passes above it.
- The launch arm of output 2 reaches the ball at the front end of the shooter lane.
- The Link lock's two coils and its switch share one assembly at the lock. The suit's gear motor hangs under the board at the rear right, with switches 57 and 58 beside its crank.
- Q20, Q22, Q23, Q25, Q26, Q29 and Q32 have one bulb each. Q28 has two, Q30 two on the left side and Q31 two on the right. Q21 is a pair of blue domes near the two ends of the panel behind the playfield.
- The board carries 29 general illumination bulbs, among them four over the lane guides, four over the slingshots and two spot lamps that swivel on posts behind the slingshots. Four more sit near the top edge of the panel behind it.
- Left slingshot spot lamp: held by a bracket on top of the slingshot's rear post, so it can be turned. It stands differently on 3 machines, up to 0.057 apart by the second reader and 0.056 by the first; the limit is 0.035. The machines stand 0.056 (machine IPDB 5653), 0.024 (machine Pinside 4155259), 0.039 (machine dealer) from the place (0.249, 0.658). That place is the collar on the factory's top view. The limit is the one of the game's photo register, set before this comparison was made. The placement is therefore not the bulb but the lamp's fixed mounting, a projection of the emitter: the screw that holds its bracket on top of the slingshot's rear post, at (0.227, 0.678), which doesn't move when the lamp is turned. Two readers put it up to 0.017 apart on 3 machines. Over every lens that the photographs' controls allow it lies up to 0.013 from the placement with the two readers' own points, which decides, and up to 0.014 with all reads moved the worst way at once. At any height from 50 to 150 VPX units the machines are at most 0.028 apart and 0.029 from the placement, which is taken at 75. The bulb lies 0.038 (machine IPDB 5653), 0.046 (machine Pinside 4155259), 0.029 (machine dealer) from the placement. The hole of that post in the scan of the bare board is at (0.235, 0.678), 0.008 from it.

## Author construction checklist

- Build the typed four-ball trough, metal-rail shooter detector, manual/auto shooter, motorized AMP bank and suit, non-centering magnet, alternating marching legs, reversible transporter with both endpoints, Link lock/latch, captive ball, flippers, pops, slings, ramps/orbits, spinners, lanes, targets, shaker, and the bottom arch's flashers.
- Initialize switches 18-21, 46, 48, and 58 active. Keep ceramic material identity, switch 39 polarity, EOS polarity, motor endpoint exclusion, and moving collision geometry accurate.
- Bind every matrix/dedicated/DIP input, Q1-Q32, game-on 33, explicit unused auxiliary 51-66, lamp 1-80, GI 0, and the DMD. Do not add a physical aux board or device merely because PinMAME reserves address capacity.
- Use the proven Pro script for shared runtime behavior, exact LE service diagnostics for added mechanism direction/endpoints, and the manual/IPDB records for physical construction boundaries.

## Sources

- `manual.avatar-pro-le.2010`: official Stern manual, SHA-256 `afaed95b1b3406193a234a4afa579f15bc5bb3c4cd92859def4ad7b202fab04b`; organized under the external Avatar manual cache.
- `service.avatar-le.real-machine-dmd-1.2`: authenticated real-machine diagnostic archive SHA-256 `9ed7b04692e5891305ae17f6f1685a2a95901b26bf987328e4d6769eafffc85b`; decoded diagnostic stream SHA-256 `d5334e30dc52cd989aee65188e47f514c09e87384b635d2b442fdce57481b7cf`.
- `rom.avatar-le.avr-120h`: exact LE ROM archive SHA-256 `264a1ad74e2d247b212837951d9528910ee9b6a127a5eaaac51dcd6572344269`; ROM bytes remain external.
- `runtime.avatar-le.boot-start`: corrected callback-state evidence SHA-256 `6d00f26380ed4c71b7a921a38fe241bf3a675e472be884c742ee35ac4e8f99e8`.
- Positions, with their pictures and checks: `reports/spatial/stern/avatar-limited-edition-2010.md`.
- Transporter, suit, and three-bank exact service-test hashes are recorded in the definition sources and mechanism-diagnostic evidence file.
