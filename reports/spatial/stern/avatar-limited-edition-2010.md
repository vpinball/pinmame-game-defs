# Avatar Limited Edition (Stern 2010) spatial audit

Every device known to be fitted on the playfield has a position. 7 of the 176 placements are only observed.

## Unresolved placements

- Output 27, the pair of flashers in the metal bottom arch. Their placements are the middles of the two blue windows, measured on photographs beyond their controls, and no picture shows the bulbs behind them: not the service manual, whose charts and drawings are the Pro's, not the archived pictures of IPDB 5653, not the owner and dealer photographs found. Resolution path: a photograph of the underside of the Limited Edition's bottom arch, or of the arch taken off, that shows its two sockets.
- Lamps 20 and 44-46 (1X, 2X, 4X, 8X). The ROM drives them and names them, and the bare Pro board has no insert for them, but nobody has traced their wires on this edition. A photograph of its underside shows no socket that could be theirs, and none lights in one with every insert lit. A real machine's single lamp test names them with their wire pairs, and IPDB prints 'All previously unused lamps are not fully-functioning', which can be read either way. Resolution path: a Limited Edition in the single lamp test at lamps 20, 44, 45 and 46, noting what lights, or its lamp harness traced from J13 pins 4, 5 and 6 with J12 pin 6, and J13 pin 6 with J12 pin 3.
- The parts on the ramps. The two blue domes of Q31 and the exit gate, switch 52, are triangulated from photographs that show them 1.0 to 11.7 in beyond the parts of the board that fix the pictures. The sight lines meet within 0.44 in, and the ramp's assembly drawing (manual page 19) names the same parts at the same places without dimensions, but the factory's plans of the board do not draw the ramps. Resolution path: a photograph from above that shows these parts and, further out, parts whose places are known, such as the corners of the board; or the bare ramp measured against its mounting holes.
- Two parts of this edition alone. Switch 41, the gate at the entry of the ramp, and the metal detector's strips along the shooter lane (public switch 72) are triangulated from photographs that show them 2.8 to 8.8 in beyond the parts that fix the pictures. Resolution path: a photograph from above whose controls reach past them, such as the corners of the board.

## Counts

49 switches, 57 lamps, 30 solenoid outputs and the general illumination have 176 placements.

## Method

The frame is the retained table's playfield picture, a flat scan of a bare Pro board that the table draws edge to edge. Each factory plan and photograph is fitted to it through parts visible in both. A position is measured on one picture and checked on another; generation fails when a check lies more than 0.035 away. A table object supplies the coordinate only when a picture confirms it. Parts that stand above the board are triangulated from two or more photographs, whose sight lines may miss the point by 0.71 in at most.

Pixel reads by independent readers. Each was given gridded enlargements of the pictures and a list of parts to look for, and saw no table data, coordinates or definition.

The curator fitted every page, projected each read back onto the playfield scan and looked at the picture wherever two reads disagreed. On the two underside photographs the readers listed the sockets they saw and the curator named them by their order. These reads were dropped as misidentified or unusable: two signs on le-top and le-lit, three round windows on le-owner, one slot on top-plan, some sockets of the undersides, and all reads of one more underside photograph. The raw reads keep them. The first reader called the reads of the metal strip in the shooter lane on le-top uncertain; another reader read the strip again on larger tiles, and those reads are used. In the lane at the right rail the scan prints two silhouettes side by side and the photographs show one; the ramp hides the place of the left one, so the right one is paired. The curator read the right edge of the board and its rear edge on that side on le-underside, and the outline of the board on lighting-plan, from the change of brightness along single lines of pixels. On parts-plan another reader read the slingshots' sockets again on larger tiles, because the front ones touch the posts, and those reads are used. The side view of the trough was read twice. The positions use the first set of reads, and both must agree. An earlier pair of reads took two mounting screws of the receiver board for the beams of switches 21 and 22; two readers then read the light sources on the transmitter board, and those reads are used. Two readers read the collars of the slingshots' lamps, and their mean is used. The first reads of these lamps marked the posts they stand on. Both also read the corners of the board on lighting-plan and top-plan and give the same outer line. One of them read the slot beside the ball in the shooter lane. The drawing of the AMP suit's motor on lighting-plan is blotted, and a second reader could not tell its two switches apart; the flange of their bracket on le-underside checks the first reader's point.

| Picture | Shows | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `scan` | The table's own playfield picture: a flat scan of a bare Pro playfield with its routed openings and drilled holes | frame | - | - |
| `lighting-plan` | Manual PDF page 39 (y 5): general illumination plan of the playfield seen from below, mirrored left to right | 68 | 0.0195 | 0.0256 |
| `top-plan` | Manual PDF page 32 (P13): playfield from above with rubber parts | 65 | 0.0172 | 0.0262 |
| `parts-plan` | Manual PDF page 26 (p 7): parts and brackets of the playfield seen from below, mirrored left to right | 29 | 0.0117 | 0.0141 |
| `pro-stripped` | Pinside post 5795461, third photograph: a Pro playfield with plastics, ramps and AMP suit removed | 67 | 0.0121 | 0.0126 |
| `le-top` | IPDB 5653 image: a Limited Edition from above | 49 | 0.0082 | 0.0091 |
| `le-lit` | IPDB 5653 image: a Limited Edition from above with every insert lit | 60 | 0.0076 | 0.0085 |
| `le-shop` | Dealer photograph of a Limited Edition from above | 53 | 0.0077 | 0.0085 |
| `le-owner` | Pinside post 4155259: an owner's Limited Edition from above the front | 29 | 0.0036 | 0.0045 |
| `le-underside` | IPDB 5653 image: the wired underside of a Limited Edition playfield, seen from the front, so rear is at the bottom | 42 | 0.0182 | 0.0205 |
| `le-motor` | IPDB 5653 image: the underside around the transporter motor | 11 | 0.0072 | 0.0136 |

Distance between the board's edges on `le-underside` and on the factory plan: left 0.0102, right 0.0233, rear 0.0289. Screws at the left edge on `le-motor`, up to 0.0133 from the plan's. Largest error with which each fit foretold the marks it leaves out, those at the right rail or the corners of the board: `le-top` 0.0078, `le-lit` 0.008, `le-shop` 0.0135, `lighting-plan` 0.0303, `top-plan` 0.0301.

## Placements

| Device | x | y | Status | Position | Basis |
| --- | ---: | ---: | --- | --- | --- |
| `gi.master` | 0.184 | 0.014 | validated | `gi-rear-left` | measured in the photo register |
| `gi.master` | 0.843 | 0.014 | validated | `gi-rear-right` | measured in the photo register |
| `gi.master` | 0.148 | 0.095 | validated | `gi-orbit-left` | measured in the photo register |
| `gi.master` | 0.234 | 0.081 | validated | `gi-pop-left` | measured in the photo register |
| `gi.master` | 0.265 | 0.231 | validated | `gi-link-left` | measured in the photo register |
| `gi.master` | 0.392 | 0.244 | validated | `gi-center` | measured in the photo register |
| `gi.master` | 0.292 | 0.058 | validated | `gi-lane-1` | measured in the photo register |
| `gi.master` | 0.388 | 0.065 | validated | `gi-lane-2` | measured in the photo register |
| `gi.master` | 0.473 | 0.067 | validated | `gi-lane-3` | measured in the photo register |
| `gi.master` | 0.559 | 0.066 | validated | `gi-lane-4` | measured in the photo register |
| `gi.master` | 0.039 | 0.344 | validated | `gi-left-1` | measured in the photo register |
| `gi.master` | 0.095 | 0.38 | validated | `gi-left-2` | measured in the photo register |
| `gi.master` | 0.063 | 0.452 | validated | `gi-left-3` | measured in the photo register |
| `gi.master` | 0.042 | 0.51 | validated | `gi-left-4` | measured in the photo register |
| `gi.master` | 0.061 | 0.599 | validated | `gi-left-5` | measured in the photo register |
| `gi.master` | 0.865 | 0.208 | validated | `gi-right-rear` | measured in the photo register |
| `gi.master` | 0.811 | 0.28 | validated | `gi-right-1` | measured in the photo register |
| `gi.master` | 0.894 | 0.526 | validated | `gi-right-2` | measured in the photo register |
| `gi.master` | 0.901 | 0.546 | validated | `gi-right-3` | measured in the photo register |
| `gi.master` | 0.232 | 0.705 | validated | `gi-sling-left-rear` | measured in the photo register |
| `gi.master` | 0.257 | 0.745 | validated | `gi-sling-left-front` | measured in the photo register |
| `gi.master` | 0.746 | 0.706 | validated | `gi-sling-right-rear` | measured in the photo register |
| `gi.master` | 0.723 | 0.743 | validated | `gi-sling-right-front` | measured in the photo register |
| `gi.master` | 0.146 | 0.773 | validated | `gi-guide-left-rear` | measured in the photo register |
| `gi.master` | 0.228 | 0.8 | validated | `gi-guide-left-front` | measured in the photo register |
| `gi.master` | 0.8 | 0.784 | validated | `gi-guide-right-rear` | measured in the photo register |
| `gi.master` | 0.738 | 0.805 | validated | `gi-guide-right-front` | measured in the photo register |
| `gi.master` | 0.227 | 0.678 | validated | `spot-left` | the screw that holds the lamp's bracket on its post, a projection of the bulb, which turns about it |
| `gi.master` | 0.737 | 0.658 | validated | `spot-right` | the lamp's collar on the factory's top view; two machines show it as far from the lamp's post |
| `gi.master` | 0.187 | 0.0 | validated | `panel-bulb-1` | its share of the panel's width in the assembly drawing, laid between the panel's ends on the factory's top view; the panel stands at the rear edge |
| `gi.master` | 0.551 | 0.0 | validated | `panel-bulb-2` | its share of the panel's width in the assembly drawing, laid between the panel's ends on the factory's top view; the panel stands at the rear edge |
| `gi.master` | 0.674 | 0.0 | validated | `panel-bulb-3` | its share of the panel's width in the assembly drawing, laid between the panel's ends on the factory's top view; the panel stands at the rear edge |
| `gi.master` | 0.798 | 0.0 | validated | `panel-bulb-4` | its share of the panel's width in the assembly drawing, laid between the panel's ends on the factory's top view; the panel stands at the rear edge |
| `lamp.3-shoot-again` | 0.490606 | 0.871016 | validated | `l3` | table object, confirmed by the photo register |
| `lamp.4-grace` | 0.489311 | 0.803019 | validated | `l4` | table object, confirmed by the photo register |
| `lamp.5-tsu-tey` | 0.490046 | 0.775875 | validated | `l5` | table object, confirmed by the photo register |
| `lamp.6-mo-at` | 0.490108 | 0.748433 | validated | `l6` | table object, confirmed by the photo register |
| `lamp.7-eytukan` | 0.49032 | 0.721313 | validated | `l7` | table object, confirmed by the photo register |
| `lamp.8-neytiri` | 0.491633 | 0.694519 | validated | `l8` | table object, confirmed by the photo register |
| `lamp.9-jake` | 0.490593 | 0.666413 | validated | `l9` | table object, confirmed by the photo register |
| `lamp.10-navi-i` | 0.204757 | 0.45881 | validated | `l10` | table object, confirmed by the photo register |
| `lamp.11-navi-v` | 0.197404 | 0.486528 | validated | `l11` | table object, confirmed by the photo register |
| `lamp.12-navi-a` | 0.190051 | 0.514483 | validated | `l12` | table object, confirmed by the photo register |
| `lamp.13-navi-n` | 0.183092 | 0.542734 | validated | `l13` | table object, confirmed by the photo register |
| `lamp.14-right-outlane` | 0.881488 | 0.671041 | validated | `l14` | table object, confirmed by the photo register |
| `lamp.15-right-return-lane` | 0.79675 | 0.645379 | validated | `l15` | table object, confirmed by the photo register |
| `lamp.16-right-two-bank-arrow` | 0.718503 | 0.598145 | validated | `l16` | table object, confirmed by the photo register |
| `lamp.17-left-return-lane-r` | 0.18695 | 0.658666 | validated | `l17` | table object, confirmed by the photo register |
| `lamp.18-left-return-lane-l` | 0.120206 | 0.653066 | validated | `l18` | table object, confirmed by the photo register |
| `lamp.19-left-outlane` | 0.048361 | 0.691689 | validated | `l19` | table object, confirmed by the photo register |
| `lamp.21-right-two-bank-bottom-target` | 0.794232 | 0.563551 | validated | `l21` | table object, confirmed by the photo register |
| `lamp.22-right-two-bank-top-target` | 0.784566 | 0.535861 | validated | `l22` | table object, confirmed by the photo register |
| `lamp.23-extra-ball` | 0.205179 | 0.261519 | validated | `l23` | table object, confirmed by the photo register |
| `lamp.24-navi` | 0.302713 | 0.636794 | validated | `l24` | table object, confirmed by the photo register |
| `lamp.26-left-four-bank-arrow` | 0.227358 | 0.590894 | validated | `l26` | table object, confirmed by the photo register |
| `lamp.27-amp-suit-x` | 0.546577 | 0.531511 | validated | `l27` | table object, confirmed by the photo register |
| `lamp.28-captive-ball-x` | 0.651375 | 0.534054 | validated | `l28` | table object, confirmed by the photo register |
| `lamp.29-link-x` | 0.448355 | 0.489142 | validated | `l29` | table object, confirmed by the photo register |
| `lamp.30-amp-suit-arrow` | 0.568368 | 0.486411 | validated | `l30` | table object, confirmed by the photo register |
| `lamp.31-captive-ball-arrow` | 0.686702 | 0.49159 | validated | `l31` | table object, confirmed by the photo register |
| `lamp.32-right-orbit-x` | 0.767487 | 0.501427 | validated | `l32` | table object, confirmed by the photo register |
| `lamp.33-right-loop-arrow` | 0.802111 | 0.457354 | validated | `l33` | table object, confirmed by the photo register |
| `lamp.34-eywa` | 0.728551 | 0.437536 | validated | `l34` | table object, confirmed by the photo register |
| `lamp.35-amp-p` | 0.651247 | 0.43508 | validated | `l35` | table object, confirmed by the photo register |
| `lamp.36-amp-m` | 0.596263 | 0.436781 | validated | `l36` | table object, confirmed by the photo register |
| `lamp.37-amp-a` | 0.549382 | 0.424034 | validated | `l37` | table object, confirmed by the photo register |
| `lamp.38-link-arrow` | 0.424333 | 0.443473 | validated | `l38` | table object, confirmed by the photo register |
| `lamp.39-left-orbit-x` | 0.186908 | 0.410505 | validated | `l39` | table object, confirmed by the photo register |
| `lamp.40-left-ramp-x` | 0.343304 | 0.460807 | validated | `l40` | table object, confirmed by the photo register |
| `lamp.41-left-ramp-arrow` | 0.312156 | 0.416686 | validated | `l41` | table object, confirmed by the photo register |
| `lamp.42-left-loop-arrow` | 0.157942 | 0.371003 | validated | `l42` | table object, confirmed by the photo register |
| `lamp.43-link` | 0.392223 | 0.379691 | validated | `l43` | table object, confirmed by the photo register |
| `lamp.47-left-ramp-banshee` | 0.273348 | 0.35463 | validated | `l47` | table object, confirmed by the photo register |
| `lamp.48-light-unobtanium` | 0.463374 | 0.291765 | validated | `l48` | table object, confirmed by the photo register |
| `lamp.49-center-target-arrow` | 0.473082 | 0.348597 | validated | `l49` | table object, confirmed by the photo register |
| `lamp.50-center-target-x` | 0.479694 | 0.392849 | validated | `l50` | table object, confirmed by the photo register |
| `lamp.51-amp-suit-arrow-top` | 0.68143 | 0.273536 | validated | `l51` | table object, confirmed by the photo register |
| `lamp.52-special` | 0.182784 | 0.227682 | validated | `l52` | table object, confirmed by the photo register |
| `lamp.53-amp-multiball` | 0.71073 | 0.214331 | validated | `l53` | table object, confirmed by the photo register |
| `lamp.54-left-top-lane` | 0.36117 | 0.095972 | validated | `l54` | table object, confirmed by the photo register |
| `lamp.55-center-top-lane` | 0.427346 | 0.104674 | validated | `l55` | table object, confirmed by the photo register |
| `lamp.56-right-top-lane` | 0.50336 | 0.103347 | validated | `l56` | table object, confirmed by the photo register |
| `lamp.57-banshee` | 0.38101 | 0.624996 | validated | `l57` | table object, confirmed by the photo register |
| `lamp.58-link` | 0.452981 | 0.616932 | validated | `l58` | table object, confirmed by the photo register |
| `lamp.59-amp` | 0.530136 | 0.61686 | validated | `l59` | table object, confirmed by the photo register |
| `lamp.60-left-pop-bumper` | 0.305714 | 0.141477 | validated | `l60` | table object, confirmed by the photo register |
| `lamp.61-right-pop-bumper` | 0.574984 | 0.135021 | validated | `l61` | table object, confirmed by the photo register |
| `lamp.62-bottom-pop-bumper` | 0.448272 | 0.216258 | validated | `l62` | table object, confirmed by the photo register |
| `lamp.63-valkyrie` | 0.605783 | 0.625215 | validated | `l63` | table object, confirmed by the photo register |
| `lamp.64-seeds` | 0.681766 | 0.636594 | validated | `l64` | table object, confirmed by the photo register |
| `device.1-trough-up-kicker` | 0.869 | 0.866 | validated | `trough-lift` | the axis of the kicker's coil at the last ball on the trough drawing's side view, laid along the trough's opening in the scan |
| `device.2-auto-launch` | 0.955 | 0.904 | validated | `auto-launch` | the rear edge of the launch arm's head on the factory's bottom view, midway between its two prongs, at the end of the shooter lane |
| `device.3-amp-suit-magnet` | 0.621849 | 0.385057 | validated | `Magnet1` | table object, confirmed by the photo register |
| `device.4-amp-suit-right-marching-leg` | 0.81 | 0.196 | validated | `leg-right` | measured in the photo register |
| `device.5-amp-three-bank-motor-relay` | 0.659 | 0.319 | validated | `three-bank` | measured in the photo register |
| `device.6-link-lockup-up` | 0.345 | 0.284 | validated | `link-lock` | measured in the photo register |
| `device.7-link-lockup-latch` | 0.345 | 0.284 | validated | `link-lock` | measured in the photo register |
| `device.9-left-pop-bumper` | 0.310465 | 0.142791 | validated | `sw30` | table object, confirmed by the photo register |
| `device.10-right-pop-bumper` | 0.575565 | 0.133134 | validated | `sw31` | table object, confirmed by the photo register |
| `device.11-bottom-pop-bumper` | 0.443293 | 0.214691 | validated | `sw32` | table object, confirmed by the photo register |
| `device.12-amp-suit-left-marching-leg` | 0.648 | 0.182 | validated | `leg-left` | measured in the photo register |
| `device.13-amp-suit-motor-direction-relay` | 0.692 | 0.09 | validated | `suit-motor` | measured in the photo register |
| `device.14-transporter-motor-reversing-relay` | 0.16 | 0.133 | validated | `pod-motor` | measured in the photo register |
| `device.15-left-flipper` | 0.320378 | 0.831324 | validated | `sw83` | table object, confirmed: the scan's opening for it |
| `device.16-right-flipper` | 0.66372 | 0.829669 | validated | `sw81` | table object, confirmed: the scan's opening for it |
| `device.17-left-slingshot` | 0.274 | 0.718 | validated | `kicker-left` | measured in the photo register |
| `device.18-right-slingshot` | 0.711 | 0.715 | validated | `kicker-right` | measured in the photo register |
| `device.19-amp-suit-motor` | 0.692 | 0.09 | validated | `suit-motor` | measured in the photo register |
| `device.20-link-flasher` | 0.391 | 0.378 | validated | `q20` | measured in the photo register |
| `device.21-backpanel-flashers-x2` | 0.105 | 0.0 | validated | `panel-dome-1` | its share of the panel's width in the assembly drawing, laid between the panel's ends on the factory's top view; the panel stands at the rear edge |
| `device.21-backpanel-flashers-x2` | 0.876 | 0.0 | validated | `panel-dome-2` | its share of the panel's width in the assembly drawing, laid between the panel's ends on the factory's top view; the panel stands at the rear edge |
| `device.22-link-left-flasher` | 0.243 | 0.201 | validated | `q22` | measured in the photo register |
| `device.23-link-right-flasher` | 0.375 | 0.191 | validated | `q23` | measured in the photo register |
| `device.25-pop-bumper-flasher` | 0.444 | 0.143 | validated | `q25` | measured in the photo register |
| `device.26-amp-multiball-flasher` | 0.71 | 0.216 | validated | `q26` | measured in the photo register |
| `device.27-bottom-arch-flashers-x2` | 0.101 | 0.896 | observed | `arch-left` | middle of the window's three corners, triangulated from the photographs |
| `device.27-bottom-arch-flashers-x2` | 0.811 | 0.892 | observed | `arch-right` | middle of the window's three corners, triangulated from the photographs |
| `device.28-amp-suit-flashers-x2` | 0.779945 | 0.232257 | validated | `q28-right` | table object, confirmed by the photo register |
| `device.28-amp-suit-flashers-x2` | 0.631835 | 0.214576 | validated | `q28-left` | table object, confirmed by the photo register |
| `device.29-left-side-flasher` | 0.05 | 0.484 | validated | `q29` | measured in the photo register |
| `device.30-left-blue-flasher` | 0.062 | 0.393 | validated | `q30-rear` | measured in the photo register |
| `device.30-left-blue-flasher` | 0.057 | 0.575 | validated | `q30-front` | measured in the photo register |
| `device.31-right-blue-flasher` | 0.972 | 0.339 | observed | `dome-right-rear` | triangulated from the photographs |
| `device.31-right-blue-flasher` | 0.974 | 0.517 | observed | `dome-right-front` | triangulated from the photographs |
| `device.32-right-side-flasher` | 0.89 | 0.503 | validated | `q32` | measured in the photo register |
| `switch.1-left-return-lane-r` | 0.186581 | 0.707801 | validated | `sw1` | table object, confirmed by the photo register |
| `switch.2-navi-n-target` | 0.090056 | 0.52535 | validated | `sw2` | table object, confirmed by the photo register |
| `switch.3-navi-a-target` | 0.101562 | 0.496719 | validated | `sw3` | table object, confirmed by the photo register |
| `switch.4-navi-v-target` | 0.11206 | 0.469606 | validated | `sw4` | table object, confirmed by the photo register |
| `switch.5-navi-i-target` | 0.124553 | 0.441847 | validated | `sw5` | table object, confirmed by the photo register |
| `switch.7-right-two-bank-bottom-target` | 0.863 | 0.561 | validated | `two-bank-front` | measured in the photo register |
| `switch.8-right-two-bank-top-target` | 0.846 | 0.523 | validated | `two-bank-rear` | measured in the photo register |
| `switch.9-left-orbit-spinner` | 0.128414 | 0.32896 | validated | `sw9` | table object, confirmed: the factory plan's drawing of it |
| `switch.10-left-orbit` | 0.102416 | 0.082506 | validated | `sw10` | table object, confirmed by the photo register |
| `switch.11-left-top-lane` | 0.340902 | 0.060967 | validated | `sw11` | table object, confirmed by the photo register |
| `switch.12-center-top-lane` | 0.431239 | 0.061913 | validated | `sw12` | table object, confirmed by the photo register |
| `switch.13-right-top-lane` | 0.518423 | 0.067114 | validated | `sw13` | table object, confirmed by the photo register |
| `switch.14-link-lockup` | 0.339811 | 0.266371 | validated | `sw14` | table object, confirmed by the photo register |
| `switch.17-center-target` | 0.453127 | 0.260051 | validated | `sw17` | table object, confirmed by the photo register |
| `switch.18-trough-4` | 0.715 | 0.907 | validated | `trough-18` | the end of the switch's actuator on the trough drawing's side view, laid along the trough's opening in the scan |
| `switch.19-trough-3` | 0.761 | 0.894 | validated | `trough-19` | the end of the switch's actuator on the trough drawing's side view, laid along the trough's opening in the scan |
| `switch.20-trough-2` | 0.808 | 0.882 | validated | `trough-20` | the end of the switch's actuator on the trough drawing's side view, laid along the trough's opening in the scan |
| `switch.21-trough-1` | 0.87 | 0.866 | validated | `trough-21` | the beam's light source, carried from the transmitter board to the receiver board by their common screws, on the trough drawing's side view, laid along the trough's opening in the scan |
| `switch.22-trough-jam` | 0.877 | 0.864 | validated | `trough-22` | the beam's light source, carried from the transmitter board to the receiver board by their common screws, on the trough drawing's side view, laid along the trough's opening in the scan |
| `switch.23-shooter-lane` | 0.94958 | 0.88156 | validated | `sw23` | table object, confirmed: the scan's opening for it |
| `switch.24-left-outlane` | 0.047966 | 0.743852 | validated | `sw24` | table object, confirmed by the photo register |
| `switch.25-left-return-lane-l` | 0.120071 | 0.702405 | validated | `sw25` | table object, confirmed by the photo register |
| `switch.26-left-slingshot` | 0.255 | 0.693 | validated | `sling-left-rear` | measured in the photo register |
| `switch.26-left-slingshot` | 0.29 | 0.738 | validated | `sling-left-front` | measured in the photo register |
| `switch.27-right-slingshot` | 0.729 | 0.693 | validated | `sling-right-rear` | measured in the photo register |
| `switch.27-right-slingshot` | 0.696 | 0.737 | validated | `sling-right-front` | measured in the photo register |
| `switch.28-right-return-lane` | 0.799874 | 0.7145 | validated | `sw28` | table object, confirmed by the photo register |
| `switch.29-right-outlane` | 0.88415 | 0.747728 | validated | `sw29` | table object, confirmed by the photo register |
| `switch.30-left-pop-bumper` | 0.310465 | 0.142791 | validated | `sw30` | table object, confirmed by the photo register |
| `switch.31-right-pop-bumper` | 0.575565 | 0.133134 | validated | `sw31` | table object, confirmed by the photo register |
| `switch.32-bottom-pop-bumper` | 0.443293 | 0.214691 | validated | `sw32` | table object, confirmed by the photo register |
| `switch.35-right-orbit` | 0.889747 | 0.069832 | validated | `sw35` | table object, confirmed by the photo register |
| `switch.36-center-amp-target` | 0.730655 | 0.175925 | validated | `sw36` | table object, confirmed: the scan's opening for it |
| `switch.37-left-amp-target` | 0.612371 | 0.263978 | validated | `sw37` | table object, confirmed by the photo register |
| `switch.38-right-amp-target` | 0.752508 | 0.276196 | validated | `sw38` | table object, confirmed by the photo register |
| `switch.39-captive-ball` | 0.77416 | 0.376832 | validated | `sw39` | table object, confirmed by the photo register |
| `switch.40-right-orbit-spinner` | 0.836774 | 0.422809 | validated | `sw40` | table object, confirmed: the factory plan's drawing of it |
| `switch.41-left-ramp-entrance` | 0.129 | 0.145 | observed | `gate-bracket` | triangulated from the photographs |
| `switch.42-amp-three-bank-left-target` | 0.59828 | 0.318706 | validated | `sw42` | table object, confirmed: a third of the bank's slot in the scan |
| `switch.43-amp-three-bank-center-target` | 0.652836 | 0.324586 | validated | `sw43` | table object, confirmed: a third of the bank's slot in the scan |
| `switch.44-amp-three-bank-right-target` | 0.707458 | 0.330496 | validated | `sw44` | table object, confirmed: a third of the bank's slot in the scan |
| `switch.45-amp-three-bank-down` | 0.659 | 0.319 | validated | `three-bank` | measured in the photo register |
| `switch.46-amp-three-bank-up` | 0.659 | 0.319 | validated | `three-bank` | measured in the photo register |
| `switch.47-transporter-down` | 0.073 | 0.158 | validated | `pod-switches` | measured in the photo register |
| `switch.48-transporter-up` | 0.073 | 0.158 | validated | `pod-switches` | measured in the photo register |
| `switch.52-left-ramp-exit` | 0.891 | 0.051 | observed | `gate-exit` | lowest point of the gate's wire, triangulated from two photographs |
| `switch.57-amp-suit-motor-down` | 0.802 | 0.105 | validated | `suit-stack` | between the two switches on the drive-side bracket of the motor in the factory's bottom view |
| `switch.58-amp-suit-motor-up` | 0.802 | 0.105 | validated | `suit-stack` | between the two switches on the drive-side bracket of the motor in the factory's bottom view |
| `switch.d8-alternate-shooter-lane-metal-detector` | 0.95 | 0.848 | observed | `detector` | midway between the lane's two metal strips: across, the scan's slot in the middle of the lane; along, the middle of the right strip, triangulated from two photographs |
| `switch.d12-right-flipper-end-of-stroke` | 0.66372 | 0.829669 | validated | `sw81` | table object, confirmed: the scan's opening for it |
| `switch.d10-left-flipper-end-of-stroke` | 0.320378 | 0.831324 | validated | `sw83` | table object, confirmed: the scan's opening for it |

## Projections

- solenoid 1: Placed at the ball it lifts at the exit end of the trough; the coil stands below it.
- solenoid 5: Placed at the middle of the bank's slot, over the motor the relay switches.
- solenoid 6: Placed at the lock's bracket, which carries both coils upright below the board.
- solenoid 7: Placed at the lock's bracket, which carries both coils upright below the board.
- solenoid 13: Placed at the gear motor whose direction the relay sets.
- solenoid 19: Placed at the gear motor below the board.
- solenoid 14: Placed at the gear motor whose direction the relay sets, below the left orbit.
- solenoid 4: Placed at the foot of the leg it moves.
- solenoid 12: Placed at the foot of the leg it moves.
- solenoid 17: Placed at the kicker's opening in the board; the coil hangs below it.
- solenoid 18: Placed at the kicker's opening in the board; the coil hangs below it.
- solenoid 21: Both lamps are on the upright panel at the rear edge of the playfield, about six inches above the board; the placements are the points of the edge below them.
- gi 0: The four back panel bulbs are on the upright panel at the rear edge of the playfield, about seven and a half inches above the board; their placements are the points of the edge below them. The two spot lamps swivel on their posts over the slingshots. The right one's placement is the point of the board below its collar, where the bulb sits in its reflector; the left one's is the point below the screw that holds it on its post.
- solenoid 27: Each placement is the middle of a lit window of the bottom arch, the visible end of the light; the bulb behind the window is not seen in any picture. The flash lamp test of a real machine names the output 'BOTTOM ARCH (X2)'.
- solenoid 31: The domes stand about three inches above the board on the ramp; the placements are the points of the board below them.
- switch 41: The switch is on the ramp's entry gate, about two inches above the board; the placement is the point of the board below it.
- switch 45: Placed at the middle of the bank's slot; both end switches sit on the bank's motor below it.
- switch 46: Placed at the middle of the bank's slot; both end switches sit on the bank's motor below it.
- switch 47: Both end switches of the pod are one stack beside the crank of its motor, and share one point.
- switch 48: Both end switches of the pod are one stack beside the crank of its motor, and share one point.
- switch 57: Both end switches of the suit are screwed to the motor's drive-side bracket, one on either side of the crank's hub; they share the point between them.
- switch 58: Both end switches of the suit are screwed to the motor's drive-side bracket, one on either side of the crank's hub; they share the point between them.
- switch 72: The sensor is a pair of metal strips, one along each side of the shooter lane; the placement is the point midway between them.
- switch 52: The switch is a gate that stands on the ramp at the rear right corner, about two inches above the board; the placement is the point of the board below the wire the ball pushes.
- solenoid 2: Placed at the end of the shooter lane, where the head of the welded launch arm meets the ball; the coil is below the lane, behind that point.

## Notes

- The board carries 29 general illumination bulbs. The manual's circuit chart prints 10, 7 and 10 for the three playfield circuits. The plan on the same page draws all but the ones over the slingshots and the lane guides. The parts drawing on page 26 shows those over the slingshots, and a photograph of a stripped Pro shows them all.
- The panel behind the playfield has four general illumination bulbs and the two domes of Q21. The chart prints 'Backpanel X10' for its circuit, but the panel's own assembly drawing lists four bulbs and the photograph of the stripped Pro shows the same four. The assembly sets the panel's right bracket further in than the factory's top view draws it; no position uses the brackets.
- That plan also draws a socket near (0.61, 0.24). The bare board has no hole there, and no photograph shows a bulb.
- Lamps 20 and 44-46 (1X, 2X, 4X, 8X in the ROM) have no insert in the scan of the bare Pro board.
- The lighting plan's drawing of the captive ball's wire loop lies .03 from switch 39. The switch is under the slot in the captive ball's lane, which the scan shows exactly at the table's trigger.
- The table's trigger for switch 52 stands on the ramp's straight part at (0.941, 0.167). The manual's ramp assembly (page 19) fixes the only switch of the ramp, a rollunder gate, to the ramp's rear right corner, and photographs show it there. The table's point is not used.
- The table's plunger stands at (0.951, 0.977), below the apron. The factory's bottom view draws the arms of the launch assembly at the end of the shooter lane instead.
- The retained photographs show Limited Editions. The placements they alone give on the Pro are switch 52 and the two blue domes of Q31. The manual, whose drawings and coil chart are the Pro's, lists the same ramp with the same gate and domes.
- Every validated position lies inside what fixes the pictures that measure and confirm it. A triangulated part whose photographs show it beyond their controls is observed, and `beyond_controls_inch` says how far. The two factory plans are also fitted through the corners of the board, and the three photographs from above through marks beside the right rail. Without them each fit foretold them, by the offsets given as held_out under register. The transporter's and the suit's motors lie outside the controls of the underside photographs, but inside the board's edges on one and four screws at the left edge on the other. These fall on the factory plan's.
- The spot lamps over the slingshots swivel on their posts. The right lamp's placement is the one the factory draws, and it stands there on both machines photographed. The left lamp's collar is as far from its post as in the drawing, but turned further left, by 1.1 in on one machine and 0.7 in on the other, and seven more posts show it turned to the right or nearly straight. Its placement is therefore the screw that holds it on its post, not the bulb.
- The trough's side view shows the receiver board of switches 21 and 22 from behind, with three slotted screws and no sensor. The transmitter board is drawn beside it with the same three holes and its two light sources, which give the beams.
- Left slingshot spot lamp: held by a bracket on top of the slingshot's rear post, so it can be turned. It stands differently on 3 machines, up to 0.057 apart by the second reader and 0.056 by the first; the limit is 0.035. The machines stand 0.056 (machine IPDB 5653), 0.024 (machine Pinside 4155259), 0.039 (machine dealer) from the place (0.249, 0.658). That place is the collar on the factory's top view. The limit is the one of the game's photo register, set before this comparison was made. The placement is therefore not the bulb but the lamp's fixed mounting, a projection of the emitter: the screw that holds its bracket on top of the slingshot's rear post, at (0.227, 0.678), which doesn't move when the lamp is turned. Two readers put it up to 0.017 apart on 3 machines. Over every lens that the photographs' controls allow it lies up to 0.013 from the placement with the two readers' own points, which decides, and up to 0.014 with all reads moved the worst way at once. At any height from 50 to 150 VPX units the machines are at most 0.028 apart and 0.029 from the placement, which is taken at 75. The bulb lies 0.038 (machine IPDB 5653), 0.046 (machine Pinside 4155259), 0.029 (machine dealer) from the placement. The hole of that post in the scan of the bare board is at (0.235, 0.678), 0.008 from it.
- The bottom arch's window corners are triangulated from sight lines that miss each other by up to 0.60 in. The limit for sight lines, 0.71 in, is the register's .035 across the board. The table's own apron picture draws the same two windows within .026.

Table objects left out: Light.f20, f22, f23, f25, f26: render lights of the table that stand away from the sockets the factory's lighting plan draws; Light.f29 and f32 pairs: stand at the blue domes of Q30 and Q31; the plan draws the sockets of Q29 and Q32 in the board elsewhere; Light.f30 and f31 pairs: each pair stands at one dome, and the machine has two domes on either side; GI lights: render lights with no socket under them.
