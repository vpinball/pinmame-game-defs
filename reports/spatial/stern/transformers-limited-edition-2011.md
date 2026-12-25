# Transformers Limited Edition (Stern, 2011) spatial audit

No table of the Limited Edition exists. The Pro table (SHA-256 `e33eea31994e327bc11dec5348e66618f7713486680e302f3e87a7cbdde67469`, playfield 952 by 2164 units) is a ruler for the scan and the drawings of the Limited Edition; no position comes from it. 154 devices have 194 placements; 73 devices have a `not_applicable` record.

## Why the ruler holds

- Board scan: 16 objects of the Pro table lie on the holes and inserts of the Limited Edition's own board; each is predicted within 0.0031 when it is left out.
- Assembly drawing, PDF page 46: the four corners of its outline alone predict 21 inserts, slots, flippers and a bumper within 0.0047 (limit 0.015).
- Drawing of the playfield bottom, PDF page 48: 21 controls, 0.0211 at most when one is left out.

## Drawing callout check

A placement is validated when its own callout on the factory location drawing (each callout paired with at most one placement of its label, nearest first) lands within 0.07 normalized of it under two least-squares fits of that page: one on independently read controls (jet-bumper caps and flipper pivots, or another crisp mechanism feature where balloons hide a pivot), and one, measured leave-one-out, on the page's other callout reads, from which any read beyond the limit is dropped. Placements without such a read keep their table status. Placements measured on a drawing are never checked against it. It validates 71 of the 71 placements it checks ([seed](../../../tools/seeds/stern/transformers-limited-edition-2011-callouts.json)).

A label in a box, or one that stands clear of any part, confirms nothing by itself. Each of those placements needs the check named here:

| Placement | Why the callout does not settle it | Check | Against | Offset |
| --- | --- | --- | --- | --- |
| `switch.energon-left-target.sensor` | Its label is a box set aside in free space, or stands clear of the part. | photographs | sw2, 4 photographs | 0.002 |
| `switch.energon-center-target.sensor` | Its label is a box set aside in free space, or stands clear of the part. | photographs | p46.energon-centre-target, 2 photographs | 0.011 |
| `switch.left-ramp-entrance.sensor` | Its label is a box set aside in free space, or stands clear of the part. | photographs | p46.left-ramp-entrance-flap, 6 photographs | 0.005 |
| `switch.left-ramp-exit.sensor` | Its label is a box set aside in free space, or stands clear of the part. | photographs | p46.left-ramp-exit-gate, 4 photographs | 0.007 |
| `switch.right-ramp-exit.sensor` | Its label is a box set aside in free space, or stands clear of the part. | photographs | p46.right-ramp-exit-gate, 4 photographs | 0.013 |
| `switch.left-ramp-entrance-top.sensor` | Its label is a box set aside in free space, or stands clear of the part. | photographs | p46.left-side-ramp-right-wall, 4 photographs | 0.016 |
| `switch.megatron-drop-target.sensor` | Its label is a box set aside in free space, or stands clear of the part. | photographs | p46.drop-target, 2 photographs | 0.017 |
| `device.left-ramp-flasher.emitter` | Its label is a box set aside in free space, or stands clear of the part. | photographs | p46.left-side-ramp-left-wall, 4 photographs | 0.013 |
| `device.right-ramp-flasher.emitter` | Its label is a box set aside in free space, or stands clear of the part. | photographs | 3 photographs |  |
| `device.backpanel-right-flasher.emitter` | Its label is a box set aside in free space, or stands clear of the part. | photographs | 3 photographs |  |
| `device.megatron-flasher.emitter` | Its label is a box set aside in free space, or stands clear of the part. | photographs | 5 photographs |  |
| `device.bumblebee-flasher.emitter` | Its label is a box set aside in free space, or stands clear of the part. | photographs | p46.car, 2 photographs | 0.008 |
| `device.allspark-flasher.emitter` | Its label is a box set aside in free space, or stands clear of the part. | photographs | Flasherbase6, 4 photographs | 0.02 |
| `lamp.special-74.emitter` | Its label is a box set aside in free space, or stands clear of the part. | photographs | 3 photographs |  |
| `lamp.extra-ball-75.emitter` | Its label is a box set aside in free space, or stands clear of the part. | photographs | 4 photographs |  |
| `switch.right-orbit-spinner.sensor` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p61 label 34 | 0.012 |
| `switch.right-ramp-entrance.sensor` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p61 label 35 | 0.039 |
| `device.megatron-lock-eject.effect` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p64 label 3 | 0.003 |
| `device.left-orbit-gate.effect` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p64 label 4 | 0.004 |
| `device.right-orbit-gate.effect` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p64 label 5 | 0.001 |
| `device.ironhide-mini-playfield-control-gate.effect` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p64 label 12 | 0.003 |
| `device.decepticon-flasher.emitter` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p64 label 17 | 0.038 |
| `device.center-lane-arrow-flasher.emitter` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p64 label 25 | 0.023 |
| `device.slingshot-flasher.emitter.left` | Its label is a box set aside in free space, or stands clear of the part. | photographs | the assembly drawing, 4 photographs | 0.007 |
| `device.slingshot-flasher.emitter.right` | Its label is a box set aside in free space, or stands clear of the part. | photographs | the assembly drawing, 3 photographs | 0.004 |
| `lamp.right-outlane-27.emitter` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p66 label 27 | 0.004 |
| `lamp.right-return-lane-28.emitter` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p66 label 28 | 0.001 |
| `lamp.sentinel-prime-31.emitter` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p66 label 31 | 0.004 |
| `lamp.left-outlane-61.emitter` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p66 label 61 | 0.005 |
| `lamp.left-return-lane-62.emitter` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p66 label 62 | 0.005 |
| `lamp.top-lane-purple-top-69.emitter` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p66 label 69 | 0.0 |
| `lamp.top-lane-purple-bottom-70.emitter` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p66 label 70 | 0.001 |
| `lamp.top-lane-red-top-71.emitter` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p66 label 71 | 0.003 |
| `lamp.top-lane-red-bottom-72.emitter` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p66 label 72 | 0.003 |
| `switch.right-two-bank-bottom-target.sensor` | The place was read on a drawing or on the scan; a second source checks it. | place | table sw37 | 0.009 |
| `switch.right-two-bank-top-target.sensor` | The place was read on a drawing or on the scan; a second source checks it. | place | table sw50 | 0.012 |
| `device.auto-launch.effect` | Its label shows the assembly only. The drawing of the playfield bottom and photographs of a Pro's underside show the part. | underside | the drawing of the playfield bottom, 2 photographs | 0.019 |
| `device.left-slingshot.effect` | Its label shows the assembly only. The drawing of the playfield bottom and photographs of a Pro's underside show the part. | underside | the drawing of the playfield bottom, 2 photographs | 0.006 |
| `device.right-slingshot.effect` | Its label shows the assembly only. The drawing of the playfield bottom and photographs of a Pro's underside show the part. | underside | the drawing of the playfield bottom, 2 photographs | 0.005 |
| `device.optimus-prime-bash-solenoid.effect` | Its label shows the assembly only. The drawing of the playfield bottom and photographs of a Pro's underside show the part. | underside | the drawing of the playfield bottom, 2 photographs | 0.023 |
| `device.optimus-prime-flasher.emitter.rear` | The place was read on a drawing or on the scan; a second source checks it. | place | board opening-optimus-rear | 0.031 |
| `device.optimus-prime-flasher.emitter.front` | The place was read on a drawing or on the scan; a second source checks it. | place | board opening-optimus-front | 0.016 |
| `switch.left-slingshot.sensor.upper` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p61 label 26 | 0.035 |
| `switch.left-slingshot.sensor.lower` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p61 label 26 | 0.054 |
| `switch.right-slingshot.sensor.upper` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p61 label 27 | 0.05 |
| `switch.right-slingshot.sensor.lower` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p61 label 27 | 0.058 |
| `device.starscream-platform-motor.effect` | The label is a box in free space; the drawing of the playfield bottom shows the part under its item number. | named | item 39 of PDF page 47, MOTORIZED ASSEMBLY-STARSCREAM |  |
| `device.starscream-motor-direction-relay.effect` | The label is a box in free space; the drawing of the playfield bottom shows the part under its item number. | named | item 31 of PDF page 47, 511-6970-00, which PDF page 118 names DISK DIR RELAY ASSY |  |
| `device.trough-up-kicker.effect` | The place was read on a drawing or on the scan; a second source checks it. | place | table BallRelease | 0.032 |
| `switch.trough-jam.sensor` | The place was read on a drawing or on the scan; a second source checks it. | place | table BallRelease | 0.032 |
| `switch.trough-1-right.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.trough-2.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.trough-3.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.trough-4-left.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.megatron-lock-jam.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.megatron-lock-1.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.megatron-lock-2.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.megatron-lock-3.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.megatron-lock-4.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.optimus-ramp-up.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.optimus-ramp-down.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.megatron-down.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.megatron-up.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.optimus-prime-target.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.starscream-target.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.ironhide-mini-playfield-opto-1.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.ironhide-mini-playfield-opto-2.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.ironhide-mini-playfield-opto-3.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.ironhide-mini-playfield-opto-4.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.starscream-left-limit.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.starscream-right-limit.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.left-flipper-end-of-stroke.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.right-flipper-end-of-stroke.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `device.megatron-drop-target-down.effect` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `device.megatron-drop-target-up.effect` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `device.left-flipper.effect` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `device.right-flipper.effect` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `device.megatron-figure-motor-relay.effect` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `device.optimus-prime-ramp-motor-relay.effect` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `device.megatron-cannon-recoil.effect` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `device.ironhide-mini-playfield-left.effect` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `device.ironhide-mini-playfield-right.effect` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `lamp.megatron-top-48.emitter` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `lamp.ironhide-mini-playfield-1-59.emitter` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `lamp.ironhide-mini-playfield-2-58.emitter` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `lamp.ironhide-mini-playfield-3-57.emitter` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |

## Parts above the playfield

Six photographs by owners of the machine. The controls of each camera are points of the playfield artwork that the photograph shares with the scan of the board. Parts with an object of the table (`Flasherbase6`, `sw…`) or a part of the assembly drawing (`p46.…`) check the fit, with a limit of 0.07; the others are measured inside the ground that those cover.

| Photograph | Controls | Largest control error in pixels |
| --- | --- | --- |
| B | 32 | 3.6 |
| C | 32 | 2.4 |
| D | 32 | 3.4 |
| E | 33 | 2.2 |
| F | 34 | 2.2 |
| G | 34 | 2.4 |

| Part | x, y | Height above the playfield | Photographs | Largest distance between the reads and the part, pixels | Compared with | Offset |
| --- | --- | --- | --- | --- | --- | --- |
| energon-left-target | 0.334, 0.405 | 28 | 4 | 7.3 | sw2 | 0.002 |
| energon-centre-target | 0.456, 0.391 | 40 | 2 | 1.6 | p46.energon-centre-target | 0.011 |
| energon-right-target | 0.797, 0.361 | 32 | 3 | 4.1 | sw46 | 0.013 |
| bumblebee-target | 0.696, 0.114 | 28 | 3 | 7.4 | p46.bumblebee-target | 0.012 |
| left-ramp-gate | 0.26, 0.403 | 74 | 6 | 13.5 | p46.left-ramp-entrance-flap | 0.005 |
| right-ramp-gate | 0.756, 0.32 | 77 | 5 | 7.5 | p46.right-ramp-entrance-flap | 0.023 |
| left-ramp-exit-gate | 0.074, 0.348 | 153 | 4 | 13.8 | p46.left-ramp-exit-gate | 0.007 |
| right-ramp-exit-gate | 0.88, 0.31 | 183 | 4 | 6.3 | p46.right-ramp-exit-gate | 0.013 |
| spinner | 0.809, 0.444 | 72 | 5 | 11.7 | sw34 | 0.042 |
| left-ramp-opto | 0.188, 0.187 | 141 | 4 | 2.6 | p46.left-side-ramp-right-wall | 0.016 |
| drop-target | 0.423, 0.433 | 37 | 2 | 1.5 | p46.drop-target | 0.017 |
| optimus-chest | 0.544, 0.152 | 215 | 4 | 4.2 | sw51 | 0.017 |
| starscream-target | 0.146, 0.026 | 172 | 5 | 9.7 | p46.starscream-platform | 0.059 |
| mini-gate-box | 0.81, 0.18 | 219 | 2 | 1.4 | p46.mini-gate-box | 0.004 |
| mini-post-rear-left | 0.693, 0.061 | 157 | 4 | 8.2 | p46.mini-post-rear-left | 0.003 |
| mini-post-rear-right | 0.913, 0.069 | 165 | 4 | 8.1 | p46.mini-post-rear-right | 0.013 |
| mini-post-front-left | 0.754, 0.172 | 163 | 5 | 3.7 | p46.mini-post-front-left | 0.002 |
| mini-post-front-right | 0.867, 0.172 | 163 | 5 | 8.5 | p46.mini-post-front-right | 0.002 |
| left-ramp-emblem | 0.223, 0.349 | 38 | 5 | 5.9 | p46.decepticon-emblem | 0.012 |
| right-ramp-emblem | 0.761, 0.306 | 31 | 3 | 3.2 | measured |  |
| left-ramp-reflector | 0.088, 0.18 | 183 | 4 | 14.7 | p46.left-side-ramp-left-wall | 0.013 |
| car-bulb | 0.672, 0.276 | 78 | 2 | 5.7 | p46.car | 0.008 |
| megatron-dome | 0.283, 0.331 | 175 | 5 | 9.2 | measured |  |
| megatron-head | 0.451, 0.342 | 244 | 2 | 8.9 | measured |  |
| megatron-lamp | 0.41, 0.308 | 244 | 1 | 0.0 | height of megatron-head |  |
| allspark-cube | 0.101, 0.436 | 184 | 4 | 9.0 | Flasherbase6 | 0.02 |
| cannon-muzzle | 0.407, 0.403 | 143 | 4 | 5.7 | p46.cannon-muzzle | 0.044 |
| sign-special | 0.84, 0.455 | 158 | 3 | 6.4 | measured |  |
| sign-extra-ball | 0.775, 0.45 | 166 | 4 | 6.1 | measured |  |
| lane-bulb | 0.619, 0.284 | 55 | 4 | 4.9 | measured |  |
| back-panel-dome | 0.813, 0.0 | 291 | 3 | 7.2 | rear edge | 0.003 |
| back-panel-bulb-2 | 0.309, 0.0 | 325 | 3 | 10.5 | rear edge | 0.02 |
| back-panel-bulb-3 | 0.436, 0.0 | 326 | 3 | 4.6 | rear edge | 0.022 |
| back-panel-bulb-4 | 0.564, 0.0 | 328 | 3 | 4.0 | rear edge | 0.019 |
| back-panel-bulb-5 | 0.693, 0.0 | 325 | 3 | 5.0 | rear edge | 0.018 |

Reads that were found and left out: the cannon muzzle on C and E, where the cannon points a little elsewhere than on the other four; the head of the figure on C, E and G, whose owners have fitted another figure than the original, and a white part of that figure on C and G that was read as its lamp; the right end of the right ramp gate on C, which a post hides; and the dome behind Megatron on E, where a ramp covers it. The post of the reflector is compared with the nearest point of the ramp wall that the assembly drawing shows beside it, which tests its distance from that wall only. The Starscream target is compared with the centre of the platform that carries it, not with a drawing of the target.

## Ironhide mini-playfield

A photograph from above is fitted by six posts of the mini-playfield that the assembly drawing also shows; two posts left out are predicted within 0.0018. Four small openings lie at 0.812, 0.069, 0.814, 0.094, 0.813, 0.119, 0.814, 0.143 and three groups of light-emitting diodes at 0.809, 0.081, 0.813, 0.109, 0.813, 0.135.

## Back panel

The assembly drawing shows six bulb holes in an even row. The published places of the bulbs 2 to 5 come from three photographs of two machines; each is predicted within 0.0029 by the drawing and the other three. The row puts the bulbs 1 and 6 at x 0.181 and 0.82; the drawing shows the sixth above the red dome, which the photographs place 0.007 from it.

The photographs below test these places. Each camera is fitted with 6 lenses, because artwork on the flat board fixes a lens only loosely. A light is validated when the two photographs of machine 1 hold it within 0.02 along the panel and within 0.03 of the rear edge, whatever the lens and with the read error at its worst, and when all other sources agree within 0.02: one photograph each of the machines 2 and 3, for any depth within 0.03 of the rear edge, and the drawing. The drawing gives the holes as shares of the printed sheet, which stands centred on the board; its width is taken from 0.848 of the board's, the least that its right end on two photographs of machine 2 allows, to the whole board's. That end was read once.

| Photograph | Machine | Shows | Controls | Root mean square in pixels |
| --- | --- | --- | --- | --- |
| H | 2 | Sale advertisement 182912, machine 2, from the front | 25 | 1.2 |
| J | 2 | The same machine from the front left and nearer | 25 | 1.3 |
| K | 3 | Sale advertisement 186397, machine 3, without the glass | 26 | 1.3 |
| L | 3 | The same machine from farther away, with the whole back panel | 25 | 0.8 |
| C | 1 | Owner's photograph, machine 1: the rear of the playfield with the back panel | 42 | 1.5 |
| G | 1 | The same machine, taken two weeks later from another height | 25 | 2.1 |
| F | 4 | Owner's photograph of machine 4 | 34 | 1.2 |

| Light | Published x | Photographs | Farthest along the panel, all lenses and read error | Depth range (y) | Lines of sight miss by, pixels | Holds |
| --- | --- | --- | --- | --- | --- | --- |
| `gi.master.emitter.g2` | 0.309 | machine 1 | 0.011 | -0.031 to -0.007 | 9.1 | no |
| `gi.master.emitter.g2` | 0.309 | machine 2 | 0.015 | -0.086 to 0.085 | 3.6 | no |
| `gi.master.emitter.g3` | 0.436 | machine 1 | 0.008 | -0.029 to -0.01 | 9.8 | yes |
| `gi.master.emitter.g3` | 0.436 | machine 2 | 0.016 | -0.07 to 0.071 | 8.9 | no |
| `gi.master.emitter.g4` | 0.564 | machine 1 | 0.008 | -0.026 to -0.012 | 9.5 | yes |
| `gi.master.emitter.g4` | 0.564 | machine 2 | 0.021 | -0.042 to 0.065 | 10.7 | no |
| `gi.master.emitter.g5` | 0.693 | machine 1 | 0.011 | -0.028 to -0.017 | 10.4 | yes |
| `gi.master.emitter.g5` | 0.693 | machine 2 | 0.029 | -0.027 to 0.055 | 14.2 | no |
| `gi.master.emitter.g6` | 0.82 | machine 2 | 0.032 | -0.004 to 0.042 | 18.7 | no |
| `device.backpanel-right-flasher.emitter` | 0.813 | machine 2 | 0.023 | -0.008 to 0.037 | 14.1 | no |

| Light | Published x | Photograph H alone, x | Photograph L alone, x | Drawing, x | Validated |
| --- | --- | --- | --- | --- | --- |
| `gi.master.emitter.g2` | 0.309 | 0.302 to 0.32 | 0.307 to 0.319 | 0.294 to 0.325 | no |
| `gi.master.emitter.g3` | 0.436 | 0.436 to 0.44 | 0.434 to 0.438 | 0.432 to 0.443 | yes |
| `gi.master.emitter.g4` | 0.564 | 0.557 to 0.566 | 0.559 to 0.566 | 0.559 to 0.569 | yes |
| `gi.master.emitter.g5` | 0.693 | 0.675 to 0.7 | 0.679 to 0.696 | 0.675 to 0.706 | yes |
| `gi.master.emitter.g6` | 0.82 | 0.791 to 0.827 | 0.799 to 0.825 | 0.791 to 0.843 | no |
| `device.backpanel-right-flasher.emitter` | 0.813 | 0.795 to 0.83 | 0.8 to 0.827 |  | no |

The two photographs of machine 2 were both taken from low in front, so they leave the depth open, and with it the place along the panel. Machine 1 was photographed once from low in front and once from beside the right rail and nearly twice as high, which holds both, although their lines of sight pass each other by the distance shown.

## Flasher caps of the slingshots

The middle of each cap's flat top on photographs of three machines, against its place on the assembly drawing:

| Cap | Photographs | Place on the photographs | Drawn | Farthest offset, all lenses | With the read error |
| --- | --- | --- | --- | --- | --- |
| `device.slingshot-flasher.emitter.left` | 4 | 0.181, 0.724 | 0.182, 0.725 | 0.002 | 0.007 |
| `device.slingshot-flasher.emitter.right` | 3 | 0.734, 0.724 | 0.732, 0.725 | 0.003 | 0.004 |

Two readers read the bulbs, the dome and the flasher caps on enlarged crops, each without the other's reads, the drawings or the definition. A bulb is the middle of its glass at the lower edge, the dome the middle of its base ring, a cap the point of its flat top where the rays meet. The controls of the cameras are features that a matching program found on the photograph and on the scan of the bare board, one for each field of an even grid over the board, picked without regard to how well they fit; those of photograph F are the artwork points of the camera seed.

## Coils under the playfield

Three photographs of the underside of a Pro, fitted to the holes of the Limited Edition's own board, against the drawing of the playfield bottom (PDF page 48). The Transformers Pro report describes the method. The last column gives the largest distance from the drawing with every lens and with the readers' largest disagreement; the limit is 0.03. The winding is not drawn by itself, so it is compared with its own middle place.

| Part | x, y | Drawn | Farthest offset |
| --- | --- | --- | --- |
| Rivet on the bracket over the coil of the left slingshot | 0.299, 0.715 | 0.303, 0.716 | 0.006 |
| Rivet on the bracket over the coil of the right slingshot | 0.609, 0.719 | 0.609, 0.72 | 0.005 |
| Rear left screw of the foot plate of the auto launcher's coil | 0.926, 0.82 | 0.919, 0.822 | 0.01 |
| Rear right screw of the same foot plate | 0.997, 0.822 | 0.985, 0.822 | 0.019 |
| Front screw of the flange that holds the coil under the Optimus Prime figure | 0.398, 0.12 | 0.402, 0.13 | 0.022 |
| Rear screw of the same flange | 0.399, 0.107 | 0.402, 0.116 | 0.021 |
| Middle of the winding of that coil, which the drawing does not show by itself | 0.454, 0.14 | not by itself | 0.023 |

## General-illumination sockets

The limit is 0.03. The holes of the board place the sockets, and the drawing of the playfield bottom shows a socket in them. The four sockets in the slingshot openings are not on that drawing; a photographed underside of a Pro shows them.

| Socket | x, y | Placed by | Bottom drawing offset | Underside offset | Surrounded fit | Beyond the controls |
| --- | --- | --- | --- | --- | --- | --- |
| b1 | 0.583, 0.015 | board hole | 0.001 | 0.009 |  | board 0.161, underside 0.263 |
| b2 | 0.699, 0.024 | board hole | 0.0 | 0.015 |  | board 0.189, underside 0.347 |
| b3 | 0.887, 0.027 | board hole | 0.003 | 0.021 |  | board 0.247, underside 0.49 |
| b4 | 0.936, 0.071 | board hole | 0.002 | 0.022 |  | board 0.222, underside 0.5 |
| b5 | 0.169, 0.073 | board hole | 0.002 | 0.005 |  | underside 0.045 |
| b6 | 0.259, 0.076 | board hole | 0.003 | 0.01 |  | board 0.007, underside 0.009 |
| b7 | 0.349, 0.087 | board hole | 0.002 | 0.008 |  | board 0.017, underside 0.037 |
| b8 | 0.881, 0.148 | board hole | 0.003 | 0.027 |  | board 0.13, underside 0.409 |
| b9 | 0.863, 0.218 | board hole | 0.004 | 0.027 |  | board 0.059, underside 0.351 |
| b10 | 0.836, 0.268 | board hole | 0.004 | 0.026 |  | board 0.002, underside 0.298 |
| y1 | 0.048, 0.372 | board hole | 0.005 | 0.019 |  | board 0.012, underside 0.127 |
| y2 | 0.045, 0.548 | board hole | 0.004 | 0.017 |  | board 0.013, underside 0.107 |
| y3 | 0.071, 0.6 | board hole | 0.004 | 0.013 |  | underside 0.076 |
| y4 | 0.188, 0.7 | table object gi43 |  | 0.006 | 0.005 |  |
| y5 | 0.231, 0.762 | table object gi41 |  | 0.004 | 0.006 |  |
| y6 | 0.154, 0.799 | board hole | 0.003 |  |  | board 0.005 |
| y7 | 0.22, 0.82 | board hole | 0.003 |  |  | board 0.002 |
| v1 | 0.897, 0.503 | board hole | 0.005 | 0.01 |  | board 0.051, underside 0.196 |
| v2 | 0.897, 0.547 | board hole | 0.005 | 0.009 |  | board 0.05, underside 0.168 |
| v3 | 0.897, 0.591 | board hole | 0.004 | 0.009 |  | board 0.048, underside 0.139 |
| v4 | 0.897, 0.635 | board hole | 0.004 | 0.004 |  | board 0.047, underside 0.111 |
| v5 | 0.897, 0.68 | board hole | 0.002 | 0.013 |  | board 0.045, underside 0.083 |
| v6 | 0.897, 0.724 | board hole | 0.002 | 0.002 |  | board 0.044, underside 0.055 |
| v7 | 0.897, 0.768 | board hole | 0.002 | 0.005 |  | board 0.044, underside 0.044 |
| v8 | 0.726, 0.702 | table object gi47 |  | 0.009 | 0.011 |  |
| v9 | 0.684, 0.763 | table object gi46 |  | 0.005 | 0.005 |  |
| v10 | 0.759, 0.8 | board hole | 0.002 |  |  | board 0.005 |
| v11 | 0.693, 0.82 | board hole | 0.002 |  |  | board 0.002 |
| v12 | 0.896, 0.458 | board hole | 0.004 |  |  | board 0.053 |
| v13 | 0.896, 0.414 | board hole | 0.004 |  |  | board 0.054 |
| device.right-side-flasher.emitter | 0.864, 0.524 | board hole | 0.004 | 0.015 |  | board 0.018, underside 0.156 |

## What places each device

| Placement | Read |
| --- | --- |
| `switch.bumblebee-target.sensor` | photo bumblebee-target |
| `switch.energon-left-target.sensor` | photo energon-left-target |
| `switch.allspark-left-eject.sensor` | board eject-left |
| `switch.left-ramp-entrance.sensor` | photo left-ramp-gate |
| `switch.left-orbit-bottom.sensor` | board slot-left-orbit-low |
| `switch.left-orbit-top.sensor` | board slot-left-orbit-rear |
| `switch.right-top-lane.sensor` | board slot-top-lane-right |
| `switch.left-top-lane.sensor` | board slot-top-lane-left |
| `switch.left-ramp-exit.sensor` | photo left-ramp-exit-gate |
| `switch.center-lane.sensor` | drawn centre-lane-slot |
| `switch.right-orbit.sensor` | board slot-right-orbit |
| `switch.right-ramp-back-door.sensor` | board slot-behind-megatron |
| `switch.trough-4-left.sensor` | point switch.trough-4-left |
| `switch.trough-3.sensor` | point switch.trough-3 |
| `switch.trough-2.sensor` | point switch.trough-2 |
| `switch.trough-1-right.sensor` | point switch.trough-1-right |
| `switch.trough-jam.sensor` | point drawn.trough-exit |
| `switch.shooter-lane.sensor` | board lane-slot |
| `switch.left-outlane.sensor` | board slot-left-outlane |
| `switch.left-return-lane.sensor` | board slot-left-return |
| `switch.left-slingshot.sensor.upper` | point switch.left-slingshot.upper |
| `switch.left-slingshot.sensor.lower` | point switch.left-slingshot.lower |
| `switch.right-slingshot.sensor.upper` | point switch.right-slingshot.upper |
| `switch.right-slingshot.sensor.lower` | point switch.right-slingshot.lower |
| `switch.right-return-lane.sensor` | board slot-right-return |
| `switch.right-outlane.sensor` | board slot-right-outlane |
| `switch.top-pop-bumper.sensor` | board bumper-1 |
| `switch.right-pop-bumper.sensor` | board bumper-2 |
| `switch.bottom-pop-bumper.sensor` | board bumper-3 |
| `switch.right-orbit-spinner.sensor` | photo spinner |
| `switch.right-ramp-entrance.sensor` | photo right-ramp-gate |
| `switch.right-two-bank-bottom-target.sensor` | measured switch.right-two-bank-bottom-target.sensor |
| `switch.megatron-lock-4.sensor` | point switch.megatron-lock-4 |
| `switch.megatron-lock-3.sensor` | point switch.megatron-lock-3 |
| `switch.megatron-lock-2.sensor` | point switch.megatron-lock-2 |
| `switch.megatron-lock-1.sensor` | point switch.megatron-lock-1 |
| `switch.megatron-lock-jam.sensor` | point switch.megatron-lock-jam |
| `switch.optimus-ramp-up.sensor` | point drawn.ramp-motor |
| `switch.optimus-ramp-down.sensor` | point drawn.ramp-motor |
| `switch.bumblebee-captive-ball.sensor` | board slot-centre-lane |
| `switch.energon-right-target.sensor` | photo energon-right-target |
| `switch.megatron-down.sensor` | point drawn.megatron-motor |
| `switch.megatron-up.sensor` | point drawn.megatron-motor |
| `switch.energon-center-target.sensor` | photo energon-centre-target |
| `switch.right-two-bank-top-target.sensor` | measured switch.right-two-bank-top-target.sensor |
| `switch.optimus-prime-target.sensor` | photo optimus-chest |
| `switch.right-ramp-exit.sensor` | photo right-ramp-exit-gate |
| `switch.starscream-target.sensor` | drawn starscream-platform |
| `switch.left-ramp-entrance-top.sensor` | photo left-ramp-opto |
| `switch.ironhide-mini-playfield-opto-3.sensor` | mini optos |
| `switch.ironhide-mini-playfield-opto-4.sensor` | mini optos |
| `switch.ironhide-mini-playfield-opto-2.sensor` | mini optos |
| `switch.ironhide-mini-playfield-opto-1.sensor` | mini optos |
| `switch.megatron-drop-target.sensor` | photo drop-target |
| `switch.starscream-left-limit.sensor` | point drawn.starscream-motor |
| `switch.starscream-right-limit.sensor` | point drawn.starscream-motor |
| `switch.left-flipper-end-of-stroke.sensor` | board flipper-hole-left |
| `switch.right-flipper-end-of-stroke.sensor` | board flipper-hole-right |
| `device.trough-up-kicker.effect` | point drawn.trough-exit |
| `device.auto-launch.effect` | point drawn.auto-launch-housing |
| `device.megatron-lock-eject.effect` | board megatron-opening |
| `device.left-orbit-gate.effect` | drawn left-orbit-gate |
| `device.right-orbit-gate.effect` | drawn right-orbit-gate |
| `device.megatron-drop-target-down.effect` | board opening-drop-target |
| `device.megatron-drop-target-up.effect` | board opening-drop-target |
| `device.top-pop-bumper.effect` | board bumper-1 |
| `device.right-pop-bumper.effect` | board bumper-2 |
| `device.bottom-pop-bumper.effect` | board bumper-3 |
| `device.ironhide-mini-playfield-control-gate.effect` | photo mini-gate-box |
| `device.left-slingshot.effect` | point drawn.left-slingshot-coil |
| `device.right-slingshot.effect` | point drawn.right-slingshot-coil |
| `device.left-flipper.effect` | board flipper-hole-left |
| `device.right-flipper.effect` | board flipper-hole-right |
| `device.decepticon-flasher.emitter` | photo left-ramp-emblem |
| `device.left-ramp-flasher.emitter` | photo left-ramp-reflector |
| `device.right-side-flasher.emitter` | socket device.right-side-flasher.emitter |
| `device.right-ramp-flasher.emitter` | photo right-ramp-emblem |
| `device.pop-bumper-flasher.emitter` | board bumper-art |
| `device.allspark-left-eject.effect` | board eject-left |
| `device.backpanel-right-flasher.emitter` | photo back-panel-dome |
| `device.center-lane-arrow-flasher.emitter` | board optimus-challenge |
| `device.megatron-figure-motor-relay.effect` | point drawn.megatron-motor |
| `device.slingshot-flasher.emitter.left` | drawn left-slingshot-dome |
| `device.slingshot-flasher.emitter.right` | drawn right-slingshot-dome |
| `device.megatron-flasher.emitter` | photo megatron-dome |
| `device.bumblebee-flasher.emitter` | photo car-bulb |
| `device.optimus-prime-ramp-motor-relay.effect` | point drawn.ramp-motor |
| `device.optimus-prime-flasher.emitter.rear` | measured device.optimus-prime-flasher.emitter.rear |
| `device.optimus-prime-flasher.emitter.front` | measured device.optimus-prime-flasher.emitter.front |
| `device.allspark-flasher.emitter` | photo allspark-cube |
| `device.starscream-platform-motor.effect` | point drawn.starscream-motor |
| `device.starscream-motor-direction-relay.effect` | point drawn.starscream-direction-relay |
| `device.megatron-cannon-recoil.effect` | photo cannon-muzzle |
| `device.optimus-prime-bash-solenoid.effect` | underside bash-coil-winding |
| `device.ironhide-mini-playfield-left.effect` | mini posts |
| `device.ironhide-mini-playfield-right.effect` | mini posts |
| `lamp.ratchet-17.emitter` | board ratchet |
| `lamp.mudflap-and-skids-18.emitter` | board mudflap-skids |
| `lamp.ironhide-19.emitter` | board ironhide |
| `lamp.bumblebee-20.emitter` | board bumblebee |
| `lamp.optimus-prime-21.emitter` | board optimus-prime |
| `lamp.megatron-22.emitter` | board megatron |
| `lamp.starscream-23.emitter` | board starscream |
| `lamp.shockwave-24.emitter` | board shockwave |
| `lamp.blackout-25.emitter` | board blackout |
| `lamp.devastator-26.emitter` | board devastator |
| `lamp.right-outlane-27.emitter` | board right-outlane |
| `lamp.right-return-lane-28.emitter` | board right-return-lane |
| `lamp.right-two-bank-bottom-29.emitter` | board mudflap |
| `lamp.right-two-bank-top-30.emitter` | board skids |
| `lamp.sentinel-prime-31.emitter` | board sentinel-prime |
| `lamp.shoot-again-and-roll-out-32.emitter` | board roll-out |
| `lamp.right-orbit-orange-33.emitter` | board arrow6-orange |
| `lamp.right-orbit-red-34.emitter` | board arrow6-red |
| `lamp.right-orbit-purple-35.emitter` | board arrow6-purple |
| `lamp.right-orbit-x-36.emitter` | board arrow6-x |
| `lamp.right-ramp-x-37.emitter` | board arrow5-x |
| `lamp.right-ramp-purple-38.emitter` | board arrow5-purple |
| `lamp.right-ramp-red-39.emitter` | board arrow5-red |
| `lamp.right-ramp-orange-40.emitter` | board arrow5-orange |
| `lamp.center-lane-x-41.emitter` | board arrow4-x |
| `lamp.center-lane-purple-42.emitter` | board arrow4-purple |
| `lamp.center-lane-red-43.emitter` | board arrow4-red |
| `lamp.center-lane-orange-44.emitter` | board arrow4-orange |
| `lamp.energon-right-45.emitter` | board target-light-right |
| `lamp.bumblebee-captive-ball-46.emitter` | board yellow-insert |
| `lamp.energon-center-47.emitter` | board target-light-centre |
| `lamp.megatron-top-48.emitter` | photo megatron-lamp |
| `lamp.allspark-orange-49.emitter` | board arrow1-orange |
| `lamp.allspark-red-50.emitter` | board arrow1-red |
| `lamp.allspark-purple-51.emitter` | board arrow1-purple |
| `lamp.allspark-x-52.emitter` | board arrow1-x |
| `lamp.left-ramp-x-53.emitter` | board arrow3-x |
| `lamp.left-ramp-purple-54.emitter` | board arrow3-purple |
| `lamp.left-ramp-red-55.emitter` | board arrow3-red |
| `lamp.left-ramp-orange-56.emitter` | board arrow3-orange |
| `lamp.ironhide-mini-playfield-3-57.emitter` | mini lamps |
| `lamp.ironhide-mini-playfield-2-58.emitter` | mini lamps |
| `lamp.ironhide-mini-playfield-1-59.emitter` | mini lamps |
| `lamp.left-outlane-61.emitter` | board left-outlane |
| `lamp.left-return-lane-62.emitter` | board left-return-lane |
| `lamp.energon-left-63.emitter` | board target-light-left |
| `lamp.challenge-megatron-64.emitter` | board challenge-megatron |
| `lamp.left-orbit-x-65.emitter` | board arrow2-x |
| `lamp.left-orbit-purple-66.emitter` | board arrow2-purple |
| `lamp.left-orbit-red-67.emitter` | board arrow2-red |
| `lamp.left-orbit-orange-68.emitter` | board arrow2-orange |
| `lamp.top-lane-purple-top-69.emitter` | board top-lane-left-far |
| `lamp.top-lane-purple-bottom-70.emitter` | board top-lane-left-near |
| `lamp.top-lane-red-top-71.emitter` | board top-lane-right-far |
| `lamp.top-lane-red-bottom-72.emitter` | board top-lane-right-near |
| `lamp.optimus-prime-challenge-73.emitter` | board optimus-challenge |
| `lamp.special-74.emitter` | photo sign-special |
| `lamp.extra-ball-75.emitter` | photo sign-extra-ball |
| `lamp.top-pop-bumper-77.emitter` | board bumper-1 |
| `lamp.bottom-pop-bumper-78.emitter` | board bumper-3 |
| `lamp.right-pop-bumper-79.emitter` | board bumper-2 |

## Projections

The published position of each of these devices stands for something else than the part itself:

- `switch.trough-4-left`: The four balls lie along the trough that the factory drawing of the playfield bottom shows; this position is a projection, one ball diameter from the next along its axis, with an uncertainty of about 0.03. The switch drawing prints one box for switches 18 to 22.
- `switch.trough-3`: The four balls lie along the trough that the factory drawing of the playfield bottom shows; this position is a projection, one ball diameter from the next along its axis, with an uncertainty of about 0.03. The switch drawing prints one box for switches 18 to 22.
- `switch.trough-2`: The four balls lie along the trough that the factory drawing of the playfield bottom shows; this position is a projection, one ball diameter from the next along its axis, with an uncertainty of about 0.03. The switch drawing prints one box for switches 18 to 22.
- `switch.trough-1-right`: The four balls lie along the trough that the factory drawing of the playfield bottom shows; this position is a projection, one ball diameter from the next along its axis, with an uncertainty of about 0.03. The switch drawing prints one box for switches 18 to 22.
- `switch.megatron-lock-4`: The drawing of the playfield bottom shows the ball trap but none of its five contacts. The position is a projection: the contacts are spread evenly from the exit of the trap to its closed front end, with an uncertainty of about 0.03; the trap slopes, so the balls lie closer together in this view than their diameter.
- `switch.megatron-lock-3`: The drawing of the playfield bottom shows the ball trap but none of its five contacts. The position is a projection: the contacts are spread evenly from the exit of the trap to its closed front end, with an uncertainty of about 0.03; the trap slopes, so the balls lie closer together in this view than their diameter.
- `switch.megatron-lock-2`: The drawing of the playfield bottom shows the ball trap but none of its five contacts. The position is a projection: the contacts are spread evenly from the exit of the trap to its closed front end, with an uncertainty of about 0.03; the trap slopes, so the balls lie closer together in this view than their diameter.
- `switch.megatron-lock-1`: The drawing of the playfield bottom shows the ball trap but none of its five contacts. The position is a projection: the contacts are spread evenly from the exit of the trap to its closed front end, with an uncertainty of about 0.03; the trap slopes, so the balls lie closer together in this view than their diameter.
- `switch.megatron-lock-jam`: The drawing of the playfield bottom shows the ball trap but none of its five contacts. The position is a projection: the contacts are spread evenly from the exit of the trap to its closed front end, with an uncertainty of about 0.03; the trap slopes, so the balls lie closer together in this view than their diameter.
- `switch.optimus-ramp-up`: The end switch sits on the motor assembly that raises the ramp. The switch drawing prints one box over it for both. The position is a projection onto the motor on the drawing of the playfield bottom, with an uncertainty of about 0.05.
- `switch.optimus-ramp-down`: The end switch sits on the motor assembly that raises the ramp. The switch drawing prints one box over it for both. The position is a projection onto the motor on the drawing of the playfield bottom, with an uncertainty of about 0.05.
- `switch.megatron-down`: The switch drawing prints one box, "47,48", in free space. The position is a projection onto the motor under the Megatron figure, which the drawing of the playfield bottom shows and whose cam works both contacts; uncertainty about 0.05.
- `switch.megatron-up`: The switch drawing prints one box, "47,48", in free space. The position is a projection onto the motor under the Megatron figure, which the drawing of the playfield bottom shows and whose cam works both contacts; uncertainty about 0.05.
- `switch.optimus-prime-target`: The target is the figure's left leg. The position is the figure's chest, placed from four photographs: a projection onto the figure, with an uncertainty of about 0.05. The photographs do not show the target itself.
- `switch.starscream-target`: The target stands between the figure's legs and turns with the platform. The position is a projection onto the centre of the platform's disc on the assembly drawing. On five photographs, which show the platform at rest, the target lies at 0.146, 0.026.
- `switch.ironhide-mini-playfield-opto-3`: The mini-playfield stands about 0.17 of the playfield width above the board. A photograph from above shows four small openings in one row from front to back in the middle of its plate, at y 0.069, 0.094, 0.119 and 0.143, and the switch drawing prints one box for the four contacts. Which opening belongs to which address is not documented, so the position is a projection onto the middle of the row, with an uncertainty of 0.04 along it.
- `switch.ironhide-mini-playfield-opto-4`: The mini-playfield stands about 0.17 of the playfield width above the board. A photograph from above shows four small openings in one row from front to back in the middle of its plate, at y 0.069, 0.094, 0.119 and 0.143, and the switch drawing prints one box for the four contacts. Which opening belongs to which address is not documented, so the position is a projection onto the middle of the row, with an uncertainty of 0.04 along it.
- `switch.ironhide-mini-playfield-opto-2`: The mini-playfield stands about 0.17 of the playfield width above the board. A photograph from above shows four small openings in one row from front to back in the middle of its plate, at y 0.069, 0.094, 0.119 and 0.143, and the switch drawing prints one box for the four contacts. Which opening belongs to which address is not documented, so the position is a projection onto the middle of the row, with an uncertainty of 0.04 along it.
- `switch.ironhide-mini-playfield-opto-1`: The mini-playfield stands about 0.17 of the playfield width above the board. A photograph from above shows four small openings in one row from front to back in the middle of its plate, at y 0.069, 0.094, 0.119 and 0.143, and the switch drawing prints one box for the four contacts. Which opening belongs to which address is not documented, so the position is a projection onto the middle of the row, with an uncertainty of 0.04 along it.
- `switch.starscream-left-limit`: The switch drawing prints the box "55,61 MOTOR SWITCHES", which follows an older address plan, in the margin and draws no contact. The position is a projection onto the motor that turns the platform, which the drawing of the playfield bottom shows; uncertainty about 0.05.
- `switch.starscream-right-limit`: The switch drawing prints the box "55,61 MOTOR SWITCHES", which follows an older address plan, in the margin and draws no contact. The position is a projection onto the motor that turns the platform, which the drawing of the playfield bottom shows; uncertainty about 0.05.
- `switch.left-flipper-end-of-stroke`: The contact sits on the flipper mechanism; the position is a projection onto the bat's pivot.
- `switch.right-flipper-end-of-stroke`: The contact sits on the flipper mechanism; the position is a projection onto the bat's pivot.
- `device.megatron-drop-target-down`: The coil hangs under the drop target. The position is a projection onto the opening of the board through which the target rises; the photographs place the target itself 0.009 from it.
- `device.megatron-drop-target-up`: The coil hangs under the drop target. The position is a projection onto the opening of the board through which the target rises; the photographs place the target itself 0.009 from it.
- `device.left-flipper`: The position is a projection onto the bat's pivot, where the coil acts. The coil itself hangs under the playfield beside it, at about 0.17, 0.86.
- `device.right-flipper`: The position is a projection onto the bat's pivot, where the coil acts. The coil itself hangs under the playfield beside it, at about 0.70, 0.82.
- `device.megatron-figure-motor-relay`: The drawing of the playfield bottom shows two identical relays, at 0.383, 0.164 and 0.817, 0.150, and does not say which one this is. The position is a projection onto the motor under the Megatron figure that the relay switches, on the drawing of the playfield bottom.
- `device.optimus-prime-ramp-motor-relay`: The drawing of the playfield bottom shows two identical relays, at 0.383, 0.164 and 0.817, 0.150, and does not say which one this is. The position is a projection onto the ramp motor that the relay switches.
- `device.megatron-cannon-recoil`: The coil sits behind the barrel of the cannon beside the figure (PDF page 10, cannon recoil) and pulls the barrel back. The position is a projection onto the muzzle, placed from four photographs; the coil lies up to about 0.09 to the rear of it.
- `device.ironhide-mini-playfield-left`: Neither the location drawing, which prints a box beside the row of openings, nor a photograph shows the solenoid. The position is a projection onto the middle of the mini-playfield, between its six posts, with an uncertainty of about 0.06.
- `device.ironhide-mini-playfield-right`: Neither the location drawing, which prints a box beside the row of openings, nor a photograph shows the solenoid. The position is a projection onto the middle of the mini-playfield, between its six posts, with an uncertainty of about 0.06.
- `lamp.megatron-top-48`: Limited Edition feature/insert lighting is distributed through the documented LED boards and SAM lamp channels. The bulb in the wedge socket at the top of the plate behind the Megatron figure (PDF page 26, Megatron body assembly). One photograph shows it, behind the figure's left shoulder as the player sees it. Its height is taken from the figure's head, which two photographs measure, and it moves with the figure, so the position is a projection with an uncertainty of about 0.04. Figures that owners have fitted in place of the original can hide it. The lamp drawing prints its box in free space.
- `lamp.ironhide-mini-playfield-3-57`: Limited Edition feature/insert lighting is distributed through the documented LED boards and SAM lamp channels. The mini-playfield's lamp board shows three groups of light-emitting diodes in one row from front to back, at y 0.081, 0.109 and 0.135. The lamp drawing prints one box for the three lamps. Whether 57 or 59 is the front one is not documented, so the position is a projection onto the middle of the row, with an uncertainty of 0.027 along it.
- `lamp.ironhide-mini-playfield-2-58`: Limited Edition feature/insert lighting is distributed through the documented LED boards and SAM lamp channels. The mini-playfield's lamp board shows three groups of light-emitting diodes in one row from front to back, at y 0.081, 0.109 and 0.135. The lamp drawing prints one box for the three lamps, in the order of their numbers, so 58 is taken as the middle one: a projection, since no source names the groups.
- `lamp.ironhide-mini-playfield-1-59`: Limited Edition feature/insert lighting is distributed through the documented LED boards and SAM lamp channels. The mini-playfield's lamp board shows three groups of light-emitting diodes in one row from front to back, at y 0.081, 0.109 and 0.135. The lamp drawing prints one box for the three lamps. Whether 57 or 59 is the front one is not documented, so the position is a projection onto the middle of the row, with an uncertainty of 0.027 along it.

## Places that rest on one factory drawing alone

Nothing but the manual shows these parts, and its pages are one drawing. Each part is drawn itself and stands inside the controls of its page:

- `device.left-orbit-gate.effect`
- `device.right-orbit-gate.effect`
- `device.starscream-motor-direction-relay.effect`
- `device.starscream-platform-motor.effect`

## Open positions

- `gi.master.emitter.g1`: The bulb is hidden behind the Starscream platform on every photograph. Its place follows from the even row on the drawing of the panel. Needed: Photographs of one machine from clearly different heights that show the whole row of bulbs, the dome and the inserts of the playfield, with the Starscream platform turned away or taken off, or the bare panel photographed with a ruler.
- `gi.master.emitter.g2`: Two photographs of machine 1 hold it within the limit along the panel, and the drawing and two more machines agree. With the read error its depth reaches just beyond the panel's. Needed: Photographs of one machine from clearly different heights that show the whole row of bulbs, the dome and the inserts of the playfield, with the Starscream platform turned away or taken off, or the bare panel photographed with a ruler.
- `gi.master.emitter.g6`: Machine 1 shows it on one photograph only. The two photographs of machine 2 do not hold it within the limit along the panel, nor on the panel's depth. Needed: Photographs of one machine from clearly different heights that show the whole row of bulbs, the dome and the inserts of the playfield, with the Starscream platform turned away or taken off, or the bare panel photographed with a ruler.
- `device.backpanel-right-flasher.emitter`: The two photographs of machine 2 do not hold it within the limit along the panel, nor on the panel's depth; those of machine 1 cut it off or show it once. Needed: Photographs of one machine from clearly different heights that show the whole row of bulbs, the dome and the inserts of the playfield, with the Starscream platform turned away or taken off, or the bare panel photographed with a ruler.

## Promotion decision

partial: 4 positions stay observed (see unresolved_geometry). Every other used or optional playfield device has a position measured on the Limited Edition's own board, drawings or photographs, or on a coil that a Pro's underside shows where this edition's drawing has it, or a disclosed projection onto its own assembly; every other device has a controlled not-applicable record.
