# The Avengers Pro (Stern, 2012)

Coverage: **partial - the flash lamps of outputs 18 to 21 and 26, the general illumination, and parts on the ramps, at the lock, below Hulk and the Tesseract and in the left rear corner have only observed positions; everything else is validated**

## Unresolved placements

- The flash lamps of outputs 18, 19, 21 and 26. The coil map's boxes are labels beside the parts: those of 18 and 19 stand up to a quarter of the board in front of the lamps, that of 21 stands beside Hulk and that of 26 covers the disc. Output 18 is placed under the red dome of the left ramp, 19 at one of two openings at the right edge, 21 at one of two reflectors beside the left pop bumper and 26 at the disc. Resolution path: the single coil test of a Pro at outputs 18, 19, 21 and 26, noting which lamp lights, or the wires at the sockets (violet-red is output 18, violet-orange 19, violet-green 21, black-red 26).
- The left ramp's gate, output 12, and the lock's post, output 22. The Pro manual has no assembly drawings; the gate comes from the retained table and the post from the Limited Edition's bottom view. Resolution path: a photograph of the left ramp's rear end from above with the plastics off, and one of the board's underside at the lock.
- Lamp 28. Both maps of the Pro draw its insert under the left ramp at (0.144, 0.183), the retained table has it at (0.181, 0.281), and the ramp hides it on the photographs. Resolution path: a photograph of a Pro's playfield with the left ramp off, or of its underside.
- Lamps 71, 73 and 75. They stand one above another on the upright plastic at the left rear, and only the retained table gives their point. Resolution path: a photograph from above of the left rear corner that shows the plastic with the lane slots of switches 33 and 47.
- The right orbit switch, 61. The Limited Edition's plan and a photograph of a Pro agree, but the photograph shows the lane beyond its controls, and the Pro's own maps draw the slot about 1.3 inches further to the front. Resolution path: a photograph of a Pro's right rear corner from above, with the plastics off.
- The two optos of Hulk's wheel, switches 41 and 42, and those of the Tesseract's disc, 45 and 46. The maps print one box for each pair. Resolution path: photographs of the two assemblies below the board, or the switch test while each sensor is covered by hand.
- The sensors at the ends of the two ramps, switches 43 and 48, and the three opto pairs of the lock, 49 to 51. The Pro's switch map prints labels beside them, and the photographs show them beyond their controls. Resolution path: a photograph of each from straight above that also shows lane slots or inserts on every side of it.
- The two domes of output 20 over the slingshots. The retained table and the Limited Edition's top view agree within a tenth of an inch or two, but the photograph from above shows both domes further out. Resolution path: a photograph from straight above each slingshot that shows the dome with the outlane and return-lane slots.
- The general illumination. The Pro manual neither counts nor draws its bulbs; the 27 placements follow the retained table, and the Limited Edition's plan of the same board letters 40 bulb holes. Resolution path: a photograph of a Pro's underside, or of a lit Pro with the glass and the plastics off.

## Identity and evidence precedence

This definition covers `avs_110`, `avs_140`, `avs_170`, and `avs_170c`. The coloured ROM changes only how the display looks. The working VPW table of the Pro uses `avs_170c`. Its callbacks match the Pro manual, so it decides PinMAME addresses, the initial state, ball routing and what drives what. The Pro manual decides what is fitted, the service numbers, the wiring and the differences between the editions. It has charts and location maps, but no assembly drawings. The harness run of the exact ROM confirms the 128x32 four-bit DMD, GI 0 and conventional lamps.

## Four-ball trough and launcher

The Pro has four balls at switches 18 to 21, and switch 22 is the jam beam above the last place. 18, 19 and 20 are micro switches. 21 and 22 are the two beams of a pair of opto boards. The working table starts with 21, 20, 19 and 18 made, and output 1 lifts the ball at the right end. The shooter lane is matrix switch 23; on the Limited Edition it is dedicated switch D15, public 86, which the Pro leaves unused. Output 2 drives the auto launcher. The table's baseline is a 0.6-second impulse, power 55 and a randomness of 0.5.

## Pro-specific output topology

The Pro does not have the Limited Edition's auxiliary board with eight transistors. Main output 6 resets the HULK drop targets, 12 works the left ramp gate, and 17 (Hulk's arms), 22 (the lock's post) and 23 (Hulk's magnet) each go through a step-up driver board. The pinned PinMAME root configures eight custom callback slots for the whole Avengers family, so a Pro ROM can publish transitions on public 51 to 58 although no such drivers are fitted. Do not build 51 to 58 on a Pro.

The coil chart prints connector J8 for outputs 9 to 16 with pins that outputs 1 to 8 already use. The Limited Edition's chart has the same rows, and somebody corrected the first two by hand to J9. The definition uses J9, the header of these eight drivers on the S.A.M. board.

## Targets and routes

The THOR switches 1 to 4 are fixed targets without a reset output; do not copy the Limited Edition's THOR drop bank. Switch 1 is at the front and 4 at the rear. In the ROM they answer with lamps 14 to 17, in that order; the numbers on the manual's switch map run the other way. The HULK drop targets are switches 52 to 55 from left to right with lamps 47 to 50 below them, one opto board reads all four, and output 6 resets them after the last one falls. The left orbit is switch 47, the right ramp exit 48 and the right orbit 61, where the Limited Edition uses 58. Output 7 opens the left orbit gate and output 12 raises the left ramp gate.

## Hulk, Loki, and Tesseract

Outputs 3 and 4 are two equal coils that turn Hulk in opposite directions; the chart lists no motor. Optos 41 and 42 read his wheel. Output 17, a coil too, lifts the arms. Switch 57 is the plate in front of Hulk, and output 23 energizes the magnet there; the table's magnet radius is 16. Switch 62 holds the ball in the eject hole until output 5 kicks it, in the table at angle 25 with force 20. The Loki optos 49 to 51 read 1 while the lock is empty, and output 22 drops the post that holds the balls. The Tesseract has no drive. The ball turns it, and optos 45 and 46 report the turning.

## Lamps and standard devices

All 80 matrix addresses are present; 40, 56, 59, 64, 72, 74, 76, 77, 79, and 80 are unused. The numbers differ from the Limited Edition's almost everywhere, although most inserts are at the same places, so never share the two matrices by number. GI is address 0. The three pop bumpers use switches 30 to 32 and outputs 9 to 11, left, right and bottom. The slingshots use switches 26 and 27, two leaf switches on each side, and outputs 13 and 14. The flippers use outputs 15 and 16 with dedicated buttons and normally-closed end-of-stroke contacts.

## Flash lamps

The boxes on the manual's coil map are labels beside the parts, not places. Four of them are far from any flash lamp: 18 and 19 stand at the middle of the board's sides, 21 beside Hulk and 26 on the Tesseract's disc. The photographs show one red dome on the left ramp and two reflectors beside the left pop bumper that point at Hulk. Outputs 18 and 21 are placed there.

## Recreation checklist

- Build the four-ball trough, matrix shooter lane, fixed THOR targets, resettable HULK drop targets, the three-ball Loki lock with optos that read 1 when empty, Hulk with his two turning coils, arms, magnet and eject hole, the left orbit and ramp gates, and the free-turning Tesseract.
- Do not add the Limited Edition's bridge, second resettable bank, right orbit and ramp gates, three G.I. colours, six-ball trough, or physical outputs 41 to 48.
- Take addresses from the Pro manual, not from the callback slots of the PinMAME root. Activity on public 53 and 54 during boot is no proof of coils on a Pro.
- Keep the held and pulsed drive of the Hulk coils, magnet, lock, gates and flippers, and use the script's forces as a baseline.

## Sources

- `manual.avengers-pro`: official Stern `Avengers-Pro-Manual.pdf`, SHA-256 `fdabec154947bc814d1b172fe68e91ad440780282c759f71668cfe7754f50031`; switch chart PDF page 13, coil chart 16, lamp chart 19, and the location maps on 14, 17 and 20.
- `manual.avengers-limited-edition`: the Limited Edition's manual, SHA-256 `4687ae0ed0ac249411deff3b0284d5c13d8fab154e430e95b6bd9f7bb82dca62`, for the plan and views of the board that both editions share.
- `photos.avengers-pro.pinside-gallery`: two photographs of a Pro.
- `vpx.avengers-pro.vpw-1-3-1`: known-working Pro script at vpxtable_scripts revision `0c036bb61b4b4e8c778c37559f6795df8cd1521e`, SHA-256 `85ea928246dbdf4b59a73e5237b6d248970770d3146381b06a1620c92cba21e8`.
- `vpx-table.avengers-pro-archive-45de3964`: the plain Pro table `Avengers (Pro), The (Stern 2012).vpx` for `avs_170`, SHA-256 `45de396493ddf562f06baa6950a5b3b46d7803f4aca1ed1df4ad7f45a6a4c5df`. It places only parts that no drawing or photograph shows, and each of those stays observed.
- `runtime.avengers-pro.avs-170.target-lamps`: harness run that ties the THOR and HULK targets to their lamps (`evidence/runtime/sam/avengers-pro-avs_170-target-lamps.json`).
- `runtime.avengers-pro.boot-start`: isolated exact `avs_170.zip` run, raw SHA-256 `4fa936ed6307059ef69f17100390a96ef91b9a28a65346d6ca8f45e1823122d6`; ROM archive SHA-256 `5bf37fe0f4a7a101d941de3659dd29dd9913b01f020d3202d644a86ed8802cc3` remains external.
