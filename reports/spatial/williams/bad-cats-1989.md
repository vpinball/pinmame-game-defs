# Bad Cats spatial audit

Coverage is partial. Positions use x=0 at left and y=0 at the rear. The JSON report lists every position with its checks.

VPX `Bad Cats (Williams, 1989).vpx` SHA-256 `c8a84d685da8f96f3ee5cebcfc8e687e82b6eef7cf75965721c4fea9e9568df5`.
Embedded script SHA-256 `438d33220db843a3cbe5d55b46037a7a45581ac42a8ccc18d7cf68517eae56e6`.
Factory operations manual SHA-256 `79306ef2f40e5c67c6e8ea3693562525934a348fd0659858a8e1ef9bdd921274`.
vpxtool git:v0.33.3 extracted 2113 files and 100952057 bytes.
Full manifest SHA-256 `7d50fa597a283882390ade80c8ffd3af56eeb967c256ccf9a63b1a9db3e553ac`. The manifest uses case-sensitive relative POSIX paths, file sizes and SHA-256, serialized as compact sorted-key JSON plus a final LF.

VPX bounds are (0, 0) to (952, 2042). The normalization subtracts the left/top bounds and divides by width/height, rounded to six places.

The second local BadCats v1.0 build has the same authors and shared geometry. It was used to check omissions and carries no independent validation weight.
The wheel object rotates about its stored XY. Its extracted mesh has symmetric local XY bounds from -0.5 to 0.5 and no XY translation. The three wheel coordinates are shared assembly projections.
The switch and lamp drawings on PDF 45 and 46 name the positions but are too distorted to confirm them. The photographs of three restored machines do that, as described below.
IPDB 51895 and 51896 show the dome and rear-display placement. IPDB 32753 shows the two backbox figures. Pinside 4086234 corroborates the backbox display and includes aftermarket lighting.
Both lower flipper pivots are visible on the VPX playfield. Their separate cabinet-wired coil assemblies have no hardware solenoid binding in PinMAME. The synthetic button mirrors have no separate physical emitter.
Each mixed flasher circuit has one bulb on the playfield and one in the backbox. The placements are the playfield bulbs.

## Method

The frame is the flat picture of the bare playfield that the retained table lays over its whole playfield, so a pixel divided by the picture's size is a table coordinate. Every photograph is fitted to it by a homography through holes, windows and slots visible in both. A part is measured on one page and has to come out within 0.02 on every other page that shows it, with the controls nearer than 0.02 left out of the fit. A placement is `validated` when a page whose controls surround it confirms it, or when photographs of two boards agree beyond their controls and predict held-out controls at twice that distance. A table object supplies the coordinate when the register confirms it. Where one photograph puts the part more than 0.02 from the object, the place read on the playfield picture is recorded, which the same photograph has to confirm. Machine III's underside photographs show a replacement playfield with the factory's harness, sockets and switches; machine IV and both bare boards are original.

Every picture was read on its own, without knowledge of the other readings, of a parts list or of the places expected. A reading got one picture cut into overlapping enlarged tiles with the picture's own pixel scale along the edges, and a list of the kinds of part to look for. The playfield picture, the two bare boards and the four undersides of machines III and IV were read this way, the rear panel in a reading of its own. A last reading got 79 small crops of the four undersides, mixed and without the names of the parts, for places where the first readings disagreed or found nothing.

The readings were matched by place only: a part counts as seen on a photograph when the reading lies within the limit of its place on the playfield picture. Holes, windows and slots found on the playfield picture and on a photograph serve as controls, and the evaluation leaves out every control nearer than 0.02 to the place it checks. The factory's location drawings were read as well and are not used: fitted to the playfield picture they put the wheel's inserts up to 0.04 from their places.

103 of the 117 placements measured on photographs are `validated`.

| Page | Picture | Board | Controls | Largest residual | Largest leave-one-out |
| --- | --- | --- | ---: | ---: | ---: |
| `scan` | flat picture of the bare playfield that the retained table lays over its whole playfield | - | frame | - | - |
| `under3a` | post 5925689: machine III's harness, sockets and lamp boards on the replacement playfield, before the flippers and target banks | machine-3-replacement | 15 | 0.0058 | 0.0104 |
| `under3` | post 5940399: the finished underside of machine III on its replacement playfield, general illumination lit | machine-3-replacement | 14 | 0.0036 | 0.0051 |
| `under4` | post 7085125: the finished underside of machine IV on its original playfield | machine-4-original | 13 | 0.0049 | 0.0062 |
| `under4b` | post 7055054: the underside of machine IV on its original playfield with banks, wheel and jets off | machine-4-original | 20 | 0.0107 | 0.0135 |
| `bare3` | post 5908863, picture 4: the bare underside of machine III's original playfield, taken after all parts came off | machine-3-original | 79 | 0.0066 | 0.007 |
| `bare2` | post 5294085, picture 13: the bare underside of machine II's original playfield | machine-2-original | 63 | 0.0051 | 0.0057 |

## Measured placements

| Placement | x | y | Status | What the place is |
| --- | ---: | ---: | --- | --- |
| `lamp.meow-again.placement-1` | 0.453874 | 0.856032 | validated | the insert; its bulb stands below it |
| `lamp.2x.placement-1` | 0.3327 | 0.774603 | validated | the insert; its bulb stands below it |
| `lamp.3x.placement-1` | 0.381149 | 0.774269 | validated | the insert; its bulb stands below it |
| `lamp.4x.placement-1` | 0.428715 | 0.808812 | validated | the insert; its bulb stands below it |
| `lamp.5x.placement-1` | 0.478499 | 0.809017 | validated | the insert; its bulb stands below it |
| `lamp.6x.placement-1` | 0.52429 | 0.774694 | validated | the insert; its bulb stands below it |
| `lamp.7x.placement-1` | 0.572351 | 0.773883 | validated | the insert; its bulb stands below it |
| `lamp.collect-fish.placement-1` | 0.166798 | 0.158341 | validated | the insert; its bulb stands below it |
| `lamp.t-playfield.placement-1` | 0.637 | 0.165 | validated | the insert; its bulb stands below it |
| `lamp.o-playfield.placement-1` | 0.726515 | 0.201499 | validated | the insert; its bulb stands below it |
| `lamp.y-playfield.placement-1` | 0.816951 | 0.169876 | validated | the insert; its bulb stands below it |
| `lamp.30k-cntr-ramp.placement-1` | 0.569025 | 0.334953 | validated | the insert; its bulb stands below it |
| `lamp.50k-cntr-ramp.placement-1` | 0.519756 | 0.334892 | validated | the insert; its bulb stands below it |
| `lamp.100k-cntr-ramp.placement-1` | 0.52017 | 0.311932 | validated | the insert; its bulb stands below it |
| `lamp.ex-ball-cntr-ramp.placement-1` | 0.569846 | 0.312067 | validated | the insert; its bulb stands below it |
| `lamp.5-000-jet-bumpers.placement-1` | 0.676005 | 0.298205 | validated | the insert; its bulb stands below it |
| `lamp.left-return-lane.placement-1` | 0.20407 | 0.782892 | validated | the insert; its bulb stands below it |
| `lamp.special-left-outlane.placement-1` | 0.056677 | 0.665111 | validated | the insert; its bulb stands below it |
| `lamp.special-right-outlane.placement-1` | 0.84754 | 0.667044 | validated | the insert; its bulb stands below it |
| `lamp.right-return-lane.placement-1` | 0.698676 | 0.784609 | validated | the insert; its bulb stands below it |
| `lamp.bad-cats-letter-1-b.placement-1` | 0.388292 | 0.687419 | validated | the insert; its bulb stands below it |
| `lamp.bad-cats-letter-2-a.placement-1` | 0.453663 | 0.686437 | validated | the insert; its bulb stands below it |
| `lamp.bad-cats-letter-3-d.placement-1` | 0.518775 | 0.687846 | validated | the insert; its bulb stands below it |
| `lamp.bad-cats-letter-4-c.placement-1` | 0.357021 | 0.722141 | validated | the insert; its bulb stands below it |
| `lamp.bad-cats-letter-5-a.placement-1` | 0.420073 | 0.71776 | validated | the insert; its bulb stands below it |
| `lamp.bad-cats-letter-6-t.placement-1` | 0.486658 | 0.71784 | validated | the insert; its bulb stands below it |
| `lamp.bad-cats-letter-7-s.placement-1` | 0.550362 | 0.72259 | validated | the insert; its bulb stands below it |
| `lamp.collect-10x-fish.placement-1` | 0.257 | 0.288 | validated | the insert; its bulb stands below it |
| `lamp.seafood-wheel-1.placement-1` | 0.541554 | 0.421324 | validated | the insert; its bulb stands below it |
| `lamp.seafood-wheel-2.placement-1` | 0.654888 | 0.477525 | validated | the insert; its bulb stands below it |
| `lamp.seafood-wheel-3.placement-1` | 0.65 | 0.551 | validated | the insert; its bulb stands below it |
| `lamp.seafood-wheel-4.placement-1` | 0.529777 | 0.607957 | validated | the insert; its bulb stands below it |
| `lamp.seafood-wheel-5.placement-1` | 0.365697 | 0.606523 | validated | the insert; its bulb stands below it |
| `lamp.seafood-wheel-6.placement-1` | 0.250763 | 0.550136 | validated | the insert; its bulb stands below it |
| `lamp.seafood-wheel-7.placement-1` | 0.256 | 0.469 | validated | the insert; its bulb stands below it |
| `lamp.seafood-wheel-8.placement-1` | 0.375659 | 0.419541 | validated | the insert; its bulb stands below it |
| `lamp.25k-fishbone.placement-1` | 0.362403 | 0.324575 | validated | the insert; its bulb stands below it |
| `lamp.50k-fishbone.placement-1` | 0.349426 | 0.294567 | validated | the insert; its bulb stands below it |
| `lamp.75k-fishbone.placement-1` | 0.337329 | 0.266837 | validated | the insert; its bulb stands below it |
| `lamp.100k-fishbone.placement-1` | 0.324839 | 0.238625 | validated | the insert; its bulb stands below it |
| `lamp.500k-fishbone.placement-1` | 0.309189 | 0.200221 | validated | the insert; its bulb stands below it |
| `lamp.spin-seafood-wheel.placement-1` | 0.779 | 0.509 | validated | the insert; its bulb stands below it |
| `switch.t-rollover.placement-1` | 0.638423 | 0.125764 | validated | the slot of the rollover's wire |
| `switch.o-rollover.placement-1` | 0.727445 | 0.126658 | validated | the slot of the rollover's wire |
| `switch.y-rollover.placement-1` | 0.815892 | 0.126712 | validated | the slot of the rollover's wire |
| `switch.left-return-lane.placement-1` | 0.132093 | 0.719735 | validated | the slot of the rollover's wire |
| `switch.right-return-lane.placement-1` | 0.773 | 0.723 | validated | the slot of the rollover's wire |
| `switch.left-outlane.placement-1` | 0.057803 | 0.722657 | validated | the slot of the rollover's wire |
| `switch.right-outlane.placement-1` | 0.848 | 0.723 | validated | the slot of the rollover's wire |
| `switch.ball-shooter-lane.placement-1` | 0.940683 | 0.882185 | validated | the slot of the shooter lane's switch wire |
| `switch.playfield-tilt.placement-1` | 0.109 | 0.897 | validated | the tilt contact on the underside |
| `switch.outhole.placement-1` | 0.567 | 0.944 | validated | the middle of the opening in which the outhole's switch and kicker sit |
| `device.outhole-kicker.placement-1` | 0.567 | 0.944 | validated | the middle of the opening in which the outhole's switch and kicker sit |
| `switch.enter-center-ramp.placement-1` | 0.507 | 0.242 | validated | the microswitch on the underside; its actuator comes up at the ramp's entrance, to the right of it |
| `switch.enter-tiger-ramp.placement-1` | 0.09 | 0.377 | validated | the microswitch on the underside; the gate that works it hangs in the ramp's entrance, in front and to the right of it |
| `switch.in-line-fish-target.placement-1` | 0.256 | 0.067 | validated | the cut-out in which the opto board of the linear target stands |
| `switch.doghouse-kickbig.placement-1` | 0.843191 | 0.41632 | validated | the ball's place in the Doghouse pocket |
| `device.doghouse-kickbig.placement-1` | 0.843191 | 0.41632 | validated | the Doghouse pocket from which the arm kicks the ball |
| `switch.fish-collect-eject-hole.placement-1` | 0.08615 | 0.219803 | validated | the ball's place in the garbage-can hole |
| `device.garbage-can-eject.placement-1` | 0.08615 | 0.219803 | validated | the garbage-can hole from which the arm kicks the ball |
| `switch.rubber-1.placement-1` | 0.549125 | 0.155118 | validated | the drilled hole that lets the leaf switch below the board reach the rubber |
| `switch.rubber-2.placement-1` | 0.466 | 0.319 | validated | the drilled hole that lets the leaf switch below the board reach the rubber |
| `switch.rubber-3.placement-1` | 0.19 | 0.326 | validated | the drilled hole that lets the leaf switch below the board reach the rubber |
| `switch.seafood-wheel-home.placement-1` | 0.450514 | 0.510012 | validated | the wheel's axis; the opto sits beside the shaft on the motor control board |
| `device.seafood-wheel-winding-2.placement-1` | 0.450514 | 0.510012 | validated | the wheel's axis, which the stepper turns |
| `device.seafood-wheel-winding-1.placement-1` | 0.450514 | 0.510012 | validated | the wheel's axis, which the stepper turns |
| `switch.left-jet-bumper.placement-1` | 0.62933 | 0.233122 | validated | the centre of the jet bumper |
| `switch.right-jet-bumper.placement-1` | 0.832319 | 0.228766 | validated | the centre of the jet bumper |
| `switch.lower-jet-bumper.placement-1` | 0.768695 | 0.322176 | validated | the centre of the jet bumper |
| `device.left-jet-bumper.placement-1` | 0.62933 | 0.233122 | validated | the centre of the jet bumper |
| `device.right-jet-bumper.placement-1` | 0.832319 | 0.228766 | validated | the centre of the jet bumper |
| `device.lower-jet-bumper.placement-1` | 0.768695 | 0.322176 | validated | the centre of the jet bumper |
| `switch.left-slingshot.placement-1` | 0.21 | 0.695 | validated | the two drilled holes through which the slingshot's paired leaf switches reach the rubber, the rear one first; both contacts close this one address |
| `switch.left-slingshot.placement-2` | 0.239 | 0.739 | validated | the two drilled holes through which the slingshot's paired leaf switches reach the rubber, the rear one first; both contacts close this one address |
| `switch.right-slingshot.placement-1` | 0.697 | 0.694 | validated | the two drilled holes through which the slingshot's paired leaf switches reach the rubber, the rear one first; both contacts close this one address |
| `switch.right-slingshot.placement-2` | 0.668 | 0.739 | validated | the two drilled holes through which the slingshot's paired leaf switches reach the rubber, the rear one first; both contacts close this one address |
| `device.left-slingshot.placement-1` | 0.217 | 0.717 | validated | the slot of the slingshot's kick arm |
| `device.right-slingshot.placement-1` | 0.69 | 0.718 | validated | the slot of the slingshot's kick arm |
| `device.milk-bottle-bank-reset.placement-1` | 0.708 | 0.436 | validated | the middle of the bank's slot; the reset coil lifts the three targets from below |
| `device.bird-cage-bank-reset.placement-1` | 0.109 | 0.499 | validated | the middle of the bank's slot; the reset coil lifts the five targets from below |
| `device.fish-and-trash-flashers.placement-1` | 0.278 | 0.139 | validated | the insert of the playfield bulb; the second bulb of the circuit is in the backbox |
| `device.playfield-general-illumination-relay.placement-1` | 0.185 | 0.058 | validated | a socket behind a drilled hole |
| `device.playfield-general-illumination-relay.placement-2` | 0.402 | 0.069 | observed | a socket behind a drilled hole |
| `device.playfield-general-illumination-relay.placement-3` | 0.32 | 0.088 | validated | a socket behind a drilled hole |
| `device.playfield-general-illumination-relay.placement-4` | 0.197 | 0.118 | validated | a socket behind a drilled hole |
| `device.playfield-general-illumination-relay.placement-5` | 0.341 | 0.13 | validated | a socket behind a drilled hole |
| `device.playfield-general-illumination-relay.placement-6` | 0.514 | 0.117 | validated | a socket behind a drilled hole |
| `device.playfield-general-illumination-relay.placement-7` | 0.595 | 0.126 | validated | a socket behind a drilled hole |
| `device.playfield-general-illumination-relay.placement-8` | 0.682 | 0.127 | validated | a socket behind a drilled hole |
| `device.playfield-general-illumination-relay.placement-9` | 0.771 | 0.127 | validated | a socket behind a drilled hole |
| `device.playfield-general-illumination-relay.placement-10` | 0.861 | 0.126 | validated | a socket behind a drilled hole |
| `device.playfield-general-illumination-relay.placement-11` | 0.105 | 0.254 | validated | a socket behind a drilled hole |
| `device.playfield-general-illumination-relay.placement-12` | 0.136 | 0.29 | validated | a socket behind a drilled hole |
| `device.playfield-general-illumination-relay.placement-13` | 0.855 | 0.29 | validated | a socket behind a drilled hole |
| `device.playfield-general-illumination-relay.placement-14` | 0.05 | 0.358 | validated | a socket behind a drilled hole |
| `device.playfield-general-illumination-relay.placement-15` | 0.059 | 0.486 | validated | a socket behind a drilled hole |
| `device.playfield-general-illumination-relay.placement-16` | 0.059 | 0.52 | validated | a socket behind a drilled hole |
| `device.playfield-general-illumination-relay.placement-17` | 0.059 | 0.549 | validated | a socket behind a drilled hole |
| `device.playfield-general-illumination-relay.placement-18` | 0.073 | 0.601 | validated | a socket behind a drilled hole |
| `device.playfield-general-illumination-relay.placement-19` | 0.749 | 0.408 | observed | a socket behind a drilled hole |
| `device.playfield-general-illumination-relay.placement-20` | 0.749 | 0.434 | observed | a socket behind a drilled hole |
| `device.playfield-general-illumination-relay.placement-21` | 0.184 | 0.688 | validated | a socket behind a drilled hole |
| `device.playfield-general-illumination-relay.placement-22` | 0.213 | 0.75 | validated | a socket behind a drilled hole |
| `device.playfield-general-illumination-relay.placement-23` | 0.722 | 0.688 | observed | a socket behind a drilled hole |
| `device.playfield-general-illumination-relay.placement-24` | 0.695 | 0.75 | validated | a socket behind a drilled hole |
| `device.playfield-general-illumination-relay.placement-25` | 0.153 | 0.792 | validated | a socket behind a drilled hole |
| `device.playfield-general-illumination-relay.placement-26` | 0.749 | 0.792 | validated | a socket behind a drilled hole |
| `device.playfield-general-illumination-relay.placement-27` | 0.832319 | 0.228766 | observed | the bulb below the jet bumper's cap |
| `device.playfield-general-illumination-relay.placement-28` | 0.768695 | 0.322176 | observed | the bulb below the jet bumper's cap |
| `lamp.50k-tiger-ramp.placement-1` | 0.098 | 0.0 | observed | on the upright panel at the board's rear edge; x runs along the panel, and machines III and IV put it at 0.0969 and 0.0998, 0.0029 apart |
| `lamp.100k-tiger-ramp.placement-1` | 0.162 | 0.0 | observed | on the upright panel at the board's rear edge; x runs along the panel, and machines III and IV put it at 0.1605 and 0.1631, 0.0026 apart |
| `lamp.200k-tiger-ramp.placement-1` | 0.224 | 0.0 | observed | on the upright panel at the board's rear edge; x runs along the panel, and machines III and IV put it at 0.2238 and 0.2249, 0.0011 apart |
| `lamp.unlimited-million-tiger-ramp.placement-1` | 0.288 | 0.0 | observed | on the upright panel at the board's rear edge; x runs along the panel, and machines III and IV put it at 0.2873 and 0.2895, 0.0022 apart |
| `lamp.20-000-000-tiger-ramp.placement-1` | 0.353 | 0.0 | observed | on the upright panel at the board's rear edge; x runs along the panel, and machines III and IV put it at 0.351 and 0.3554, 0.0044 apart |
| `lamp.t-rear-playfield-panel.placement-1` | 0.645 | 0.0 | observed | on the upright panel at the board's rear edge; x runs along the panel, and machines III and IV put it at 0.6495 and 0.6401, 0.0094 apart |
| `lamp.o-rear-playfield-panel.placement-1` | 0.736 | 0.0 | observed | on the upright panel at the board's rear edge; x runs along the panel, and machines III and IV put it at 0.7406 and 0.7311, 0.0095 apart |
| `lamp.y-rear-playfield-panel.placement-1` | 0.827 | 0.0 | observed | on the upright panel at the board's rear edge; x runs along the panel, and machines III and IV put it at 0.8304 and 0.8233, 0.0071 apart |

## Table objects that a photograph refuses

- l14: the table object lies 0.0221 from under4's read of it. Recorded: the place on the playfield picture, 0.637, 0.165.
- l40: the table object lies 0.0256 from under4b's read of it. Recorded: the place on the playfield picture, 0.257, 0.288.
- l43: the table object lies 0.0202 from under4b's read of it. Recorded: the place on the playfield picture, 0.65, 0.551.
- l47: the table object lies 0.0227 from under4b's read of it. Recorded: the place on the playfield picture, 0.256, 0.469.
- sw31: the table object lies 0.0216 from under4b's read of it. Recorded: the place on the playfield picture, 0.773, 0.723.
- sw36: the table object lies 0.0217 from under4b's read of it. Recorded: the place on the playfield picture, 0.848, 0.723.

## Placements beyond the controls

For the outhole the two wired undersides were tried first and failed: one held-out control came out 0.0214 from its place. The mouth of the trough on the two bare boards passes, and both undersides agree with it.

- `switch.left-outlane.placement-1`: extrapolated from photographs of two boards that agree within 0.0005 (bare3: 0.0366 beyond its controls, 6 controls held out over 0.0812, worst error 0.004; bare2: 0.037 beyond its controls, 6 controls held out over 0.0812, worst error 0.0029).
- `switch.ball-shooter-lane.placement-1`: extrapolated from photographs of two boards that agree within 0.0014 (bare3: 0.1846 beyond its controls, 30 controls held out over 0.4128, worst error 0.0061; bare2: 0.184 beyond its controls, 30 controls held out over 0.4225, worst error 0.0081).
- `switch.playfield-tilt.placement-1`: extrapolated from photographs of two boards that agree within 0.0063 (under3: 0.1344 beyond its controls, 3 controls held out over 0.4169, worst error 0.0111; under4: 0.1344 beyond its controls, 3 controls held out over 0.4857, worst error 0.0195).
- `switch.outhole.placement-1`: extrapolated from photographs of two boards that agree within 0.0029 (bare3: 0.0865 beyond its controls, 2 controls held out over 0.18, worst error 0.005; bare2: 0.0865 beyond its controls, 2 controls held out over 0.18, worst error 0.0041).
- `device.outhole-kicker.placement-1`: extrapolated from photographs of two boards that agree within 0.0029 (bare3: 0.0865 beyond its controls, 2 controls held out over 0.18, worst error 0.005; bare2: 0.0865 beyond its controls, 2 controls held out over 0.18, worst error 0.0041).
- `device.playfield-general-illumination-relay.placement-1`: extrapolated from photographs of two boards that agree within 0.0072 (bare3: 0.0087 beyond its controls, 2 controls held out over 0.1167, worst error 0.004; under4: 0.0141 beyond its controls, 2 controls held out over 0.2135, worst error 0.0045).

## Rear panel

The place along the panel at the board's rear edge, from the panel's four corners on each photograph.

| Lamp | Machine III | Machine IV | Apart |
| ---: | ---: | ---: | ---: |
| 9 | 0.0969 | 0.0998 | 0.0029 |
| 10 | 0.1605 | 0.1631 | 0.0026 |
| 11 | 0.2238 | 0.2249 | 0.0011 |
| 12 | 0.2873 | 0.2895 | 0.0022 |
| 13 | 0.351 | 0.3554 | 0.0044 |
| 17 | 0.6495 | 0.6401 | 0.0094 |
| 18 | 0.7406 | 0.7311 | 0.0095 |
| 19 | 0.8304 | 0.8233 | 0.0071 |

## Unresolved

- `device.playfield-general-illumination-relay.placement-2`: one photograph of machine IV shows a socket here, while machine III's shows the hole open before the last parts went in and mostly hidden afterwards. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `device.playfield-general-illumination-relay.placement-19`: only the photographs of machine III show the socket in its hole; the target bank covers it on machine IV. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `device.playfield-general-illumination-relay.placement-20`: only the photographs of machine III show the socket in its hole; the target bank covers it on machine IV. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `device.playfield-general-illumination-relay.placement-23`: wires hide most of the socket on all three photographs that show it; the matching hole of the left slingshot holds one. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `device.playfield-general-illumination-relay.placement-27`: one photograph of machine IV shows this bumper's cap lit with the general illumination; no other machine was seen lit. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `device.playfield-general-illumination-relay.placement-28`: one photograph of machine IV shows this bumper's cap lit with the general illumination; no other machine was seen lit. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `lamp.50k-tiger-ramp.placement-1`: photographs of two machines put it at the same place along the panel, but each photograph is fitted by the panel's four corners alone, and some of these are partly hidden. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `lamp.100k-tiger-ramp.placement-1`: photographs of two machines put it at the same place along the panel, but each photograph is fitted by the panel's four corners alone, and some of these are partly hidden. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `lamp.200k-tiger-ramp.placement-1`: photographs of two machines put it at the same place along the panel, but each photograph is fitted by the panel's four corners alone, and some of these are partly hidden. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `lamp.unlimited-million-tiger-ramp.placement-1`: photographs of two machines put it at the same place along the panel, but each photograph is fitted by the panel's four corners alone, and some of these are partly hidden. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `lamp.20-000-000-tiger-ramp.placement-1`: photographs of two machines put it at the same place along the panel, but each photograph is fitted by the panel's four corners alone, and some of these are partly hidden. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `lamp.t-rear-playfield-panel.placement-1`: photographs of two machines put it at the same place along the panel, but each photograph is fitted by the panel's four corners alone, and some of these are partly hidden. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `lamp.o-rear-playfield-panel.placement-1`: photographs of two machines put it at the same place along the panel, but each photograph is fitted by the panel's four corners alone, and some of these are partly hidden. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `lamp.y-rear-playfield-panel.placement-1`: photographs of two machines put it at the same place along the panel, but each photograph is fitted by the panel's four corners alone, and some of these are partly hidden. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `switch.bird-target-1.placement-1`: the photographs show the bank as a raised frame below its slot and read the opto boards up to 0.05 from the table's targets, because the frame stands above the board's plane in them; the place is the table's target. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `switch.bird-target-2.placement-1`: the photographs show the bank as a raised frame below its slot and read the opto boards up to 0.05 from the table's targets, because the frame stands above the board's plane in them; the place is the table's target. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `switch.bird-target-3.placement-1`: the photographs show the bank as a raised frame below its slot and read the opto boards up to 0.05 from the table's targets, because the frame stands above the board's plane in them; the place is the table's target. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `switch.bird-target-4.placement-1`: the photographs show the bank as a raised frame below its slot and read the opto boards up to 0.05 from the table's targets, because the frame stands above the board's plane in them; the place is the table's target. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `switch.bird-target-5.placement-1`: the photographs show the bank as a raised frame below its slot and read the opto boards up to 0.05 from the table's targets, because the frame stands above the board's plane in them; the place is the table's target. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `switch.milk-target-1.placement-1`: the photographs show the bank as a raised frame below its slot and read the opto boards up to 0.05 from the table's targets, because the frame stands above the board's plane in them; the place is the table's target. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `switch.milk-target-2.placement-1`: the photographs show the bank as a raised frame below its slot and read the opto boards up to 0.05 from the table's targets, because the frame stands above the board's plane in them; the place is the table's target. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `switch.milk-target-3.placement-1`: the photographs show the bank as a raised frame below its slot and read the opto boards up to 0.05 from the table's targets, because the frame stands above the board's plane in them; the place is the table's target. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `switch.exit-tiger-ramp.placement-1`: the switch sits on the ramp above the board and no photograph found shows it from two sides; the place is the table's trigger. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `switch.exit-center-ramp.placement-1`: the switch sits on the ramp above the board and no photograph found shows it from two sides; the place is the table's trigger. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `device.tiger-flashers.placement-1`: the photographs show a dome here, but its height keeps a fit in the board's plane from placing it; the place is the table's light. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `device.bird-bank-flashers.placement-1`: the photographs show a dome here, but its height keeps a fit in the board's plane from placing it; the place is the table's light. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `device.left-tiger-flashers.placement-1`: the photographs show a dome here, but its height keeps a fit in the board's plane from placing it; the place is the table's light. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `device.doghouse-flashers.placement-1`: the photographs show a dome here, but its height keeps a fit in the board's plane from placing it; the place is the table's light. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `lamp.doghouse.placement-1`: the bulb stands in the Doghouse above the board and no photograph found shows its socket; the place is the table's light. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `lamp.jackpot-cntr-ramp`: the lamp list puts JACKPOT on the center ramp; no photograph found shows its socket. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `device.jackpot-flashers`: the wiring table gives one #906 on the playfield; no photograph found shows where its bulb stands. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `device.seafood-flashers`: the wiring table gives three #906 bulbs near the wheel; the photographs show wedge sockets there that no wire color ties to this circuit for certain. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.
- `device.barbecue-flashers`: the wiring table gives one #906 on the playfield; no photograph found shows its socket. Resolution path: two sharp photographs of one machine from different sides that show the part and a dozen board features around it, or a factory assembly drawing with dimensions.

## Places kept from the table (15)

| Group | Address | VPX item | Raw x, y | Normalized x, y | Evidence role |
| --- | --- | --- | --- | --- | --- |
| pinmame.input.switch | 25 | `gameitems/HitTarget.sw25.json` | 103.19754, 1133.0664 | 0.108401, 0.554881 | Projection from the target face to the opto housed in the bank |
| pinmame.input.switch | 26 | `gameitems/HitTarget.sw26.json` | 103.19754, 1079.2499 | 0.108401, 0.528526 | Projection from the target face to the opto housed in the bank |
| pinmame.input.switch | 27 | `gameitems/HitTarget.sw27.json` | 103.19754, 1025.9662 | 0.108401, 0.502432 | Projection from the target face to the opto housed in the bank |
| pinmame.input.switch | 28 | `gameitems/HitTarget.sw28.json` | 103.19754, 972.14966 | 0.108401, 0.476077 | Projection from the target face to the opto housed in the bank |
| pinmame.input.switch | 29 | `gameitems/HitTarget.sw29.json` | 103.19754, 918.86597 | 0.108401, 0.449983 | Projection from the target face to the opto housed in the bank |
| pinmame.input.switch | 37 | `gameitems/HitTarget.sw37.json` | 677.9265, 954.2315 | 0.712108, 0.467302 | Projection from the target face to the opto housed in the bank |
| pinmame.input.switch | 38 | `gameitems/HitTarget.sw38.json` | 671.2054, 891.82086 | 0.705048, 0.436739 | Projection from the target face to the opto housed in the bank |
| pinmame.input.switch | 39 | `gameitems/HitTarget.sw39.json` | 665.7644, 836.1315 | 0.699332, 0.409467 | Projection from the target face to the opto housed in the bank |
| pinmame.input.switch | 41 | `gameitems/Trigger.sw41.json` | 842.66547, 190.6399 | 0.885153, 0.093359 | Script-bound rollover or gate sensor center |
| pinmame.input.switch | 43 | `gameitems/Trigger.sw43.json` | 603.99963, 218.00342 | 0.634453, 0.10676 | Script-bound rollover or gate sensor center |
| pinmame.output.lamp | 31 | `gameitems/Light.l31.json` | 790.3705, 875.4449 | 0.830221, 0.428719 | Projection to the script-bound Doghouse feature |
| pinmame.output.solenoid | 26 | `gameitems/Light.f26.json` | 877.9508, 136.16057 | 0.922217, 0.06668 | VPX modeled bulb corroborated by the photographed dome; other bulb is in the backbox |
| pinmame.output.solenoid | 27 | `gameitems/Light.f27.json` | 40.992348, 979.6731 | 0.043059, 0.479762 | VPX modeled bulb corroborated by the photographed dome; other bulb is in the backbox |
| pinmame.output.solenoid | 28 | `gameitems/Light.f28.json` | 76.76543, 125.09885 | 0.080636, 0.061263 | VPX modeled bulb corroborated by the photographed dome; other bulb is in the backbox |
| pinmame.output.solenoid | 31 | `gameitems/Light.f31.json` | 800.9923, 1128.117 | 0.841378, 0.552457 | VPX modeled bulb corroborated by the photographed dome; other bulb is in the backbox |
