# Transformers Pro (Stern, 2011) spatial audit

Table SHA-256 `e33eea31994e327bc11dec5348e66618f7713486680e302f3e87a7cbdde67469`, playfield 952 by 2164 units; extraction manifest `6977294e5af1a052c381730fa09815bae9519336cc75293c17a183f0edd48fcb`. 131 devices have 167 placements; 80 devices have a `not_applicable` record.

## Drawing callout check

A placement is validated when its own callout on the factory location drawing (each callout paired with at most one placement of its label, nearest first) lands within 0.07 normalized of it under two least-squares fits of that page: one on independently read controls (jet-bumper caps and flipper pivots, or another crisp mechanism feature where balloons hide a pivot), and one, measured leave-one-out, on the page's other callout reads, from which any read beyond the limit is dropped. Placements without such a read keep their table status. Placements measured on a drawing are never checked against it. It validates 71 of the 71 placements it checks ([seed](../../../tools/seeds/stern/transformers-pro-2011-callouts.json)).

A label that stands clear of any part, serves several parts or is not printed confirms nothing. Each of those placements needs the check named here:

| Placement | Why the callout does not settle it | Check | Offset |
| --- | --- | --- | --- |
| `device.allspark-flasher.emitter` | label 32 has no leader and no part is distinct under it; the photographs place the part | photographs | 0.012 |
| `device.left-slingshot-flasher.emitter` | label 26 has no leader and no part is distinct under it; the photographs place the part | photographs | 0.011 |
| `device.megatron-flasher.emitter` | label 28 has no leader and no part is distinct under it; the photographs place the part | photographs | 0.0 |
| `device.right-slingshot-flasher.emitter` | label 27 has no leader and no part is distinct under it; the photographs place the part | photographs | 0.01 |
| `lamp.extra-ball-55.emitter` | one tall box serves lamps 53 and 55, and stands nearer lamp 53; measured on the photographs | photographs | 0.0 |
| `lamp.megatron-top-58.emitter` | one box serves lamps 57 and 58, and stands nearer lamp 57; measured on the photographs, at the figure's head | photographs | 0.0 |
| `lamp.special-53.emitter` | label 53 has no leader and no part is distinct under it; the photographs place the part | photographs | 0.0 |
| `switch.energon-center-target.sensor` | label 49 has no leader and no part is distinct under it; the photographs place the part | photographs | 0.01 |
| `switch.energon-left-target.sensor` | label 2 stands beside the left ramp, 0.10 from the target it names; the photograph check places it | photographs | 0.01 |
| `switch.left-ramp-entrance.sensor` | label 4 is a box in the open field left of the ramp, 0.11 from the ramp entrance; the photograph check places it | photographs | 0.033 |
| `switch.right-orbit-spinner.sensor` | label 34 has no leader and no part is distinct under it; the photographs place the part | photographs | 0.042 |
| `switch.right-ramp-entrance.sensor` | label 35 has no leader and no part is distinct under it; the photographs place the part | photographs | 0.013 |
| `device.bumblebee-flasher.emitter` | the label is a box in the right-hand channel, 0.14 from the spotlight; measured on the photographs | open |  |
| `device.decepticon-flasher.emitter` | label 17 has no leader and no part is distinct under it | open |  |
| `device.left-ramp-flasher.emitter` | label 18 has no leader and no part is distinct under it | open |  |
| `device.optimus-prime-flasher.emitter` | label 31 is a box over the figure with no part under it; its position is a projection | open |  |
| `device.right-ramp-flasher.emitter` | the label is a box in the rear right corner | open |  |
| `switch.left-ramp-exit.sensor` | label 10 is a box in the rear left corner of the drawing with no part under it | open |  |
| `switch.optimus-prime-target.sensor` | label 51 is a box beside the figure, 0.08 from the table's target; the photographs show the chest of the figure whose left leg holds the target | open |  |
| `switch.right-ramp-exit.sensor` | label 14 has no leader and no part is distinct under it | open |  |
| `device.auto-launch.effect` | the number stands on the launcher but marks no point of it; the drawing of the playfield bottom shows the coil, and the photographs of the underside its foot plate | underside | 0.019 |
| `device.left-slingshot.effect` | the number stands on the coil assembly but marks no point of it; the drawing of the playfield bottom shows the coil, and the photographs of the underside the bracket over it | underside | 0.006 |
| `device.right-slingshot.effect` | the number stands on the coil assembly but marks no point of it; the drawing of the playfield bottom shows the coil, and the photographs of the underside the bracket over it | underside | 0.005 |
| `device.optimus-prime-bash-solenoid.effect` | label 12 has no leader and no part is distinct under it; the photographs of the underside and the drawing of the playfield bottom show the coil | underside | 0.023 |
| `switch.optimus-ramp-up.sensor` | one box serves both switches on the ramp motor; the photographs of the underside show the two switches | underside | 0.028 |
| `switch.optimus-ramp-down.sensor` | one box serves both switches on the ramp motor; the photographs of the underside show the two switches | underside | 0.028 |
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
| `device.orbit-control-gate.effect` | the box stands on the housing of the gate coil, 0.06 to 0.08 from the gate; a separate read of the drawing puts the gate flap at the left edge of that housing, pixel (359, 209), 0.008 from the table gate | drawing | 0.01 |
| `switch.left-slingshot.sensor.upper` | label 26 stands on the slingshot assembly and singles out neither contact; the board scan shows the opening of each | point | 0.0 |
| `switch.left-slingshot.sensor.lower` | the drawing prints one label for both contacts of the slingshot; the board scan shows the opening of each | point | 0.0 |
| `switch.right-slingshot.sensor.upper` | label 27 stands on the slingshot assembly and singles out neither contact; the board scan shows the opening of each | point | 0.0 |
| `switch.right-slingshot.sensor.lower` | the drawing prints one label for both contacts of the slingshot; the board scan shows the opening of each | point | 0.0 |
| `device.trough-up-kicker.effect` | label 1 stands over the end of the trough with no leader; the drawing of the playfield bottom shows the exit of the trough there | point | 0.032 |
| `switch.trough-jam.sensor` | one box beside the trough serves switches 18 to 22; the contact lies at the exit of the trough | point | 0.048 |
| `device.left-flipper.effect` | the callout stands on the coil under the playfield, up to 0.13 from the bat pivot, where the coil acts | projection |  |
| `device.right-flipper.effect` | the callout stands on the coil under the playfield, up to 0.13 from the bat pivot, where the coil acts | projection |  |
| `device.optimus-prime-ramp-motor-relay.effect` | the box stands clear of any part; projected onto the ramp motor that the relay switches | projection |  |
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

## Open positions

- `gi.master.emitter.g1`: Only one photograph of the retained ones shows the bulbs of the back panel, so nothing measures them. The place comes from the table; the panel's assembly drawing confirms the number of bulbs. Needed: Two or three photographs of one lit machine from clearly different heights that show the row of bulbs and the inserts, or the bare panel photographed with a ruler.
- `gi.master.emitter.g2`: Only one photograph of the retained ones shows the bulbs of the back panel, so nothing measures them. The place comes from the table; the panel's assembly drawing confirms the number of bulbs. Needed: Two or three photographs of one lit machine from clearly different heights that show the row of bulbs and the inserts, or the bare panel photographed with a ruler.
- `gi.master.emitter.g3`: Only one photograph of the retained ones shows the bulbs of the back panel, so nothing measures them. The place comes from the table; the panel's assembly drawing confirms the number of bulbs. Needed: Two or three photographs of one lit machine from clearly different heights that show the row of bulbs and the inserts, or the bare panel photographed with a ruler.
- `gi.master.emitter.g4`: Only one photograph of the retained ones shows the bulbs of the back panel, so nothing measures them. The place comes from the table; the panel's assembly drawing confirms the number of bulbs. Needed: Two or three photographs of one lit machine from clearly different heights that show the row of bulbs and the inserts, or the bare panel photographed with a ruler.
- `gi.master.emitter.g5`: Only one photograph of the retained ones shows the bulbs of the back panel, so nothing measures them. The place comes from the table; the panel's assembly drawing confirms the number of bulbs. Needed: Two or three photographs of one lit machine from clearly different heights that show the row of bulbs and the inserts, or the bare panel photographed with a ruler.
- `gi.master.emitter.g6`: Only one photograph of the retained ones shows the bulbs of the back panel, so nothing measures them. The place comes from the table; the panel's assembly drawing confirms the number of bulbs. Needed: Two or three photographs of one lit machine from clearly different heights that show the row of bulbs and the inserts, or the bare panel photographed with a ruler.
- `device.bumblebee-flasher.emitter`: The second reader could not make out the reflector with confidence on either photograph, and the two reads lie 15 pixels apart on one. Needed: Sharp photographs of one machine from two sides that show the bulb or its reflector, or an underside that shows its holder and the colours of its wires.
- `device.decepticon-flasher.emitter`: The place is the table's light. The second reader found the emblem in front of the lamp on one photograph only, so nothing measures it. Needed: Sharp photographs of one machine from two sides that show the bulb or its reflector, or an underside that shows its holder and the colours of its wires.
- `device.optimus-prime-flasher.emitter`: The place is the table's light. No photograph shows the bulb, and the box of the coil drawing marks no part. Needed: Sharp photographs of one machine from two sides that show the bulb or its reflector, or an underside that shows its holder and the colours of its wires.
- `device.left-ramp-flasher.emitter`: Two photographs of one machine and two of others show the dome near the table's, but over the lenses that their controls allow neither pair holds it within the limit. Needed: Sharp photographs of one machine from two sides that show the bulb or its reflector, or an underside that shows its holder and the colours of its wires.
- `device.right-ramp-flasher.emitter`: Three photographs show the dome, but with other lenses and the read error it can lie beyond the limit from the table's dome. Needed: Sharp photographs of one machine from two sides that show the bulb or its reflector, or an underside that shows its holder and the colours of its wires.
- `switch.left-ramp-exit.sensor`: The two readers read the wire on photograph C 18 pixels apart, too far to hold the table's place. Needed: Sharp photographs of one machine from two sides that show the switch or its wire.
- `switch.right-ramp-exit.sensor`: The two readers read the wire up to 26 pixels apart, too far to hold the table's place. Needed: Sharp photographs of one machine from two sides that show the switch or its wire.
- `switch.optimus-prime-target.sensor`: The place is the table's target. The photographs show the figure's chest and not the target, and the two readers read the chest 11 pixels apart on one of them. Needed: Sharp photographs of one machine from two sides that show the switch or its wire.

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
| left-ramp-dome | 0.091, 0.087 | 158 | 2 | Flasherbase3 | 0.014 | 0.015 |
| right-ramp-dome | 0.752, 0.015 | 185 | 3 | Flasherbase4 | 0.026 | 0.026 |
| cube | 0.103, 0.449 | 193 | 2 | Flasherbase6 | 0.012 | 0.012 |
| energon-target-left | 0.333, 0.393 | 10 | 3 | sw2 | 0.01 | 0.01 |
| energon-target-centre | 0.459, 0.392 | 33 | 3 | sw49 | 0.01 | 0.01 |
| energon-target-right | 0.792, 0.362 | 25 | 2 | sw46 | 0.018 | 0.018 |
| left-sling-dome | 0.177, 0.72 | 94 | 2 | Flasherbase2 | 0.011 | 0.011 |
| right-sling-dome | 0.736, 0.728 | 112 | 2 | Flasherbase1 | 0.01 | 0.01 |
| megatron-head | 0.378, 0.326 | 116 | 2 | measured |  | 0.0 |
| left-ramp-entry-wire | 0.257, 0.398 | 66 | 2 | sw4 | 0.033 | 0.033 |
| left-ramp-exit-gate | 0.066, 0.344 | 140 | 2 | sw10 | 0.053 | 0.052 |
| right-ramp-entry-wire | 0.77, 0.268 | 102 | 2 | sw35 | 0.012 | 0.013 |
| right-ramp-exit-gate | 0.95, 0.104 | 178 | 3 | sw14 | 0.033 | 0.033 |
| right-inlane-switch-slot | 0.782, 0.747 | 8 | 2 | sw28 | 0.008 | 0.007 |
| sign-special | 0.847, 0.457 | 156 | 3 | measured |  | 0.0 |
| sign-extra-ball | 0.782, 0.443 | 154 | 3 | measured |  | 0.0 |
| right-ramp-spotlight | 0.766, 0.294 | 177 | 2 | measured |  | 0.0 |
| megatron-lamp | 0.339, 0.268 | 159 | 2 | measured |  | 0.0 |
| energon-target-left, other machines | 0.33, 0.39 | 4 | 2 | sw2 | 0.013 | 0.013 |
| energon-target-centre, other machines | 0.463, 0.4 | 44 | 2 | sw49 | 0.019 | 0.019 |
| left-ramp-dome, other machines | 0.079, 0.077 | 167 | 2 | Flasherbase3 | 0.005 | 0.005 |
| sign-extra-ball, other machines | 0.78, 0.44 | 144 | 2 | sign-extra-ball | 0.004 | 0.004 |
| optimus-chest | 0.547, 0.131 | 198 | 3 | sw51 | 0.015 | 0.015 |
| spinner-plate | 0.812, 0.446 | 63 | 2 | sw34 | 0.042 | 0.042 |

Two readers read every part that stands for a position. The last two columns say how far a part can lie from its recorded place, which is the table's or the drawing's where the camera seed names one. Both try every lens. The first moves all reads the worst way at once, by the largest difference between two readers, or by one pixel where the part was read once; the second takes the readers' own points in every mixture, so a part that was read once only feels the lenses. A part counts only if the first stays within the limit. The focal lengths tried, in lengths of each photograph's long side: `A` 0.721 to 0.774; `B` 0.738 to 0.832; `C` 0.5 to 0.51; `P` 0.683 to 0.922; `R` 0.76 to 0.926. A range ends where the residual of the controls has grown by 10 %, but for the short end of `C`: there the controls allow every ordinary lens on that side and the range ends at 0.5 or 3.0.

| Part | Read error in pixels | Lowest and highest | Farthest from its place | With the readers' own points |
| --- | --- | --- | --- | --- |
| left-ramp-dome | 1.4 | 91 to 115 | 0.101 | 0.094 |
| right-ramp-dome | 2.3 | 95 to 131 | 0.16 | 0.145 |
| cube | 4.3 | 150 to 212 | 0.067 | 0.045 |
| energon-target-left | 1.8 | 0 to 15 | 0.027 | 0.02 |
| energon-target-centre | 2.2 | 25 to 36 | 0.022 | 0.014 |
| energon-target-right | 3.0 | -5 to 10 | 0.029 | 0.025 |
| left-sling-dome | 6.3 | 70 to 124 | 0.042 | 0.022 |
| right-sling-dome | 7.0 | 71 to 149 | 0.044 | 0.027 |
| megatron-head | 3.2 | 101 to 112 | 0.017 | 0.01 |
| left-ramp-entry-wire | 2.2 | 59 to 68 | 0.041 | 0.039 |
| left-ramp-exit-gate | 18.1 | 128 to 150 | 0.097 | 0.059 |
| right-ramp-entry-wire | 3.1 | 55 to 73 | 0.057 | 0.046 |
| right-ramp-exit-gate | 26.3 | 83 to 161 | 0.245 | 0.152 |
| right-inlane-switch-slot | 7.4 | -14 to 48 | 0.042 | 0.025 |
| sign-special | 3.2 | 152 to 156 | 0.011 | 0.005 |
| sign-extra-ball | 1.6 | 151 to 153 | 0.006 | 0.004 |
| right-ramp-spotlight | 14.6 | 127 to 153 | 0.071 | 0.031 |
| megatron-lamp | 1.5 | 140 to 174 | 0.038 | 0.024 |
| optimus-chest | 11.3 | 143 to 177 | 0.131 | 0.079 |
| spinner-plate | 3.2 | 54 to 61 | 0.048 | 0.042 |

## Parts under the playfield

Three photographs of the underside of one machine are fitted to 33 holes of the bare board. They look almost square on to the board, which leaves the focal length open, so every part is located with 6 lenses, the same for all three photographs: 0.65, 0.75, 0.85 of the picture's long side, each with and without distortion. The last three columns give the largest distance from the drawing of the playfield bottom (PDF page 48), or from the part's own middle place where it is not drawn: over the lenses, with every read moved by the readers' largest disagreement, and over every mixture of their reads. The limit is 0.03.

| Part | x, y | x over the lenses | y over the lenses | Drawn | Lenses | With read error | Mixed reads |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Rivet on the bracket over the coil of the left slingshot | 0.299, 0.715 | 0.298 to 0.3 | 0.714 to 0.716 | 0.303, 0.716 | 0.005 | 0.006 | 0.005 |
| Rivet on the bracket over the coil of the right slingshot | 0.609, 0.719 | 0.608 to 0.61 | 0.718 to 0.72 | 0.609, 0.72 | 0.003 | 0.005 | 0.003 |
| Rear left screw of the foot plate of the auto launcher's coil | 0.926, 0.82 | 0.926 to 0.926 | 0.82 to 0.82 | 0.919, 0.822 | 0.007 | 0.01 | 0.008 |
| Rear right screw of the same foot plate | 0.997, 0.822 | 0.997 to 0.998 | 0.822 to 0.822 | 0.985, 0.822 | 0.013 | 0.019 | 0.014 |
| Front screw of the flange that holds the coil under the Optimus Prime figure | 0.398, 0.12 | 0.396 to 0.401 | 0.115 to 0.124 | 0.402, 0.13 | 0.016 | 0.022 | 0.017 |
| Rear screw of the same flange | 0.399, 0.107 | 0.396 to 0.402 | 0.102 to 0.112 | 0.402, 0.116 | 0.015 | 0.021 | 0.016 |
| Middle of the winding of that coil, which the drawing does not show by itself | 0.454, 0.14 | 0.451 to 0.455 | 0.133 to 0.143 | not by itself | 0.008 | 0.023 | 0.013 |
| Left limit switch of the ramp motor | 0.486, 0.192 | 0.485 to 0.488 | 0.185 to 0.201 | 0.476, 0.193 | 0.015 | 0.028 | 0.017 |
| Right limit switch of the ramp motor | 0.602, 0.195 | 0.596 to 0.608 | 0.187 to 0.206 | 0.6, 0.194 | 0.012 | 0.017 | 0.013 |

The lamp behind Megatron is hidden or unlit on A, B and C; P and R show it lit. Photographs A, B and C show one machine, P is the factory flyer, and R shows another machine. The playfield windows between the slingshots were read with low confidence on P, where the artwork hides their outlines, and are not used as controls there. Two further photographs were read and left out: on one the left ramp dome lay 80 pixels from its place and the lamp behind Megatron could not be told from a glare, and the other shows only ten inserts, too few for a camera. The low-confidence read of the Allspark cube on P is left out as well. With the first of the two photographs that were left out, the lamp would lie 0.014 further to the front.

## Assemblies drawn on two factory drawings

A second drawing, of the playfield bottom, shows some of the assemblies that were measured on another drawing. It belongs to the Limited Edition, whose board and lower playfield agree with the Pro's. The trough and the ball trap were measured on the lighting diagram, which repeats the same artwork, so for these two the comparison is a second reading and not a second source.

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

- switch 10: The position is the table's gate. On two photographs the wire lies near it, but two readers read it too far apart to hold the place, so the position stays observed.
- switch 14: The position is the table's gate. On three photographs the wire lies near it, but two readers read it too far apart to hold the place, so the position stays observed.
- switch 18: The four balls lie along the trough that the factory wiring drawing shows from below; this position is a projection, one ball diameter from the next along its axis, with an uncertainty of about 0.03. The switch drawing prints one callout for switches 18 to 22.
- switch 19: The four balls lie along the trough that the factory wiring drawing shows from below; this position is a projection, one ball diameter from the next along its axis, with an uncertainty of about 0.03. The switch drawing prints one callout for switches 18 to 22.
- switch 20: The four balls lie along the trough that the factory wiring drawing shows from below; this position is a projection, one ball diameter from the next along its axis, with an uncertainty of about 0.03. The switch drawing prints one callout for switches 18 to 22.
- switch 21: The four balls lie along the trough that the factory wiring drawing shows from below; this position is a projection, one ball diameter from the next along its axis, with an uncertainty of about 0.03. The switch drawing prints one callout for switches 18 to 22.
- switch 22: No source shows the contact itself. The position is the table's, a projection onto the exit of the trough that the drawing of the playfield bottom shows there; the uncertainty is about 0.04.
- switch 38: The factory wiring drawing shows the ball trap from below but none of its five contacts. The position is a projection: the contacts are spread evenly from the exit of the trap to its closed front end, with an uncertainty of about 0.03; the trap slopes, so the balls lie closer together in this view than their diameter.
- switch 39: The factory wiring drawing shows the ball trap from below but none of its five contacts. The position is a projection: the contacts are spread evenly from the exit of the trap to its closed front end, with an uncertainty of about 0.03; the trap slopes, so the balls lie closer together in this view than their diameter.
- switch 40: The factory wiring drawing shows the ball trap from below but none of its five contacts. The position is a projection: the contacts are spread evenly from the exit of the trap to its closed front end, with an uncertainty of about 0.03; the trap slopes, so the balls lie closer together in this view than their diameter.
- switch 41: The factory wiring drawing shows the ball trap from below but none of its five contacts. The position is a projection: the contacts are spread evenly from the exit of the trap to its closed front end, with an uncertainty of about 0.03; the trap slopes, so the balls lie closer together in this view than their diameter.
- switch 42: The factory wiring drawing shows the ball trap from below but none of its five contacts. The position is a projection: the contacts are spread evenly from the exit of the trap to its closed front end, with an uncertainty of about 0.03; the trap slopes, so the balls lie closer together in this view than their diameter.
- switch 43: The ramp motor carries a limit switch on each side. Photographs of the underside place the left one at 0.486, 0.192 and the right one at 0.602, 0.195, below the board. Their wires do not tell which is the upper and which the lower limit, so both positions are a projection onto the point between the two switches, with an uncertainty of about 0.06.
- switch 44: The ramp motor carries a limit switch on each side. Photographs of the underside place the left one at 0.486, 0.192 and the right one at 0.602, 0.195, below the board. Their wires do not tell which is the upper and which the lower limit, so both positions are a projection onto the point between the two switches, with an uncertainty of about 0.06.
- switch 51: The target is the figure's left leg. The position is the centre of the table's target, a wall across the front of the figure; it is a projection onto the figure, with an uncertainty of about 0.05 across the playfield. Three photographs show the figure's chest near it but not the target, and two readers read the chest too far apart to hold the place, so the position stays observed.
- switch 81: The contact sits on the flipper mechanism; the position is a projection onto the bat's pivot.
- switch 83: The contact sits on the flipper mechanism; the position is a projection onto the bat's pivot.
- output 1: The position is the table's. The drawing of the playfield bottom shows the exit of the trough, where the kicker works, 0.02 from it.
- output 2: The coil of the launcher at the lower end of the shooter lane, on the drawing of the playfield bottom. Photographs of the underside show the foot plate beside it within 0.02 of its drawn place. The coil drawing prints the number 0.03 nearer the player, on the same launcher.
- output 12: The coil sits under the board on the side of the figure's right foot, which is the left one as the player sees it, and pushes a metal plate on the foot upwards, which rocks the figure back. The position is the middle of its winding, measured on two photographs of the underside. The two screws of its flange lie within 0.022 of their marks on the drawing of the playfield bottom, whose parts list calls it a 30 degree eject assembly for Optimus.
- output 13: The coil under the playfield, on the drawing of the playfield bottom. Photographs of the underside show the bracket over it within 0.01 of the drawn place. The coil drawing prints the number on the same assembly.
- output 14: The coil under the playfield, on the drawing of the playfield bottom. Photographs of the underside show the bracket over it within 0.01 of the drawn place. The coil drawing prints the number on the same assembly.
- output 15: The position is a projection onto the bat's pivot, where the coil acts. The coil itself hangs under the playfield beside it, at about 0.17, 0.86.
- output 16: The position is a projection onto the bat's pivot, where the coil acts. The coil itself hangs under the playfield beside it, at about 0.70, 0.82.
- output 17: The lamp behind the Decepticon emblem that is cut out of the left ramp. No photograph shows the bulb: the position is the table's light, a projection with an uncertainty of about 0.04, and stays observed. An opening for the wires lies 0.02 from it.
- output 18: The red dome beside the left ramp. The position is the table's dome; two photographs of one machine show the dome 0.015 from it, but do not hold it within the limit with every lens, so the position stays observed.
- output 19: The table's light, the drilled hole of the bare playfield and a lit opening on the photograph of the underside agree within 0.03.
- output 20: A chrome cone reflector on a clear post beside the entrance of the right ramp, pointed left at Bumblebee; the bulb is dark on photographs that show the general illumination lit. The position is the centre of the reflector's front rim, placed from two photographs about 0.18 of the playfield width above the surface; the bulb sits deeper in the cone, to the right of it. The table lights the car at 0.781, 0.187 instead, and the drawing's box lies in the right-hand channel at 0.90, 0.28 with no part under it. A second reader could not make out the reflector with confidence, so the position stays observed.
- output 23: The red dome at the rear right. The position is the table's dome; three photographs show the dome 0.026 from it, but do not hold it within the limit with every lens and read, so the position stays observed.
- output 25: A flasher under the OPTIMUS PRIME CHALLENGE insert, which it shares with lamp 59. The position is the centre of the insert, 0.002 from its place on the scan of the bare board: a projection, since the photographs of the undersides show two bulb holders there and do not tell which is the flasher.
- output 26: The dome over the left slingshot. The table's script drives the right-hand dome from output 26 and the left-hand one from output 27; the chart, the location drawing and both labels say the reverse, so the position follows the manual.
- output 27: The dome over the right slingshot. The table's script drives the left-hand dome from output 27; the chart, the location drawing and both labels say the reverse, so the position follows the manual.
- output 28: A single lamp directly behind the Megatron figure, which lights the back of it. Placed on the factory flyer and on a photograph of another machine, which both show it lit, about 0.17 of the playfield width above the surface; its holder is not visible, and the uncertainty is about 0.03. The coil drawing prints the label 0.04 to the left of it. The table's own light for this output is a pool on the playfield in front of the figure.
- output 30: The relay's own position is not documented: the drawing's box stands clear of any part at 0.67, 0.23. The position is a projection onto the ramp motor that the relay switches, between its two limit switches.
- output 31: No photograph shows this bulb. The position is the table's light beside the figure: a projection with an uncertainty of about 0.05, which stays observed. The box of the coil drawing lies 0.02 from it but has no leader to a part. The board has an opening there; on the photographed undersides no flasher holder can be told in it.
- lamp 53: The upper right bulb of the sign beside the right orbit, a red #555; placed from three photographs because the table's light is a pool under the sign.
- lamp 55: The left bulb of the sign beside the right orbit; placed from three photographs because the table's light is a pool under the sign.
- lamp 57: A red #555 bulb at the exit of the ball trap, under the figure's platform. The position is the table's light, a projection with an uncertainty of about 0.03: the photograph of the underside shows a lit holder with a red glow 0.012 from it, beside a second red opening, and does not tell which bulb is this lamp.
- lamp 58: The light at the top of the figure. The position is the figure's head, measured on two photographs, which do not show the lamp itself, so this is a projection onto the figure. On the Limited Edition the bulb stands on a plate behind the figure (PDF page 26). The table's light is a glow on the playfield 0.03 from it.
- public GI 0, back panel: The six bulbs stand on the panel, just behind the rear edge; x comes from the table and y is set to 0.

## Promotion decision

partial: 14 positions stay observed (see unresolved_geometry). Every other used or optional playfield device has a position confirmed on a factory drawing or on photographs of the Pro, or a disclosed projection onto its own assembly; every other device has a controlled not-applicable record.
