# Transformers Pro (Stern, 2011) spatial audit

Table SHA-256 `e33eea31994e327bc11dec5348e66618f7713486680e302f3e87a7cbdde67469`, playfield 952 by 2164 units; extraction manifest `6977294e5af1a052c381730fa09815bae9519336cc75293c17a183f0edd48fcb`. 131 devices have 167 placements; 80 devices have a `not_applicable` record.

## Drawing callout check

A placement is validated when its own callout on the factory location drawing (each callout paired with at most one placement of its label, nearest first) lands within 0.07 normalized of it under two least-squares fits of that page: one on independently read controls (jet-bumper caps and flipper pivots, or another crisp mechanism feature where balloons hide a pivot), and one, measured leave-one-out, on the page's other callout reads, from which any read beyond the limit is dropped. Placements without such a read keep their table status. Placements measured on a drawing are never checked against it. It validates 71 of the 71 placements it checks ([seed](../../../tools/seeds/stern/transformers-pro-2011-callouts.json)).

A label that stands clear of any part, serves several parts or is not printed confirms nothing. Each of those placements needs the check named here:

| Placement | Why the callout does not settle it | Check | Offset |
| --- | --- | --- | --- |
| `device.allspark-flasher.emitter` | label 32 has no leader and no part is distinct under it; the photographs place the part | photographs | 0.007 |
| `device.bumblebee-flasher.emitter` | the label is a box in the right-hand channel, 0.14 from the spotlight; measured on the photographs | photographs | 0.0 |
| `device.decepticon-flasher.emitter` | label 17 has no leader and no part is distinct under it; the photographs place the part | photographs | 0.043 |
| `device.left-ramp-flasher.emitter` | label 18 has no leader and no part is distinct under it; the photographs place the part | photographs | 0.005 |
| `device.left-slingshot-flasher.emitter` | label 26 has no leader and no part is distinct under it; the photographs place the part | photographs | 0.011 |
| `device.megatron-flasher.emitter` | label 28 has no leader and no part is distinct under it; the photographs place the part | photographs | 0.0 |
| `device.optimus-prime-bash-solenoid.effect` | label 12 has no leader and no part is distinct under it; the photographs show the chest of the figure, onto which the position is projected, not the solenoid under its right foot | photographs | 0.024 |
| `device.right-ramp-flasher.emitter` | the label is a box in the rear right corner; the photograph check places the dome | photographs | 0.026 |
| `device.right-slingshot-flasher.emitter` | label 27 has no leader and no part is distinct under it; the photographs place the part | photographs | 0.01 |
| `lamp.extra-ball-55.emitter` | one tall box serves lamps 53 and 55, and stands nearer lamp 53; measured on the photographs | photographs | 0.004 |
| `lamp.megatron-top-58.emitter` | one box serves lamps 57 and 58, and stands nearer lamp 57; measured on the photographs, at the figure's head | photographs | 0.0 |
| `lamp.special-53.emitter` | label 53 has no leader and no part is distinct under it; the photographs place the part | photographs | 0.0 |
| `switch.energon-center-target.sensor` | label 49 has no leader and no part is distinct under it; the photographs place the part | photographs | 0.019 |
| `switch.energon-left-target.sensor` | label 2 stands beside the left ramp, 0.10 from the target it names; the photograph check places it | photographs | 0.013 |
| `switch.left-ramp-entrance.sensor` | label 4 is a box in the open field left of the ramp, 0.11 from the ramp entrance; the photograph check places it | photographs | 0.051 |
| `switch.left-ramp-exit.sensor` | label 10 is a box in the rear left corner of the drawing with no part under it; the photograph check places it | photographs | 0.053 |
| `switch.optimus-prime-target.sensor` | label 51 is a box beside the figure, 0.08 from the table's target; the photographs show the chest of the figure whose left leg holds the target | photographs | 0.015 |
| `switch.right-orbit-spinner.sensor` | label 34 has no leader and no part is distinct under it; the photographs place the part | photographs | 0.038 |
| `switch.right-ramp-entrance.sensor` | label 35 has no leader and no part is distinct under it; the photographs place the part | photographs | 0.025 |
| `switch.right-ramp-exit.sensor` | label 14 has no leader and no part is distinct under it; the photographs place the part | photographs | 0.037 |
| `device.right-side-flasher.emitter` | the label is a box in the shooter lane, 0.08 from the lamp; the underside photograph and the board scan show its socket | socket | 0.015 |
| `lamp.megatron-bottom-57.emitter` | one box beside the figure serves lamps 57 and 58; the photograph of the underside shows a lit holder | socket | 0.012 |
| `device.center-lane-arrow-flasher.emitter` | label 25 has no leader and no part is distinct under it; the board scan shows the insert | board | 0.003 |
| `device.megatron-lock-eject.effect` | label 3 has no leader and no part is distinct under it; the board scan shows the opening of the ball trap | board | 0.004 |
| `switch.shooter-lane.sensor` | label 23 has no leader and no part is distinct under it; the board scan shows the slot of the switch | board | 0.003 |
| `lamp.bumblebee-captive-ball-30.emitter` | label 30 stands beside the insert with no leader; the board scan shows the insert | board | 0.011 |
| `lamp.left-outlane-8.emitter` | label 8 stands beside the insert with no leader; the board scan shows the insert | board | 0.002 |
| `lamp.left-return-lane-9.emitter` | label 9 stands beside the insert with no leader; the board scan shows the insert | board | 0.005 |
| `lamp.right-return-lane-10.emitter` | label 10 stands beside the insert with no leader; the board scan shows the insert | board | 0.007 |
| `lamp.right-outlane-11.emitter` | label 11 stands beside the insert with no leader; the board scan shows the insert | board | 0.007 |
| `lamp.top-lane-red-bottom-49.emitter` | label 49 stands beside the insert with no leader; the board scan shows the insert | board | 0.006 |
| `lamp.top-lane-purple-bottom-50.emitter` | label 50 stands beside the insert with no leader; the board scan shows the insert | board | 0.006 |
| `lamp.top-lane-purple-top-51.emitter` | label 51 stands beside the insert with no leader; the board scan shows the insert | board | 0.007 |
| `lamp.top-lane-red-top-52.emitter` | label 52 stands beside the insert with no leader; the board scan shows the insert | board | 0.004 |
| `device.auto-launch.effect` | measured on this drawing | drawing | 0.0 |
| `device.left-slingshot.effect` | measured on this drawing | drawing | 0.0 |
| `device.right-slingshot.effect` | measured on this drawing | drawing | 0.0 |
| `device.orbit-control-gate.effect` | the box stands on the housing of the gate coil, 0.06 to 0.08 from the gate; a separate read of the drawing puts the gate flap at the left edge of that housing, pixel (359, 209), 0.008 from the table gate | drawing | 0.01 |
| `switch.optimus-ramp-up.sensor` | measured on this drawing, at the box that serves both switches on the ramp motor; the underside photograph shows the motor under it | drawing | 0.0 |
| `switch.optimus-ramp-down.sensor` | measured on this drawing, at the box that serves both switches on the ramp motor; the underside photograph shows the motor under it | drawing | 0.0 |
| `switch.left-slingshot.sensor.upper` | label 26 stands on the slingshot assembly and singles out neither contact; the board scan shows the opening of each | point | 0.0 |
| `switch.left-slingshot.sensor.lower` | the drawing prints one label for both contacts of the slingshot; the board scan shows the opening of each | point | 0.0 |
| `switch.right-slingshot.sensor.upper` | label 27 stands on the slingshot assembly and singles out neither contact; the board scan shows the opening of each | point | 0.0 |
| `switch.right-slingshot.sensor.lower` | the drawing prints one label for both contacts of the slingshot; the board scan shows the opening of each | point | 0.0 |
| `device.trough-up-kicker.effect` | label 1 stands over the end of the trough with no leader; the drawing of the playfield bottom shows the exit of the trough there | point | 0.032 |
| `switch.trough-jam.sensor` | one box beside the trough serves switches 18 to 22; the contact lies at the exit of the trough | point | 0.048 |
| `device.left-flipper.effect` | the callout stands on the coil under the playfield, up to 0.13 from the bat pivot, where the coil acts | projection |  |
| `device.right-flipper.effect` | the callout stands on the coil under the playfield, up to 0.13 from the bat pivot, where the coil acts | projection |  |
| `device.optimus-prime-ramp-motor-relay.effect` | the box stands clear of any part; projected onto the ramp motor that the relay switches | projection |  |
| `device.optimus-prime-flasher.emitter` | label 31 is a box over the figure with no part under it; its position is a projection | projection |  |
| `switch.left-flipper-end-of-stroke.sensor` | the drawing prints no label; projected onto the flipper | projection |  |
| `switch.right-flipper-end-of-stroke.sensor` | the drawing prints no label; projected onto the flipper | projection |  |
| `switch.trough-1-right.sensor` | one box beside the trough serves switches 18 to 22; the contact is projected onto the trough of the wiring drawing | projection |  |
| `switch.trough-2.sensor` | one box beside the trough serves switches 18 to 22; the contact is projected onto the trough of the wiring drawing | projection |  |
| `switch.trough-3.sensor` | one box beside the trough serves switches 18 to 22; the contact is projected onto the trough of the wiring drawing | projection |  |
| `switch.trough-4-left.sensor` | one box beside the trough serves switches 18 to 22; the contact is projected onto the trough of the wiring drawing | projection |  |
| `switch.megatron-lock-jam.sensor` | one box above the ball trap serves switches 38 to 42; the contact is projected onto the trap of the wiring drawing | projection |  |
| `switch.megatron-lock-1.sensor` | one box above the ball trap serves switches 38 to 42; the contact is projected onto the trap of the wiring drawing | projection |  |
| `switch.megatron-lock-2.sensor` | one box above the ball trap serves switches 38 to 42; the contact is projected onto the trap of the wiring drawing | projection |  |
| `switch.megatron-lock-3.sensor` | one box above the ball trap serves switches 38 to 42; the contact is projected onto the trap of the wiring drawing | projection |  |
| `switch.megatron-lock-4.sensor` | one box above the ball trap serves switches 38 to 42; the contact is projected onto the trap of the wiring drawing | projection |  |

## Inserts and openings of the bare board

The scan of the bare board shows 55 inserts, slots and openings that stand for a published position; the largest offset is 0.012, with a limit of 0.03. Two positions that fit better the other way round are refused.

## Parts above the playfield

Five photographs are fitted to the table's insert lamps: A, B and C show one Pro, P is the factory flyer, and R shows another machine. Parts with a table object check the fit, and parts seen on both sets of photographs check one set against the other, with a limit of 0.07; the others are measured. The last column compares each part with the published position it stands for. Two placements that fit better the other way round are refused.

| Photograph | Controls | Largest control error in pixels |
| --- | --- | --- |
| A | 38 | 7.4 |
| B | 38 | 8.7 |
| C | 23 | 13.5 |
| P | 28 | 2.9 |
| R | 12 | 13.7 |

| Part | x, y | Height above the playfield | Photographs | Compared with | Offset | From the published position |
| --- | --- | --- | --- | --- | --- | --- |
| left-ramp-dome | 0.068, 0.057 | 149 | 3 | Flasherbase3 | 0.026 | 0.027 |
| right-ramp-dome | 0.752, 0.015 | 185 | 3 | Flasherbase4 | 0.026 | 0.026 |
| cube | 0.117, 0.457 | 219 | 3 | Flasherbase6 | 0.007 | 0.007 |
| energon-target-left | 0.333, 0.393 | 10 | 3 | sw2 | 0.01 | 0.01 |
| energon-target-centre | 0.459, 0.392 | 33 | 3 | sw49 | 0.01 | 0.01 |
| energon-target-right | 0.792, 0.362 | 25 | 2 | sw46 | 0.018 | 0.018 |
| left-sling-dome | 0.177, 0.72 | 94 | 2 | Flasherbase2 | 0.011 | 0.011 |
| right-sling-dome | 0.736, 0.728 | 112 | 2 | Flasherbase1 | 0.01 | 0.01 |
| megatron-head | 0.38, 0.324 | 116 | 3 | measured |  | 0.0 |
| optimus-chest | 0.547, 0.131 | 198 | 3 | OptimusPrime | 0.024 | 0.024 |
| left-ramp-entry-wire | 0.267, 0.414 | 54 | 2 | sw4 | 0.052 | 0.051 |
| left-ramp-exit-gate | 0.063, 0.345 | 137 | 2 | sw10 | 0.053 | 0.053 |
| right-ramp-entry-wire | 0.79, 0.237 | 30 | 2 | sw35 | 0.025 | 0.025 |
| right-ramp-exit-gate | 0.952, 0.108 | 183 | 3 | sw14 | 0.037 | 0.037 |
| right-inlane-switch-slot | 0.782, 0.747 | 8 | 2 | sw28 | 0.008 | 0.007 |
| sign-special | 0.847, 0.457 | 156 | 3 | measured |  | 0.0 |
| sign-extra-ball | 0.782, 0.443 | 154 | 3 | measured |  | 0.0 |
| right-ramp-spotlight | 0.766, 0.294 | 177 | 2 | measured |  | 0.0 |
| megatron-lamp | 0.339, 0.268 | 159 | 2 | measured |  | 0.0 |
| energon-target-left, other machines | 0.33, 0.39 | 4 | 2 | sw2 | 0.013 | 0.013 |
| energon-target-centre, other machines | 0.463, 0.4 | 44 | 2 | sw49 | 0.019 | 0.019 |
| left-ramp-dome, other machines | 0.079, 0.077 | 167 | 2 | Flasherbase3 | 0.005 | 0.005 |
| sign-extra-ball, other machines | 0.78, 0.44 | 144 | 2 | sign-extra-ball | 0.004 | 0.004 |
| optimus-chest, target | 0.547, 0.131 | 198 | 3 | sw51 | 0.015 | 0.015 |
| left-ramp-emblem | 0.21, 0.334 | 7 | 2 | f17 | 0.043 | 0.043 |
| spinner-plate | 0.816, 0.444 | 61 | 3 | sw34 | 0.038 | 0.038 |

The lamp behind Megatron is hidden or unlit on A, B and C; P and R show it lit. Photographs A, B and C show one machine, P is the factory flyer, and R shows another machine. The playfield windows between the slingshots were read with low confidence on P, where the artwork hides their outlines, and are not used as controls there. Two further photographs were read and left out: on one the left ramp dome lay 80 pixels from its place and the lamp behind Megatron could not be told from a glare, and the other shows only ten inserts, too few for a camera. The low-confidence read of the Allspark cube on P is left out as well. With the first of the two photographs that were left out, the lamp would lie 0.014 further to the front.

## Assemblies drawn on two factory drawings

A second drawing, of the playfield bottom, shows some of the assemblies that were measured on another drawing. It belongs to the Limited Edition, whose board and lower playfield agree with the Pro's. The trough and the ball trap were measured on the lighting diagram, which repeats the same artwork, so for these two the comparison is a second reading and not a second source.

- `device.auto-launch.effect`: 0.033 from `drawn.auto-launch-housing`.
- `switch.optimus-ramp-up.sensor`: 0.035 from `drawn.ramp-motor`.
- `switch.optimus-ramp-down.sensor`: 0.035 from `drawn.ramp-motor`.
- `switch.trough-1-right.sensor`: 0.008 from `drawn.trough-exit`.
- `switch.megatron-lock-2.sensor`: 0.019 from `drawn.ball-trap`.

## Bindings

Every device stands on the object that the table's script or its lamp numbers tie to the same address, except:

- switch 1: the script's hit wall sw1 stands for this drawn target.
- switch 81: the table has no end-of-stroke contact; the flipper stands for it.
- switch 83: the table has no end-of-stroke contact; the flipper stands for it.
- solenoid 9: the script fires no coil; the bumper of switch 30 stands for it.
- solenoid 10: the script fires no coil; the bumper of switch 31 stands for it.
- solenoid 11: the script fires no coil; the bumper of switch 32 stands for it.
- solenoid 26: the script drives the two slingshot domes the wrong way round.
- solenoid 27: the script drives the two slingshot domes the wrong way round.

## General-illumination sockets

The limit is 0.03. The last column says how far a socket lies outside the controls of each page, where the fit is extrapolated. The photograph of the first underside has no control in the rear quarter. The sockets there, and those along the edges of the board, are therefore also read on the drawing of the playfield bottom, whose controls include the corners of the playfield. A socket that no drawing shows has to lie inside the controls of the board, and a photograph has to predict it by a fit over its controls and the drawn sockets around it; the column before the last gives that offset. Sockets hang below the board, towards that camera, so their images lie slightly outward of their holes. The second underside is a small photograph of another machine and is used for three bulbs in the middle of the playfield.

| Socket | x, y | Placed by | Underside offset | Second underside | Bottom drawing offset | Table light offset | Surrounded fit | Beyond the controls |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| b1 | 0.583, 0.015 | board hole | 0.009 |  | 0.001 | 0.003 |  | board 0.161, underside 0.263 |
| b2 | 0.699, 0.024 | board hole | 0.015 |  | 0.0 | 0.005 |  | board 0.189, underside 0.347 |
| b3 | 0.887, 0.027 | board hole | 0.021 |  | 0.003 |  |  | board 0.247, underside 0.49 |
| b4 | 0.936, 0.071 | board hole | 0.022 |  | 0.002 | 0.006 |  | board 0.222, underside 0.5 |
| b5 | 0.169, 0.073 | board hole | 0.005 |  | 0.002 | 0.003 |  | underside 0.045 |
| b6 | 0.259, 0.076 | board hole | 0.01 |  | 0.003 | 0.002 |  | board 0.007, underside 0.009 |
| b7 | 0.349, 0.087 | board hole | 0.008 |  | 0.002 | 0.002 |  | board 0.017, underside 0.037 |
| b8 | 0.881, 0.148 | board hole | 0.027 |  | 0.003 | 0.0 |  | board 0.13, underside 0.409 |
| b9 | 0.863, 0.218 | board hole | 0.027 |  | 0.004 | 0.007 |  | board 0.059, underside 0.351 |
| b10 | 0.836, 0.268 | board hole | 0.026 |  | 0.004 |  |  | board 0.002, underside 0.298 |
| y1 | 0.048, 0.372 | board hole | 0.019 |  | 0.005 | 0.004 |  | board 0.012, underside 0.127 |
| y2 | 0.045, 0.548 | board hole | 0.017 |  | 0.004 | 0.003 |  | board 0.013, underside 0.107 |
| y3 | 0.071, 0.6 | board hole | 0.013 |  | 0.004 | 0.013 |  | underside 0.076 |
| y4 | 0.188, 0.7 | table object gi43 | 0.006 |  |  |  | 0.005 |  |
| y5 | 0.231, 0.762 | table object gi41 | 0.004 |  |  |  | 0.006 |  |
| y6 | 0.154, 0.799 | board hole | not seen |  | 0.003 | 0.001 |  | board 0.005 |
| y7 | 0.22, 0.82 | board hole | not seen |  | 0.003 | 0.001 |  | board 0.002 |
| v1 | 0.897, 0.503 | board hole | 0.01 |  | 0.005 | 0.005 |  | board 0.051, underside 0.196 |
| v2 | 0.897, 0.547 | board hole | 0.009 |  | 0.005 | 0.004 |  | board 0.05, underside 0.168 |
| v3 | 0.897, 0.591 | board hole | 0.009 |  | 0.004 | 0.004 |  | board 0.048, underside 0.139 |
| v4 | 0.897, 0.635 | board hole | 0.004 |  | 0.004 | 0.003 |  | board 0.047, underside 0.111 |
| v5 | 0.897, 0.68 | board hole | 0.013 |  | 0.002 | 0.003 |  | board 0.045, underside 0.083 |
| v6 | 0.897, 0.724 | board hole | 0.002 |  | 0.002 | 0.003 |  | board 0.044, underside 0.055 |
| v7 | 0.897, 0.768 | board hole | 0.005 |  | 0.002 | 0.002 |  | board 0.044, underside 0.044 |
| v8 | 0.726, 0.702 | table object gi47 | 0.009 |  |  |  | 0.011 |  |
| v9 | 0.684, 0.763 | table object gi46 | 0.005 |  |  |  | 0.005 |  |
| v10 | 0.759, 0.8 | board hole | not seen |  | 0.002 | 0.0 |  | board 0.005 |
| v11 | 0.693, 0.82 | board hole | not seen |  | 0.002 | 0.001 |  | board 0.002 |
| x1 | 0.707, 0.283 | board hole | 0.023 | 0.023 |  |  | 0.013 | underside 0.189, underside-2 0.312 |
| device.right-side-flasher.emitter | 0.864, 0.524 | board hole | 0.015 |  | 0.004 |  |  | board 0.018, underside 0.156 |
| lamp.optimus-prime-challenge-59.emitter | 0.538, 0.3 | table object li59 | 0.012 | 0.007 |  |  | 0.002 | underside 0.048, underside-2 0.187 |
| lamp.megatron-bottom-57.emitter | 0.275, 0.308 | table object li57 | 0.012 |  |  |  | 0.011 |  |

The drawing of the playfield bottom shows a socket as a disc with a square bracket and a fixing as a plain disc. The seed lists both kinds as they were read, and a socket names its symbol. The lighting diagram repeats this artwork at a smaller size and is not cited as a further source. Three holes stay without a socket: the one at 0.049, 0.355, where the drawing shows none and circuit Y is complete without it, and those at 0.896, 0.414 and 0.896, 0.458, where the Limited Edition's drawing and the table show sockets but wiring hides the places on both photographed undersides of a Pro. A red spot 0.03 from the second was read among the wires; it is not at the socket's place and is not used.

## Anchors and projections

What the published position of each of these devices stands for, and the limits of its evidence:

- switch 18: The four balls lie along the trough that the factory wiring drawing shows from below; this position is a projection, one ball diameter from the next along its axis, with an uncertainty of about 0.03. The switch drawing prints one callout for switches 18 to 22.
- switch 19: The four balls lie along the trough that the factory wiring drawing shows from below; this position is a projection, one ball diameter from the next along its axis, with an uncertainty of about 0.03. The switch drawing prints one callout for switches 18 to 22.
- switch 20: The four balls lie along the trough that the factory wiring drawing shows from below; this position is a projection, one ball diameter from the next along its axis, with an uncertainty of about 0.03. The switch drawing prints one callout for switches 18 to 22.
- switch 21: The four balls lie along the trough that the factory wiring drawing shows from below; this position is a projection, one ball diameter from the next along its axis, with an uncertainty of about 0.03. The switch drawing prints one callout for switches 18 to 22.
- switch 38: The factory wiring drawing shows the ball trap from below but none of its five contacts. The position is a projection: the contacts are spread evenly from the exit of the trap to its closed front end, with an uncertainty of about 0.03; the trap slopes, so the balls lie closer together in this view than their diameter.
- switch 39: The factory wiring drawing shows the ball trap from below but none of its five contacts. The position is a projection: the contacts are spread evenly from the exit of the trap to its closed front end, with an uncertainty of about 0.03; the trap slopes, so the balls lie closer together in this view than their diameter.
- switch 40: The factory wiring drawing shows the ball trap from below but none of its five contacts. The position is a projection: the contacts are spread evenly from the exit of the trap to its closed front end, with an uncertainty of about 0.03; the trap slopes, so the balls lie closer together in this view than their diameter.
- switch 41: The factory wiring drawing shows the ball trap from below but none of its five contacts. The position is a projection: the contacts are spread evenly from the exit of the trap to its closed front end, with an uncertainty of about 0.03; the trap slopes, so the balls lie closer together in this view than their diameter.
- switch 42: The factory wiring drawing shows the ball trap from below but none of its five contacts. The position is a projection: the contacts are spread evenly from the exit of the trap to its closed front end, with an uncertainty of about 0.03; the trap slopes, so the balls lie closer together in this view than their diameter.
- switch 43: Both end switches sit on the motor assembly that raises the ramp. The switch drawing prints one box over that assembly for both, and the photograph of the underside shows the motor there with a switch on each side; the box centre places both, with an uncertainty of about 0.07. The drawing of the playfield bottom shows the motor 0.04 from it.
- switch 44: Both end switches sit on the motor assembly that raises the ramp. The switch drawing prints one box over that assembly for both, and the photograph of the underside shows the motor there with a switch on each side; the box centre places both, with an uncertainty of about 0.07. The drawing of the playfield bottom shows the motor 0.04 from it.
- switch 51: The target is the figure's left leg. The position is the centre of the table's target, a wall across the front of the figure; it is a projection onto the figure, with an uncertainty of about 0.05 across the playfield. Three photographs place the figure's chest 0.02 from it; they do not show the target itself.
- switch 81: The contact sits on the flipper mechanism; the position is a projection onto the bat's pivot.
- switch 83: The contact sits on the flipper mechanism; the position is a projection onto the bat's pivot.
- output 2: Measured on the coil drawing: the callout stands on the launcher in the shooter lane, just behind the ball's rest position at switch 23. The drawing of the playfield bottom shows the housing of the launcher 0.04 from it.
- output 12: The solenoid stands under the figure's right foot and pushes a metal plate on the foot upwards, which rocks the figure back. The position is the table's figure, a projection: no source gives the place of the foot. Three photographs of the figure's chest lie 0.024 from it.
- output 13: Measured on the coil drawing, which draws the coil assembly under the playfield; the photograph of the underside shows it there.
- output 14: Measured on the coil drawing, which draws the coil assembly under the playfield; the photograph of the underside shows it there.
- output 15: The position is a projection onto the bat's pivot, where the coil acts. The coil itself hangs under the playfield beside it, at about 0.17, 0.86.
- output 16: The position is a projection onto the bat's pivot, where the coil acts. The coil itself hangs under the playfield beside it, at about 0.70, 0.82.
- output 17: The lamp behind the Decepticon emblem that is cut out of the left ramp. No photograph shows the bulb: the position is the table's light, a projection with an uncertainty of about 0.04; two photographs place the emblem 0.04 from it, and an opening for the wires lies 0.02 from it.
- output 19: The table's light, the drilled hole of the bare playfield and a lit opening on the photograph of the underside agree within 0.03.
- output 20: A chrome cone reflector on a clear post beside the entrance of the right ramp, pointed left at Bumblebee; the bulb is dark on photographs that show the general illumination lit. The position is the centre of the reflector's front rim, placed from two photographs about 0.18 of the playfield width above the surface; the bulb sits deeper in the cone, to the right of it. The table lights the car at 0.781, 0.187 instead, and the drawing's box lies in the right-hand channel at 0.90, 0.28 with no part under it.
- output 25: A flasher under the OPTIMUS PRIME CHALLENGE insert, which it shares with lamp 59. The position is the centre of the insert, 0.002 from its place on the scan of the bare board: a projection, since the photographs of the undersides show two bulb holders there and do not tell which is the flasher.
- output 26: The dome over the left slingshot. The table's script drives the right-hand dome from output 26 and the left-hand one from output 27; the chart, the location drawing and both labels say the reverse, so the position follows the manual.
- output 27: The dome over the right slingshot. The table's script drives the left-hand dome from output 27; the chart, the location drawing and both labels say the reverse, so the position follows the manual.
- output 28: A single lamp directly behind the Megatron figure, which lights the back of it. Placed on the factory flyer and on a photograph of another machine, which both show it lit, about 0.17 of the playfield width above the surface; its holder is not visible, and the uncertainty is about 0.03. The coil drawing prints the label 0.04 to the left of it. The table's own light for this output is a pool on the playfield in front of the figure.
- output 30: The relay's own position is not documented: the drawing's box stands clear of any part at 0.67, 0.23. The position is a projection onto the ramp motor that the relay switches.
- output 31: No photograph shows this bulb. The position is the table's light beside the figure: a projection with an uncertainty of about 0.05. The box of the coil drawing lies 0.02 from it but has no leader to a part.
- lamp 53: The upper right bulb of the sign beside the right orbit, a red #555; placed from three photographs because the table's light is a pool under the sign.
- lamp 55: The left bulb of the sign beside the right orbit; placed from three photographs because the table's light is a pool under the sign.
- lamp 57: A red #555 bulb at the exit of the ball trap, under the figure's platform. The position is the table's light, a projection with an uncertainty of about 0.03: the photograph of the underside shows a lit holder with a red glow 0.012 from it, beside a second red opening, and does not tell which bulb is this lamp.
- lamp 58: The light at the top of the figure. The position is the figure's head, measured on three photographs, which do not show the lamp itself, so this is a projection onto the figure. On the Limited Edition the bulb stands on a plate behind the figure (PDF page 26). The table's light is a glow on the playfield 0.03 from it.
- public GI 0, back panel: The six bulbs stand on the panel, just behind the rear edge; x comes from the table and y is set to 0.

## Promotion decision

author_ready: every used or optional playfield device has a position confirmed on a factory drawing or on photographs of the Pro, or a disclosed projection onto its own assembly; every other device has a controlled not-applicable record.
