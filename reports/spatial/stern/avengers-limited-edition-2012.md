# The Avengers Limited Edition (Stern 2012) spatial audit

Every device fitted on the playfield has a position except the Tesseract flasher, output 26. 26 of the 211 placements are only observed.

## Unresolved placements

- The flash lamps of outputs 18, 21 and 26. Output 26, the Tesseract flasher, has no placement: the coil map's circle for it lies where the board has no opening. The lamps left for the three outputs are the red dome on the left upper ramp and the two reflectors beside the left pop bumper, at (0.715, 0.245) and (0.648, 0.236); the round opening at (0.796, 0.336) that no drawing labels may hold a fourth. The coil chart gives output 18 a #89 bulb and outputs 21 and 26 a #906 each, and the parts list of the red dome names a #906. Resolution path: the single coil test of a Limited Edition at outputs 18, 21 and 26, noting which lamp lights, or the wires at the sockets (violet-red is output 18, violet-green 21, black-red 26).
- The two domes of output 20 over the slingshots. The factory's top view and the photograph from above disagree by about half an inch, outward on both sides. Resolution path: a photograph from straight above that shows both domes with the outlane and return-lane slots, or the two plastics measured on their posts.
- The lock's three lamps, 45 to 47, stand on a plastic above the right ramp. One photograph shows them against the board, another from the front does not meet it. Resolution path: a second photograph from above, taken from another side, that shows the three lamps, or the plastic measured on its own.
- The Tesseract's five LEDs, lamps 57 to 61, and its two optos, switches 45 and 46. The LEDs stand in a ring below the disc, and neither the lamp map nor the matrix says which address is which. Resolution path: the single lamp test of a Limited Edition at lamps 57 to 61 with the disc off, noting each LED's place, and a picture of the disc's opto board from below.
- The two optos of Hulk's wheel, switches 41 and 42, and the two end switches of the bridge, 8 and 9. The manual draws the assemblies without naming the sensors' places. Resolution path: photographs of the two assemblies below the board, or the switch test while each sensor is covered by hand.
- The sensors at the ends of the two upper ramps, switches 43 and 48, and the two ramp gates, outputs 52 and 53. The ramps' assembly drawings show the parts without dimensions, and no photograph shows them inside its controls. Resolution path: a photograph from above of the two upper ramps' rear ends with the plastics off.
- The right orbit gate, output 57, and the lock's post, output 12. One drawing shows each, and nothing else confirms which part it is. Resolution path: a photograph of the rear right corner from above for the gate, and one of the board's underside at the lock for the post.
- The two bulbs of the bottom arch, in the general illumination. A photograph from above shows their windows beyond its controls and above the board. Resolution path: a photograph of the arch taken off, or of the board's front end with the corners of the board in view.

## Counts

54 switches, 73 lamps, 33 solenoid outputs and the general illumination have 211 placements.

## Method

The frame is the manual's drawing of every hole of the board (PDF page 117), squared by the four corners of the board. The other drawings and the photographs are fitted to it through holes that both show. A position is measured on one picture and checked on another. Generation fails when another drawing of the same outline lies more than 0.01 away, or a label, a mechanism or a photograph more than 0.02. A hole that helps to fit a picture takes no part in the fit that checks it.

The outlines of the holes on the manual's drawings were found as closed lines in the page images, and the same outline was matched from page to page by its size and place. Labels, parts without an outline of their own, and the photographs were read by eye on gridded enlargements by readers who saw no coordinates and no definition.

The curator overlaid every matched outline on the pages and looked at each one that a page's fit did not foretell. Four reads on the photographs that fall on another part or on a glare were dropped (lamps 22 and 23 on `flyer`, 7 and 9 on `lit`); the raw reads keep them. The edges of the board are straight lines fitted to the drawn outline. The curator read the opto boards' and the post's points at the lock on the photographs, the trough's side view, and the ends of the slot in the shooter lane.

| Picture | Shows | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `plan` | Limited Edition manual, PDF page 117: GI LED LOCATIONS: every hole of the board, with the coloured general illumination LEDs lettered R, G and B | frame | - | - |
| `lamp-map` | Limited Edition manual, PDF page 66: LED locations | 144 | 0.0032 | 0.0034 |
| `top-view` | Limited Edition manual, PDF page 49: playfield top, parts drawing | 62 | 0.0053 | 0.0072 |
| `bottom-view` | Limited Edition manual, PDF page 51: playfield bottom, parts drawing (mirrored back to the player view by its fit) | 50 | 0.0055 | 0.0063 |
| `switch-map` | Limited Edition manual, PDF page 64: switch locations | 37 | 0.0059 | 0.0064 |
| `coil-map` | Limited Edition manual, PDF page 68: coil and flash lamp locations | 37 | 0.0054 | 0.0068 |
| `flyer` | Photograph: factory picture of a Limited Edition playfield from above | 36 | 0.0078 | 0.0115 |
| `lit` | Photograph: an owner's lit Limited Edition from the front | 30 | 0.0156 | 0.0177 |
| `middle` | Photograph: middle of a Limited Edition playfield from above | 21 | 0.0066 | 0.0086 |
| `close` | Photograph: rear of a Limited Edition playfield from above | 12 | 0.0057 | 0.0203 |

No validated position is extrapolated: each lies inside the controls and the edges of the board on the picture that confirms it. Largest distance of a drawing's edge of the board from the plan's: `lamp-map` 0.0013, `top-view` 0.0036, `bottom-view` 0.0041, `switch-map` 0.0049, `coil-map` 0.0055.

## Placements

| Device | x | y | Status | Position | Basis |
| --- | ---: | ---: | --- | --- | --- |
| `gi.general-illumination` | 0.129 | 0.011 | validated | `gi-red-1` | measured in the register |
| `gi.general-illumination` | 0.778 | 0.017 | validated | `gi-red-2` | measured in the register |
| `gi.general-illumination` | 0.722 | 0.121 | validated | `gi-red-3` | measured in the register |
| `gi.general-illumination` | 0.811 | 0.121 | validated | `gi-red-4` | measured in the register |
| `gi.general-illumination` | 0.701 | 0.284 | validated | `gi-red-5` | measured in the register |
| `gi.general-illumination` | 0.694 | 0.311 | validated | `gi-red-6` | measured in the register |
| `gi.general-illumination` | 0.054 | 0.371 | validated | `gi-red-7` | measured in the register |
| `gi.general-illumination` | 0.042 | 0.509 | validated | `gi-red-8` | measured in the register |
| `gi.general-illumination` | 0.054 | 0.605 | validated | `gi-red-9` | measured in the register |
| `gi.general-illumination` | 0.112 | 0.602 | validated | `gi-red-10` | measured in the register |
| `gi.general-illumination` | 0.949 | 0.516 | validated | `gi-red-11` | measured in the register |
| `gi.general-illumination` | 0.949 | 0.566 | validated | `gi-red-12` | measured in the register |
| `gi.general-illumination` | 0.949 | 0.607 | validated | `gi-red-13` | measured in the register |
| `gi.general-illumination` | 0.944 | 0.655 | validated | `gi-red-14` | measured in the register |
| `gi.general-illumination` | 0.057 | 0.045 | validated | `gi-green-1` | measured in the register |
| `gi.general-illumination` | 0.319 | 0.087 | validated | `gi-green-2` | measured in the register |
| `gi.general-illumination` | 0.533 | 0.018 | validated | `gi-green-3` | measured in the register |
| `gi.general-illumination` | 0.488 | 0.099 | validated | `gi-green-4` | measured in the register |
| `gi.general-illumination` | 0.871 | 0.035 | validated | `gi-green-5` | measured in the register |
| `gi.general-illumination` | 0.033 | 0.312 | validated | `gi-green-6` | measured in the register |
| `gi.general-illumination` | 0.683 | 0.254 | validated | `gi-green-7` | measured in the register |
| `gi.general-illumination` | 0.949 | 0.326 | validated | `gi-green-8` | measured in the register |
| `gi.general-illumination` | 0.042 | 0.46 | validated | `gi-green-9` | measured in the register |
| `gi.general-illumination` | 0.18 | 0.707 | validated | `gi-green-10` | measured in the register |
| `gi.general-illumination` | 0.897 | 0.724 | validated | `gi-green-11` | measured in the register |
| `gi.general-illumination` | 0.727 | 0.707 | validated | `gi-green-12` | measured in the register |
| `gi.general-illumination` | 0.896 | 0.762 | validated | `gi-green-13` | measured in the register |
| `gi.general-illumination` | 0.15 | 0.798 | validated | `gi-green-14` | measured in the register |
| `gi.general-illumination` | 0.756 | 0.798 | validated | `gi-green-15` | measured in the register |
| `gi.general-illumination` | 0.656 | 0.017 | validated | `gi-blue-1` | measured in the register |
| `gi.general-illumination` | 0.9 | 0.121 | validated | `gi-blue-2` | measured in the register |
| `gi.general-illumination` | 0.056 | 0.413 | validated | `gi-blue-3` | measured in the register |
| `gi.general-illumination` | 0.949 | 0.465 | validated | `gi-blue-4` | measured in the register |
| `gi.general-illumination` | 0.043 | 0.559 | validated | `gi-blue-5` | measured in the register |
| `gi.general-illumination` | 0.897 | 0.637 | validated | `gi-blue-6` | measured in the register |
| `gi.general-illumination` | 0.897 | 0.68 | validated | `gi-blue-7` | measured in the register |
| `gi.general-illumination` | 0.219 | 0.751 | validated | `gi-blue-8` | measured in the register |
| `gi.general-illumination` | 0.688 | 0.75 | validated | `gi-blue-9` | measured in the register |
| `gi.general-illumination` | 0.215 | 0.819 | validated | `gi-blue-10` | measured in the register |
| `gi.general-illumination` | 0.69 | 0.819 | validated | `gi-blue-11` | measured in the register |
| `gi.general-illumination` | 0.189 | 0.0 | validated | `panel-led-1` | across: the part on the factory's top view; the panel stands at the rear edge |
| `gi.general-illumination` | 0.312 | 0.0 | validated | `panel-led-2` | across: the part on the factory's top view; the panel stands at the rear edge |
| `gi.general-illumination` | 0.436 | 0.0 | validated | `panel-led-3` | across: the part on the factory's top view; the panel stands at the rear edge |
| `gi.general-illumination` | 0.561 | 0.0 | validated | `panel-led-4` | across: the part on the factory's top view; the panel stands at the rear edge |
| `gi.general-illumination` | 0.685 | 0.0 | validated | `panel-led-5` | across: the part on the factory's top view; the panel stands at the rear edge |
| `gi.general-illumination` | 0.807 | 0.0 | validated | `panel-led-6` | across: the part on the factory's top view; the panel stands at the rear edge |
| `gi.general-illumination` | 0.087 | 0.871 | observed | `arch-window-left` | seen there against the board |
| `gi.general-illumination` | 0.811 | 0.881 | observed | `arch-window-right` | seen there against the board |
| `lamp.tho-r` | 0.187 | 0.469 | validated | `lamp-1` | measured in the register |
| `lamp.th-o-r` | 0.188 | 0.497 | validated | `lamp-2` | measured in the register |
| `lamp.t-h-or` | 0.187 | 0.525 | validated | `lamp-3` | measured in the register |
| `lamp.t-hor` | 0.188 | 0.553 | validated | `lamp-4` | measured in the register |
| `lamp.captain-america` | 0.454 | 0.669 | validated | `lamp-5` | measured in the register |
| `lamp.thor` | 0.541 | 0.691 | validated | `lamp-6` | measured in the register |
| `lamp.hawkeye` | 0.541 | 0.736 | validated | `lamp-7` | measured in the register |
| `lamp.hulk` | 0.454 | 0.759 | validated | `lamp-8` | measured in the register |
| `lamp.black-widow` | 0.366 | 0.736 | validated | `lamp-9` | measured in the register |
| `lamp.iron-man` | 0.366 | 0.691 | validated | `lamp-10` | measured in the register |
| `lamp.tesseract-standup` | 0.144 | 0.32 | validated | `lamp-11` | measured in the register |
| `lamp.left-inner-loop-red` | 0.191 | 0.295 | validated | `lamp-12` | measured in the register |
| `lamp.left-return-lane` | 0.131 | 0.696 | validated | `lamp-14` | measured in the register |
| `lamp.left-outlane` | 0.056 | 0.715 | validated | `lamp-15` | measured in the register |
| `lamp.shoot-again` | 0.453 | 0.867 | validated | `lamp-16` | measured in the register |
| `lamp.captain-america-1-bottom` | 0.265 | 0.422 | validated | `lamp-17` | measured in the register |
| `lamp.captain-america-2` | 0.247 | 0.391 | validated | `lamp-18` | measured in the register |
| `lamp.captain-america-3` | 0.229 | 0.36 | validated | `lamp-19` | measured in the register |
| `lamp.captain-america-4` | 0.211 | 0.33 | validated | `lamp-20` | measured in the register |
| `lamp.hulk-target-arrow` | 0.232 | 0.139 | validated | `lamp-21` | measured in the register |
| `lamp.special` | 0.243 | 0.187 | validated | `lamp-22` | measured in the register |
| `lamp.left-orbit-purple` | 0.074 | 0.276 | validated | `lamp-23` | measured in the register |
| `lamp.hawkeye-4` | 0.102 | 0.32 | validated | `lamp-24` | measured in the register |
| `lamp.hawkeye-3` | 0.117 | 0.358 | validated | `lamp-25` | measured in the register |
| `lamp.hawkeye-2` | 0.146 | 0.393 | validated | `lamp-26` | measured in the register |
| `lamp.hawkeye-1-bottom` | 0.162 | 0.423 | validated | `lamp-27` | measured in the register |
| `lamp.black-widow-4` | 0.65 | 0.496 | validated | `lamp-28` | measured in the register |
| `lamp.black-widow-3` | 0.634 | 0.523 | validated | `lamp-29` | measured in the register |
| `lamp.black-widow-2` | 0.618 | 0.55 | validated | `lamp-30` | measured in the register |
| `lamp.left-ramp-red` | 0.67 | 0.462 | validated | `lamp-31` | measured in the register |
| `lamp.black-widow-1-bottom` | 0.602 | 0.577 | validated | `lamp-32` | measured in the register |
| `lamp.hul-k` | 0.513 | 0.317 | validated | `lamp-33` | measured in the register |
| `lamp.hu-l-k` | 0.459 | 0.308 | validated | `lamp-34` | measured in the register |
| `lamp.h-u-lk` | 0.404 | 0.3 | validated | `lamp-35` | measured in the register |
| `lamp.h-ulk` | 0.349 | 0.291 | validated | `lamp-36` | measured in the register |
| `lamp.extra-ball` | 0.377 | 0.379 | validated | `lamp-37` | measured in the register |
| `lamp.tesseract-standup-left` | 0.584 | 0.338 | validated | `lamp-38` | measured in the register |
| `lamp.tesseract-standup-right` | 0.626 | 0.356 | validated | `lamp-39` | measured in the register |
| `lamp.right-2-bank-target-top` | 0.798 | 0.522 | validated | `lamp-40` | measured in the register |
| `lamp.right-2-bank-target-bottom` | 0.798 | 0.56 | validated | `lamp-41` | measured in the register |
| `lamp.right-return-lane` | 0.777 | 0.695 | validated | `lamp-42` | measured in the register |
| `lamp.right-outlane` | 0.854 | 0.715 | validated | `lamp-43` | measured in the register |
| `lamp.left-ramp-green` | 0.695 | 0.421 | validated | `lamp-44` | measured in the register |
| `lamp.lock-3` | 0.927 | 0.451 | observed | `lock-lamp-3` | seen there against the board |
| `lamp.lock-2` | 0.925 | 0.467 | observed | `lock-lamp-2` | seen there against the board |
| `lamp.lock-1` | 0.915 | 0.479 | observed | `lock-lamp-1` | seen there against the board |
| `lamp.hulk-eject-green` | 0.333 | 0.338 | validated | `lamp-48` | measured in the register |
| `lamp.c-osmic` | 0.439 | 0.403 | validated | `lamp-49` | measured in the register |
| `lamp.c-o-smic` | 0.469 | 0.418 | validated | `lamp-50` | measured in the register |
| `lamp.co-s-mic` | 0.509 | 0.427 | validated | `lamp-51` | measured in the register |
| `lamp.cos-m-ic` | 0.555 | 0.428 | validated | `lamp-52` | measured in the register |
| `lamp.cosm-i-c` | 0.597 | 0.422 | validated | `lamp-53` | measured in the register |
| `lamp.cosmi-c` | 0.631 | 0.408 | validated | `lamp-54` | measured in the register |
| `lamp.tesseract-1` | 0.539 | 0.377 | observed | `tesseract-disc` | measured in the register |
| `lamp.tesseract-2` | 0.539 | 0.377 | observed | `tesseract-disc` | measured in the register |
| `lamp.tesseract-3` | 0.539 | 0.377 | observed | `tesseract-disc` | measured in the register |
| `lamp.tesseract-4` | 0.539 | 0.377 | observed | `tesseract-disc` | measured in the register |
| `lamp.tesseract-5` | 0.539 | 0.377 | observed | `tesseract-disc` | measured in the register |
| `lamp.bottom-pop-bumper` | 0.797 | 0.293 | validated | `lamp-62` | measured in the register |
| `lamp.left-pop-bumper` | 0.677 | 0.214 | validated | `lamp-63` | measured in the register |
| `lamp.right-pop-bumper` | 0.875 | 0.192 | validated | `lamp-64` | measured in the register |
| `lamp.iron-man-1-bottom` | 0.822 | 0.401 | validated | `lamp-65` | measured in the register |
| `lamp.iron-man-2` | 0.845 | 0.371 | validated | `lamp-66` | measured in the register |
| `lamp.iron-man-3` | 0.869 | 0.341 | validated | `lamp-67` | measured in the register |
| `lamp.iron-man-4` | 0.892 | 0.312 | validated | `lamp-68` | measured in the register |
| `lamp.top-lane-hulk` | 0.644 | 0.063 | validated | `lamp-72` | measured in the register |
| `lamp.top-lane-iron-man` | 0.691 | 0.086 | validated | `lamp-73` | measured in the register |
| `lamp.top-lane-thor` | 0.767 | 0.06 | validated | `lamp-74` | measured in the register |
| `lamp.top-lane-captain-america` | 0.766 | 0.087 | validated | `lamp-75` | measured in the register |
| `lamp.top-lane-black-widow` | 0.853 | 0.063 | validated | `lamp-76` | measured in the register |
| `lamp.top-lane-hawkeye` | 0.861 | 0.09 | validated | `lamp-77` | measured in the register |
| `lamp.shield-agent` | 0.88 | 0.429 | validated | `lamp-78` | measured in the register |
| `lamp.right-orbit-red` | 0.919 | 0.277 | validated | `lamp-80` | measured in the register |
| `device.trough-up-kicker` | 0.862 | 0.865 | validated | `trough-lift` | the axis of the lift's coil on the trough's side view, laid along the trough's opening on the plan of the holes |
| `device.auto-launch` | 0.943 | 0.901 | validated | `lane-slot-mouth` | measured in the register |
| `device.hulk-counterclockwise` | 0.394 | 0.132 | validated | `hulk-figure` | measured in the register |
| `device.hulk-clockwise` | 0.394 | 0.132 | validated | `hulk-figure` | measured in the register |
| `device.hulk-eject` | 0.274 | 0.282 | validated | `eject-hole` | measured in the register |
| `device.left-4-bank-drop-reset` | 0.109 | 0.509 | validated | `thor-bank` | measured in the register |
| `device.left-orbit-control-gate` | 0.571 | 0.059 | validated | `gate-7` | measured in the register |
| `device.left-pop-bumper` | 0.677 | 0.214 | validated | `lamp-63` | measured in the register |
| `device.right-pop-bumper` | 0.875 | 0.192 | validated | `lamp-64` | measured in the register |
| `device.bottom-pop-bumper` | 0.797 | 0.293 | validated | `lamp-62` | measured in the register |
| `device.loki-lockup` | 0.898 | 0.595 | observed | `lock-post` | drawn there |
| `device.left-slingshot` | 0.217 | 0.715 | validated | `sling-arm-left` | measured in the register |
| `device.right-slingshot` | 0.689 | 0.715 | validated | `sling-arm-right` | measured in the register |
| `device.left-flipper` | 0.285 | 0.842 | validated | `flipper-shaft-left` | measured in the register |
| `device.right-flipper` | 0.62 | 0.842 | validated | `flipper-shaft-right` | measured in the register |
| `device.left-side-flasher` | 0.039 | 0.181 | observed | `red-dome` | drawn there |
| `device.right-side-flasher` | 0.949 | 0.386 | validated | `flasher-19` | measured in the register |
| `device.slingshot-flashers` | 0.202 | 0.729 | observed | `sling-dome-left` | drawn there |
| `device.slingshot-flashers` | 0.706 | 0.729 | observed | `sling-dome-right` | drawn there |
| `device.hulk-flasher` | 0.715 | 0.245 | observed | `spot-right-mouth` | drawn there |
| `device.bridge-motor` | 0.593 | 0.13 | validated | `bridge` | measured in the register |
| `device.pop-bumper-flasher` | 0.794 | 0.232 | validated | `flasher-25` | measured in the register |
| `device.backpanel-left-flasher` | 0.141 | 0.0 | validated | `panel-dome-1` | across: the part on the factory's top view; the panel stands at the rear edge |
| `device.backpanel-flasher-2` | 0.277 | 0.0 | validated | `panel-dome-2` | across: the part on the factory's top view; the panel stands at the rear edge |
| `device.backpanel-flasher-3` | 0.425 | 0.0 | validated | `panel-dome-3` | across: the part on the factory's top view; the panel stands at the rear edge |
| `device.backpanel-flasher-4` | 0.571 | 0.0 | validated | `panel-dome-4` | across: the part on the factory's top view; the panel stands at the rear edge |
| `device.backpanel-flasher-5` | 0.718 | 0.0 | validated | `panel-dome-5` | across: the part on the factory's top view; the panel stands at the rear edge |
| `device.backpanel-right-flasher` | 0.856 | 0.0 | validated | `panel-dome-6` | across: the part on the factory's top view; the panel stands at the rear edge |
| `device.center-4-bank-drop-reset` | 0.394 | 0.272 | validated | `hulk-bank` | measured in the register |
| `device.right-ramp-control-gate` | 0.886 | 0.217 | observed | `diverter-right` | drawn there |
| `device.left-ramp-control-gate` | 0.059 | 0.308 | observed | `diverter-left` | drawn there |
| `device.hulk-magnet` | 0.394 | 0.232 | validated | `hulk-magnet` | measured in the register |
| `device.hulk-arms` | 0.394 | 0.132 | validated | `hulk-figure` | measured in the register |
| `device.right-orbit-control-gate` | 0.847 | 0.052 | observed | `gate-57` | drawn there |
| `switch.t-hor-drop-target` | 0.108 | 0.55 | validated | `target-1` | its quarter of the bank's opening on the plan of the holes |
| `switch.t-h-or-drop-target` | 0.108 | 0.522 | validated | `target-2` | its quarter of the bank's opening on the plan of the holes |
| `switch.th-o-r-drop-target` | 0.108 | 0.495 | validated | `target-3` | its quarter of the bank's opening on the plan of the holes |
| `switch.tho-r-drop-target` | 0.109 | 0.468 | validated | `target-4` | its quarter of the bank's opening on the plan of the holes |
| `switch.tesseract-standup-1` | 0.13 | 0.294 | validated | `target-7` | measured in the register |
| `switch.bridge-motor-down` | 0.593 | 0.13 | observed | `bridge` | measured in the register |
| `switch.bridge-motor-up` | 0.593 | 0.13 | observed | `bridge` | measured in the register |
| `switch.left-top-lane` | 0.678 | 0.121 | validated | `lane-10` | measured in the register |
| `switch.center-top-lane` | 0.766 | 0.122 | validated | `lane-11` | measured in the register |
| `switch.right-top-lane` | 0.855 | 0.121 | validated | `lane-12` | measured in the register |
| `switch.tesseract-standup-3` | 0.667 | 0.346 | validated | `target-13` | measured in the register |
| `switch.tesseract-standup-2` | 0.605 | 0.319 | validated | `target-14` | measured in the register |
| `switch.trough-6-left` | 0.623 | 0.928 | validated | `trough-17` | the place of the micro switch's actuator on the trough's side view, laid along the trough's opening on the plan of the holes |
| `switch.trough-5` | 0.668 | 0.916 | validated | `trough-18` | the place of the micro switch's actuator on the trough's side view, laid along the trough's opening on the plan of the holes |
| `switch.trough-4` | 0.713 | 0.904 | validated | `trough-19` | the place of the micro switch's actuator on the trough's side view, laid along the trough's opening on the plan of the holes |
| `switch.trough-3` | 0.758 | 0.892 | validated | `trough-20` | the place of the micro switch's actuator on the trough's side view, laid along the trough's opening on the plan of the holes |
| `switch.trough-2` | 0.803 | 0.88 | validated | `trough-21` | the place of the micro switch's actuator on the trough's side view, laid along the trough's opening on the plan of the holes |
| `switch.trough-1-right` | 0.864 | 0.864 | validated | `trough-22` | the beam's light source, carried to the receiver board by their common screws, on the trough's side view, laid along the trough's opening on the plan of the holes |
| `switch.trough-jam` | 0.871 | 0.863 | validated | `trough-23` | the beam's light source, carried to the receiver board by their common screws, on the trough's side view, laid along the trough's opening on the plan of the holes |
| `switch.left-outlane` | 0.057 | 0.758 | validated | `lane-24` | measured in the register |
| `switch.left-return-lane` | 0.13 | 0.739 | validated | `lane-25` | measured in the register |
| `switch.left-slingshot` | 0.203 | 0.694 | validated | `sling-switch-left-rear` | measured in the register |
| `switch.left-slingshot` | 0.237 | 0.736 | validated | `sling-switch-left-front` | measured in the register |
| `switch.right-slingshot` | 0.704 | 0.694 | validated | `sling-switch-right-rear` | measured in the register |
| `switch.right-slingshot` | 0.67 | 0.736 | validated | `sling-switch-right-front` | measured in the register |
| `switch.right-return-lane` | 0.778 | 0.738 | validated | `lane-28` | measured in the register |
| `switch.right-outlane` | 0.854 | 0.758 | validated | `lane-29` | measured in the register |
| `switch.left-pop-bumper` | 0.677 | 0.214 | validated | `lamp-63` | measured in the register |
| `switch.right-pop-bumper` | 0.875 | 0.192 | validated | `lamp-64` | measured in the register |
| `switch.bottom-pop-bumper` | 0.797 | 0.293 | validated | `lamp-62` | measured in the register |
| `switch.left-inner-loop` | 0.141 | 0.093 | validated | `lane-33` | measured in the register |
| `switch.shield-target` | 0.928 | 0.409 | validated | `target-34` | measured in the register |
| `switch.right-2-bank-target-top` | 0.852 | 0.522 | validated | `target-35` | measured in the register |
| `switch.right-2-bank-target-bottom` | 0.852 | 0.56 | validated | `target-36` | measured in the register |
| `switch.hulk-wheel-opto-1` | 0.394 | 0.132 | observed | `hulk-figure` | measured in the register |
| `switch.hulk-wheel-opto-2` | 0.394 | 0.132 | observed | `hulk-figure` | measured in the register |
| `switch.left-ramp-exit` | 0.128 | 0.214 | observed | `ramp-exit-left` | drawn there |
| `switch.center-spinner` | 0.737 | 0.362 | validated | `spinner` | measured in the register |
| `switch.tesseract-wheel-1` | 0.539 | 0.377 | observed | `tesseract-disc` | measured in the register |
| `switch.tesseract-wheel-2` | 0.539 | 0.377 | observed | `tesseract-disc` | measured in the register |
| `switch.left-orbit` | 0.08 | 0.067 | validated | `lane-47` | measured in the register |
| `switch.right-ramp-exit` | 0.884 | 0.145 | observed | `ramp-exit-right` | between the two posts of the plastic over the opto pair |
| `switch.loki-lock-1-bottom` | 0.882 | 0.605 | validated | `lock-49` | measured in the register |
| `switch.loki-lock-2` | 0.882 | 0.581 | validated | `lock-50` | measured in the register |
| `switch.loki-lock-3` | 0.882 | 0.558 | validated | `lock-51` | measured in the register |
| `switch.h-ulk-drop-target` | 0.309 | 0.258 | validated | `target-52` | its quarter of the bank's opening on the plan of the holes |
| `switch.h-u-lk-drop-target` | 0.365 | 0.267 | validated | `target-53` | its quarter of the bank's opening on the plan of the holes |
| `switch.hu-l-k-drop-target` | 0.422 | 0.276 | validated | `target-54` | its quarter of the bank's opening on the plan of the holes |
| `switch.hul-k-drop-target` | 0.479 | 0.285 | validated | `target-55` | its quarter of the bank's opening on the plan of the holes |
| `switch.hulk-platter` | 0.395 | 0.195 | validated | `hulk-plate` | measured in the register |
| `switch.right-orbit` | 0.956 | 0.112 | validated | `lane-58` | measured in the register |
| `switch.hulk-eject` | 0.274 | 0.282 | validated | `eject-hole` | measured in the register |
| `switch.hulk-target` | 0.234 | 0.094 | validated | `target-63` | measured in the register |
| `switch.right-flipper-end-of-stroke` | 0.62 | 0.842 | validated | `flipper-shaft-right` | measured in the register |
| `switch.left-flipper-end-of-stroke` | 0.285 | 0.842 | validated | `flipper-shaft-left` | measured in the register |
| `switch.shooter-lane` | 0.943 | 0.881 | validated | `lane-86` | middle of the slot between its two ends |

## Projections

- switch 26: The two leaf switches stand behind the slingshot's rubber; each has its own placement.
- switch 27: The two leaf switches stand behind the slingshot's rubber; each has its own placement.
- switch 81: Placed at the flipper's shaft, whose crank opens the contact below the board.
- switch 83: Placed at the flipper's shaft, whose crank opens the contact below the board.
- switch 86: Placed at the middle of the slot at the front end of the shooter lane.
- solenoid 1: Placed at the ball it lifts at the exit end of the trough; the coil stands below it.
- solenoid 2: Placed at the front end of the shooter lane, where the plunger meets the ball; the coil is in front of that point.
- solenoid 3: Placed at the opening Hulk stands in; the coil turns him from below.
- solenoid 4: Placed at the opening Hulk stands in; the coil turns him from below.
- solenoid 56: Placed at the opening Hulk stands in; the coil stands upright in the figure above it.
- solenoid 6: Placed at the middle of the bank's opening; one coil resets all four targets from below.
- solenoid 51: Placed at the middle of the bank's opening; one coil resets all four targets from below.
- solenoid 13: Placed at the opening its arm comes through.
- solenoid 14: Placed at the opening its arm comes through.
- solenoid 15: Placed at the flipper's shaft.
- solenoid 16: Placed at the flipper's shaft.
- solenoid 22: Placed at the bridge's opening in the board; the motor hangs beside it below the board, near (0.753, 0.129).
- solenoid 27: The dome is blue. It is on the upright panel at the rear edge of the playfield; the placement is the point of the edge below it.
- solenoid 28: The dome is purple. It is on the upright panel at the rear edge of the playfield; the placement is the point of the edge below it.
- solenoid 29: The dome is green. It is on the upright panel at the rear edge of the playfield; the placement is the point of the edge below it.
- solenoid 30: The dome is red. It is on the upright panel at the rear edge of the playfield; the placement is the point of the edge below it.
- solenoid 31: The dome is clear. It is on the upright panel at the rear edge of the playfield; the placement is the point of the edge below it.
- solenoid 32: The dome is yellow. It is on the upright panel at the rear edge of the playfield; the placement is the point of the edge below it.
- gi 0: Forty LEDs stand below lettered holes of the board: 14 red, 15 green and 11 blue, switched by the three relays on outputs 58, 55 and 17. The six LEDs of the back panel are on the upright panel at the rear edge; their placements are the points of the edge below them. The two placements of the bottom arch are where a photograph from above shows its lit windows against the board; they stay observed.

## Notes

- The only table at hand that calls itself this game, `Avengers (Stern 2012)-WIP HD neo Hulk rascalV2.vpx`, runs `avs_170` and draws the Pro. No coordinate comes from it.
- The switch map gives the right orbit switch the Pro's number, 61. It draws it at the right orbit, where the plan of the holes has the slot measured here for switch 58.
- The letters on the HULK targets' faces lie beyond the controls of the photograph that shows them. They check the order and the spacing of the four targets; the lamp map, which draws the same opening inside its controls, checks the place.
- The switch map and the coil map carry an older layout than the plan of the holes at the two drop banks. Neither is used for the targets.
- The coloured LEDs are numbered here from the rear to the front within each colour. The manual numbers none of them.
- The trough's side view draws the four-ball trough with its own switch numbers. The Limited Edition fits two more micro switches in the holes the drawing shows empty, and its matrix numbers the row 17 to 22 and the jam beam 23.
