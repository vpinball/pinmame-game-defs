# The Avengers Limited Edition (Stern, 2012)

Coverage: **partial - the Tesseract flasher (output 26) has no placement, and parts on the ramps, at the lock, in Hulk's, the bridge's and the Tesseract's assemblies and in the bottom arch have only observed positions; everything else is validated**

## Unresolved placements

- The flash lamps of outputs 18, 21 and 26. Output 26, the Tesseract flasher, has no placement: the coil map's circle for it lies where the board has no opening. The lamps left for the three outputs are the red dome on the left upper ramp and the two reflectors beside the left pop bumper, at (0.715, 0.245) and (0.648, 0.236); the round opening at (0.796, 0.336) that no drawing labels may hold a fourth. The coil chart gives output 18 a #89 bulb and outputs 21 and 26 a #906 each, and the parts list of the red dome names a #906. Resolution path: the single coil test of a Limited Edition at outputs 18, 21 and 26, noting which lamp lights, or the wires at the sockets (violet-red is output 18, violet-green 21, black-red 26).
- The two domes of output 20 over the slingshots. The factory's top view and the photograph from above disagree by about half an inch, outward on both sides. Resolution path: a photograph from straight above that shows both domes with the outlane and return-lane slots, or the two plastics measured on their posts.
- The lock's three lamps, 45 to 47, stand on a plastic above the right ramp. One photograph shows them against the board, another from the front does not meet it. Resolution path: a second photograph from above, taken from another side, that shows the three lamps, or the plastic measured on its own.
- The Tesseract's five LEDs, lamps 57 to 61, and its two optos, switches 45 and 46. The LEDs stand in a ring below the disc, and neither the lamp map nor the matrix says which address is which. Resolution path: the single lamp test of a Limited Edition at lamps 57 to 61 with the disc off, noting each LED's place, and a picture of the disc's opto board from below.
- The two optos of Hulk's wheel, switches 41 and 42, and the two end switches of the bridge, 8 and 9. The manual draws the assemblies without naming the sensors' places. Resolution path: photographs of the two assemblies below the board, or the switch test while each sensor is covered by hand.
- The sensors at the ends of the two upper ramps, switches 43 and 48, and the two ramp gates, outputs 52 and 53. The ramps' assembly drawings show the parts without dimensions, and no photograph shows them inside its controls. Resolution path: a photograph from above of the two upper ramps' rear ends with the plastics off.
- The right orbit gate, output 57, and the lock's post, output 12. One drawing shows each, and nothing else confirms which part it is. Resolution path: a photograph of the rear right corner from above for the gate, and one of the board's underside at the lock for the post.
- The two bulbs of the bottom arch, in the general illumination. A photograph from above shows their windows beyond its controls and above the board. Resolution path: a photograph of the arch taken off, or of the board's front end with the corners of the board in view.

## Identity and evidence precedence

This definition covers `avs_120h`, `avs_140h`, `avs_170h`, and `avs_170hc`. The `h` family is the physical Limited Edition; the colored `hc` ROM does not change hardware. The known-working JP Salas LE script is ground truth for PinMAME addresses, callbacks, initial state, ball routing, and mechanism causality. The official Stern LE manual governs physical inventory, service numbers, coil specifications, wiring, assembly construction, and location maps. The isolated exact-ROM run validates the native 128x32 four-bit DMD, public GI 0, conventional lamp callback range, and runtime availability without redistributing ROM content.

## Six-ball trough and launcher

The LE has six balls on trough switches 17-22 and jam switch 23. Switches 17-21 are micro switches; 22 and 23 are the two beams of the opto boards at the exit end. Initialize all six position switches active and jam clear; output 1 ejects from the right end and the table pulses jam during transfer. The shooter lane is dedicated D15/public switch 86, not matrix 23. Output 2 auto-launches with a proven 0.6-second impulse, power 62, and 0.3 randomness.

## Two drop banks

One opto board per bank (520-5252-04) reads the four targets. The left THOR bank uses maintained drop switches 1-4, numbered from the front to the rear, and main output 6 resets it. The center HULK bank uses switches 52-55, from left to right, and the LE auxiliary board: PinMAME public output 51 is physical driver 41. Do not reuse the Pro mapping, where main output 6 resets only the center HULK bank and THOR is passive.

## Hulk assembly

Two coils turn the Hulk, not a motor: output 3 counterclockwise, output 4 clockwise. Both are 23-800 coils side by side below the playfield, each linked to one arm of the pivot under the figure, with a spring on each plunger. Optos 41/42 read a wheel on the pivot. Public auxiliary 56, physical driver 46, is the coil upright in the figure that lifts both arms on one shaft; a spring lowers them. The proven animation spans roughly 130-200 degrees. Switch 57 detects a ball on the platter and public auxiliary 54/physical 44 energizes the radius-16 magnet without forcing the ball to center. Switch 62 holds a ball at the Hulk eject until main output 5 kicks it at the proven angle 25 and force 16. Switch 63 is the separate Hulk standup target.

## Loki lock

The three lock optos 49-51 are active-low: initialize them high when empty and drive them low as balls occupy bottom, middle, and top positions. Main output 12 drops the retaining post and releases the visible three-ball lock. Preserve the lock as physical ball storage; it is not a simulated bookkeeping-only lock.

## Bridge, gates, and Tesseract

The bridge uses motor output 22, direction/state relay 23, down switch 8, and up switch 9. The proven table treats relay 23 active as down and inactive as up; add limit cutoff at both sensors. Main output 7 opens the left orbit, public auxiliary 57/physical 47 opens the right orbit, and public auxiliary 52/53 (physical 42/43) move the diverters of the right/left upper ramps. Both ramp exits, switches 48 and 43, are opto pairs on the ramps' floors. The Tesseract is an inertial playfield spinner, not a ROM-driven motor: the ball imparts angular velocity, optos 45/46 pulse at opposed positions, and drag gradually stops it.

## Lighting and standard devices

The conventional 1-80 lamp matrix is fully enumerated, including unused 13, 69-71, and 79. GI is public address 0. The LE additionally uses three physical color relays: main 17 is blue, auxiliary 55/physical 45 is green, and auxiliary 58/physical 48 is red. These switch the 112-5033 RGB GI LED rails shown on the manual location map and must remain distinct even if a renderer also offers combined brightness. Three pops are switches 30-32/outputs 9-11, slings are 26/27 and 13/14, and lower flippers are outputs 15/16 with dedicated buttons and normally-closed EOS contacts.

The flash lamps of outputs 18, 21 and 26 are not fully told apart. The red dome on the left upper ramp is taken for output 18, the left-side flasher, and one of the two reflector lamps beside the left pop bumper for output 21, the Hulk flasher. The Tesseract flasher, output 26, has no placement: the coil map prints its circle where the board has no opening.

The back panel carries six domes, outputs 27-32 from left to right in blue, purple, green, red, clear and yellow, and six white LEDs of the general illumination.

## Spatial evidence

Coordinates use normalized playfield space: x=0 is left and x=1 is right; y=0 is rear/backglass and y=1 is the apron. No table of the Limited Edition with its own geometry is known. The only candidate at hand, `Avengers (Stern 2012)-WIP HD neo Hulk rascalV2.vpx`, runs the Pro ROM `avs_170` and draws the Pro, so no coordinate comes from it.

The frame is the manual's drawing of every hole of the board, the general illumination map on PDF page 117, squared by the four corners of the board. The lamp map, the switch map, the coil map, the top and bottom views and four photographs of Limited Editions are fitted to it through holes that both show. A position is measured on one picture and checked on another. The audit in `reports/spatial/stern/avengers-limited-edition-2012.md` lists every position, its checks and the open ones.

The Limited Edition's right orbit switch is 58. The switch map prints the Pro's number, 61, at the right orbit, but the switch matrix, the known-working script and the ROM's own switch test all give 58; the Pro ROM prints RIGHT ORBIT for 61 and NOT USED for 58. Switch 61 is unused on the Limited Edition.

The record stays partial because some placements are only observed and output 26 has none. The audit gives the resolution path of each.

## Recreation checklist

- Build the six-ball trough, dedicated-switch shooter lane, two resettable four-target banks, three-ball active-low Loki lock, motorized sensed bridge, full Hulk turning/arms/magnet/eject assembly, four controlled gates, and passive inertial Tesseract.
- Bind the auxiliary board by public PinMAME addresses 51-58 while retaining physical diagnostic numbers 41-48 for service UI and wiring.
- Preserve sustained/PWM behavior for motors, magnet, relay, and flipper drives; do not turn every output into a fixed pulse.
- Implement every explicit unused switch and lamp address so omissions are distinguishable from unknown data.
- Use the script force, angle, timing, and rotation values as proven authoring baselines, then align geometry to the manual assembly drawings without changing controller causality.

## Sources

- `manual.avengers-limited-edition`: official Stern `Avengers-LE-Manual-compressed.pdf`, SHA-256 `4687ae0ed0ac249411deff3b0284d5c13d8fab154e430e95b6bd9f7bb82dca62`; I/O charts on PDF pages 63-69, auxiliary board on 108, RGB GI map on 117, assembly drawings throughout, and the views of the playfield from above and below on 49 and 51.
- `photos.avengers-le.pinside-gallery` and `photos.avengers-le.pinside-forum`: four photographs of Limited Editions, retained under the working root's `review-artifacts/stern/avengers-limited-edition-2012/register/` with their hashes in its `manifest.json`.
- `vpx.avengers-le.jp-salas-v600`: known-working JP Salas LE script at vpxtable_scripts revision `0c036bb61b4b4e8c778c37559f6795df8cd1521e`, SHA-256 `c6da231a360a0f062fa5b434d08faca3c1b7b6a5436cc51b5b54dac924e1a3b4`.
- `runtime.avengers-le.boot-start`: isolated exact `avs_170h.zip` run, raw SHA-256 `3fdb8e048c0c8ff130163333e508953b6ec3bfb0670931af9cbddc957c011bd3`; ROM archive SHA-256 `a5ea0eafcc45671ce66b29336c81f875f49515235034520f53e3042dfdefc74d` remains external.
- `runtime.avengers-le.avs-170h.switch-test` and `runtime.avengers-pro.avs-170.switch-test`: hash-pinned switch-test runs of the LE and Pro ROMs on the pinned-revision library (`evidence/runtime/sam/avengers-limited-edition-avs_170h-switch-test-58-61.json` and `avengers-pro-avs_170-switch-test-58-61.json`), retained under the working root's `review-artifacts/avengers-limited-edition-2012/harness/switch-test/`.
