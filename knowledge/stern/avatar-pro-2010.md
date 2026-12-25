# Avatar Pro (Stern, 2010)

Coverage: **partial - whether lamps 20 and 44-46 are fitted is open, and the parts on the ramps have only observed positions; everything else is validated**

## Unresolved placements

- Lamps 20 and 44-46 (1X, 2X, 4X, 8X). The ROM drives them and names them, and the bare Pro board has no insert for them, but nobody has traced their wires on this edition. Resolution path: a Pro in the single lamp test at lamps 20, 44, 45 and 46, noting what lights, or its lamp harness traced from J13 pins 4, 5 and 6 with J12 pin 6, and J13 pin 6 with J12 pin 3.
- The parts on the ramps. The two blue domes of Q31 and the exit gate, switch 52, are triangulated from photographs that show them 1.0 to 11.7 in beyond the parts of the board that fix the pictures. The sight lines meet within 0.44 in, and the ramp's assembly drawing (manual page 19) names the same parts at the same places without dimensions, but the factory's plans of the board do not draw the ramps. Resolution path: a photograph from above that shows these parts and, further out, parts whose places are known, such as the corners of the board; or the bare ramp measured against its mounting holes.

## Identity and evidence precedence

This definition covers `avr_106`, `avr_110`, and `avr_200`, the Pro physical machine identified as IPDB 5618 and released on 2010-08-27. PinMAME roots these drivers under `avr_120h` for software lineage, but that does not add Limited Edition hardware. The exact known-working `avr_200` VPX script is ground truth for public addresses, contact polarity, initial state, ball routing, and shared mechanism causality. The official scanned manual governs Pro/common physical inventory and wiring, the exact ROM service tables govern localized labels, and pinned PinMAME governs SAM transport and display topology.

## Pro versus Limited Edition

The exact `avr_200` service table marks matrix switch 41 and transporter endpoints 47/48 unused. It leaves Q4, Q12, Q14, and Q27 as unnamed coil numbers; the physical Pro omits the marching AMP legs, transporter motor, and bottom-arch flashers installed on LE. The ROM also names four scoring lamps, 20 and 44-46 (1X, 2X, 4X and 8X). The bare Pro board has no insert for them; whether either edition has them elsewhere is open. Shaker output 8 is optional on Pro. Do not project the ceramic Na'vi ball, metal detector D8/public 72, motorized transporter pod, marching legs, or LE bottom-arch window onto this machine.

## Ball path and shooter

The trough carries four steel balls on switches 18-21, with jam opto 22 and up-kicker output 1. Shooter switch 23 supports both the manual plunger and auto-launch output 2. Preserve real occupancy and ball identity through drains and ejections. Main travel sensors are left/right orbit 10/35, spinners 9/40, left ramp exit 52, top lanes 11-13, outlanes/returns 24/25/28/29, and left return-lane R input 1.

## Motorized AMP mechanisms

The AMP three-bank contains targets 42-44 and moves as one collision assembly. Switch 46 is fully raised and 45 fully lowered; output 5 changes the motor/relay state. The proven table travels from Z 25 to -24 in 25 steps and removes target collision below the playfield. The AMP suit uses motor output 19 and direction relay 13 with endpoints 57 down and 58 up. Output 3 is a non-centering magnet near the suit. Model moving collision geometry, endpoint transitions, and magnetic force rather than only animating artwork.

## Link lock, captive ball, and standard devices

Switch 14 reports Link lock occupancy. Output 6 raises the lock pins and output 7 controls the retaining latch; preserve the physical barriers even if the Jake/Link cover is animated with them. One captive ball pulses inverted/normally-closed switch 39. Flippers are outputs 15/16 with button/EOS pairs 84/83 and 82/81; EOS contacts are normally closed. Pops use output/switch pairs 9/30, 10/31, and 11/32. Slings use 17/26 and 18/27. Fixed targets are NAVI 2-5, right bank 7/8, center 17, AMP standups 36-38, and moving-bank faces 42-44.

## Lamps and controlled devices

Bind Q1-Q32, synthetic game-on 33, explicit unused SAM auxiliary compatibility addresses 51-66, lamp matrix 1-80, GI 0, and the 128x32 four-bit DMD. Manual PDF page 41 proves eight J13 lamp-column drives against ten J12 lamp returns; the JSON records both wires/pins for every address. Q20-23 and Q25-32 are flashers rather than insert lamps. Lamps 25 and 65-80 are unused on both editions. The Pro's board has no insert for lamps 20 and 44-46, which the ROM names 1X, 2X, 4X and 8X, and their wires have not been traced, so leave them out or keep them invisible until that is settled. Public solenoids 34-36 are a legacy `PinmameGetSolenoid` alias of game-on 33 and must not become physical outputs.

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

- Build the four-ball trough, manual/auto shooter, AMP bank with moving collision targets and both endpoints, motorized suit with direction relay and endpoints, suit magnet, Link lock/latch, one captive ball, flippers, pops, slings, spinners, ramps/orbits, lanes, and fixed targets.
- Initialize switches 18-21, 46, and 58 active. Keep normally-closed captive switch 39 and flipper EOS switches 83/81 electrically correct.
- Bind all explicit JSON inputs and outputs, including unused channels, DIPs, service controls, GI, and DMD. Never turn synthetic or auxiliary compatibility addresses into playfield devices.
- Use the exact working VPX behavior as the runtime tie-breaker and the official manual for construction/wiring when recreating geometry and mechanisms.

## Sources

- `manual.avatar-pro-le.2010`: official 55-page Stern manual, SHA-256 `afaed95b1b3406193a234a4afa579f15bc5bb3c4cd92859def4ad7b202fab04b`; relevant scanned pages are organized in the external manual cache.
- `vpx.avatar-pro-lw-vpumod-1.12`: exact known-working `avr_200` script at revision `0c036bb61b4b4e8c778c37559f6795df8cd1521e`, SHA-256 `8fc8cb6ce0c02af97feb69f3271dce02b5531c79ead4171f614a4bc02614db29`.
- `rom.avatar-pro.avr-200`: exact localized service tables from ROM archive SHA-256 `576f70929705761a78a0272a6fb72cd17656e0feb75cccb904a4080e7e5b9bd7`; ROM bytes remain external.
- `runtime.avatar-pro.boot-start`: corrected callback-state harness evidence SHA-256 `d4d289134836b9e352b32aa8d75fc192b702d9d44580c9389fd38319137ca8e7`.
- Positions, with their pictures and checks: `reports/spatial/stern/avatar-pro-2010.md`.
