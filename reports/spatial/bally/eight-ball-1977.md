# Eight Ball (Bally 1977) spatial audit

Coverage: **author_ready**. Author ready: every playfield device has a validated placement, from the photo register or from a table object that the manual's Figure V confirms, and no authoring question is open.

The coordinate source is the retained `Eight Ball  new plastics (Bally 1977).vpx` (32assassin, version 1.0) at SHA-256 `1a457d863c4d1950f3b4b7701062150a121d0235f9baaf80c5a95535afa6f8fe`, bounds `left=0 top=0 right=952 bottom=1974`, so table coordinates are x/952 and y/1974 rounded to six places; measured ones carry three. It was extracted with vpxtool into `extracted-vpxtool` (751 files, 25,925,175 bytes), whose `manifest.json` has the canonical digest `d89011d75a450e48dd2f87121fc67c9206f8adf0b024b01f441cc017d95683ed`.

Placements by status: 105 validated. Cabinet, back box, option-switch, virtual and unused devices carry controlled `not_applicable` records (34 cabinet_or_service, 32 dip_switch, 34 unused, 2 virtual).

## Evidence decisions

- Switch placements are the objects the table's script binds. The three contacts of switch 1 have one placement each. Coil placements are the parts the coils drive: the outhole kicker on the Drain kicker (the scripts serve the ball from BallRelease instead), the bumper coils on their bumpers, the slingshot coils on their slingshot walls and the flipper coils on the flipper pivots. The slingshot switches and the side return kicker are measured instead.
- Both are checked against the manual's Figure V with `tools/drawing_callouts.py`: 26 of 26 checked placements land within 0.07 normalized of their own callout under both the control fit (three bumper rings and two flipper pivots) and the leave-one-out callout fit. Figure V prints switch numbers in circles and solenoid self-test numbers in squares, so the two were read by separate readers and are checked as two pages of one render.
- Figure V numbers no flipper. The flipper pivots are controls of the solenoid page, and each flipper coil is validated by its own leave-one-out offset (0.023 left, 0.018 right).
- The two scripts name the bumpers differently: the known-working script's Bumper1 pulses 38, the retained table's Bumper1 pulses 40. Positions come from the retained table, whose own binding puts 40 on the left, 39 on the right and 38 at the bottom, as Figure V does.

## Positions measured on photographs

The table draws its lamps as inserts without bulbs, and neither the manual nor the table separates a slingshot's two contacts. Neither names the general illumination sockets, though the table draws most of them. All were read on photographs of the bare playfield, from below and from above, by independent readers who saw no table or definition data. Below, every lamp has its own opening through the wood; above, its insert carries the printed number or value that names it. The table's lights check both. Both photographs are fitted to the table's lane switches and bumpers and to the four corners of the board, so every measured point lies inside its controls. Three photographs of a stripped playfield, with the sockets and switches still fitted, show what stands in each hole, and a photograph of an assembled machine with its plastics off and its bulbs lit, fitted to 36 printed inserts and the four rear holes, shows the four rear bulbs in place.

| Page | Photograph | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `pinside-underside-20` | Pinside gallery photo M156_20191227_152418512: a bare Eight Ball playfield from below, rear at the top, so left and right are mirrored | 15 | 0.0038 | 0.0104 |
| `pinside-top-23` | Pinside gallery photo M156_20191227_152345363: a bare Eight Ball playfield from above, printed CA-1128-153 | 15 | 0.0026 | 0.0033 |
| `pinside-fitted-7949` | Pinside topic Bally Eight Ball Restoration, post 8949113, photo IMG_7949: the rear of a playfield from above with the plastics, posts and most bulbs off and the lamp sockets and switches still fitted | 23 | 0.0025 | 0.003 |
| `pinside-fitted-7948` | Pinside topic Bally Eight Ball Restoration, post 8949113, photo IMG_7948: the middle of a playfield from above with the plastics, posts and most bulbs off and the lamp sockets and switches still fitted | 18 | 0.0024 | 0.0027 |
| `pinside-fitted-7947` | Pinside topic Bally Eight Ball Restoration, post 8949113, photo IMG_7947: the front of a playfield from above with the plastics, posts and most bulbs off and the lamp sockets and switches still fitted | 22 | 0.0024 | 0.0048 |
| `ipdb-lit-9` | IPDB 760 image 17717, "Illuminated Stripped Playfield": an assembled machine from the player's left, its plastics off and its bulbs lit | 40 | 0.0032 | 0.0037 |

76 positions come from this register: 47 lamp openings, 22 general illumination sockets, both contacts of each slingshot, the side return kicker and, as a check on the table's pivots, the two flipper shafts. The largest offset of any check is 0.0191 against a limit of 0.035 normalized; generation fails beyond it. Every measurement and every photographed check lies inside the convex hull of its page's controls, or no farther out than the page's largest residual. 12 sockets are also seen on a stripped-playfield photograph beyond that photograph's controls; those sightings show what the hole holds and check no coordinate.

- General illumination: the stripped playfield shows a lamp socket in 22 holes and switch blades in the others of that size. The socket in the rear end of the 8-ball target's slot is not in the table, and the table's four rear corner bulbs stand 0.03 to 0.06 from the holes, so neither checks those; the lit machine's bulbs stand within 0.0022 of the four rear placements. In the large hole at the rear right corner the stripped playfield's empty socket leans about 0.015 to the right. The hole at (0.222, 0.453) holds no socket: a wired underside shows it empty, and on the stripped playfield a loose bulb lies in it. The three thumper bumpers hold one socket each, placed at their centres.
- Photographs of two wired undersides show what hangs over the openings: lamp sockets over the insert openings, two leaf-switch stacks over the inner holes of each slingshot, general illumination sockets in the outer ones, and the credit lamp's socket in the round hole at the front left.
- The side return kicker is placed at the slot it is bolted over, as a photograph of the front left corner with the apron off shows. Its plunger meets the ball about 0.06 farther up the lane, where the table's KickBack object ends its stroke.
- As a further check that decides nothing, the lamp positions were compared with the inserts on two other views. On Figure V 46 of 47 agree, the worst 0.025 away; on a photograph of another bare playfield (IPDB image 39) 46 of 46 agree, the worst 0.015 away. The one that disagrees with Figure V is the credit indicator (59). Its socket hole is measured on both bare photographs, but the drawing's circle stands about 0.1 to its left, and a coarse fit of an assembled playfield (IPDB image 34, leave-one-out up to 0.045) puts the window in the apron about 0.06 to its right. The placement is the socket; what Figure V's circle marks stays open.

## Objects not used

The table excerpt `evidence/excerpts/bally.eight-ball.1977/vpx-table.md` lists them: the BallRelease kicker, the gates, the general illumination lights, which check the sockets and place none, the display lights, and light L11, which the table puts under the rollover button for the back box SHOOT AGAIN lamp.
