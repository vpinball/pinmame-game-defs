# Sinbad (Gottlieb, 1978) spatial audit

Retained VPX SHA-256 `92c8a862987a058da567a6dc0a9ab79a3288a62f0bb40df1c1604ee51f8587e6`; script `141485632ab55afb2f52cc369602edeb7f206261974d9ca6b01dd69e423bb7df`; 1060-file extraction manifest `0eee8dbba8547931b08f7c129ad49e3e153871af1f40f4b9b5f11977f97b1cf7`.

Bounds: `left=0 top=0 right=952 bottom=1974`. Coordinates are x/952 and y/1974.

63 devices have 107 placements; 167 devices have a controlled `not_applicable` record.

## Method

No factory location drawing is available. The table stretches a squared-up photograph of a real bare board, marked SINBAD 412SS, over its whole playfield. Every hole, insert, slot and opening read in that picture therefore has table coordinates directly, and the table's own objects are compared with it. Four photographs of other playfields test the picture and the objects: a bare board in its cabinet from above, a second bare board from above, the back of the first one, and the underside of a complete game. Each is fitted with a plane homography ([tool](../../../tools/photo_fit.py)) through parts read in it ([seed](../../../tools/seeds/gottlieb/sinbad-1978-photos.json)).

The tables below give, for each photograph, how far a part is from where that photograph shows it. The part itself takes no share in the fit. Holes, slots, screw and nail holes, two printed corners and the marks of the rollovers, bumpers and flippers hold the fits, and from below also the lamp sockets in the round holes of the general illumination. The drilled opening of one insert, that of the red rollover, holds the photograph from below too; its own lamp is checked without it. No lamp in an insert and no star button socket holds a fit. The build stops above 0.015 from above and on the back and 0.03 from below. A `*` marks a part that the other points of the photograph do not surround, in the photograph itself or in table coordinates, so that its value is an extrapolation there. Every placement with values has at least one without it. The drop targets and the three contacts in the notches of their slots have no value at all: they were measured against the playfield picture alone, as the text below the table's heading says. An empty cell means that the part cannot be seen or was not read. The column *Table object* is the distance of the table's own object from the part in the playfield picture, at most 0.006 apart from the exceptions named in the text.

The photographs are held by 58 points (from above), 54 (second board), 32 (back) and 34 (from below). They reach from the nails along the rear edge to the screw holes at the apron (both boards from above) or the bolts of the front hinges (from below). On the back and from below the opening of the ball lane holds the front corner as well. The picture of the table does not show that opening clearly, so its corners come from the photograph of the second board.

## Switches

Rollovers and targets are placed at the table's objects, the 10-point contacts and the stem of the swinging target at their holes and notches in the playfield picture. The table marks the rubber in front of a 10-point contact, so that its object may be as much as 0.035 away. A drop target's value is its distance from the line of its slot, inside which the targets also have to lie in order. The slots and the three notches in them were read in the playfield picture alone; the points of both photographs from above surround all of them. The two standup targets stand in the front part of a large round hole, with a lamp behind them. The photographs give the centre of the hole and the table the target, so the values in the table's column are larger there; the target has to lie inside the rim of its hole.

| Placement | Part | x | y | Table object | From above | Second board | On the back | From below |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `switch.white-drop.sensor` | TW1 | 0.204307 | 0.400836 | 0.0006 |  |  |  |  |
| `switch.yellow-drop-1.sensor` | TY1 | 0.388961 | 0.408953 | 0.0025 |  |  |  |  |
| `switch.yellow-drop-2.sensor` | TY2 | 0.444547 | 0.411082 | 0.0011 |  |  |  |  |
| `switch.purple-drop-1.sensor` | TP1 | 0.634168 | 0.419007 | 0.0022 |  |  |  |  |
| `switch.purple-drop-2.sensor` | TP2 | 0.689199 | 0.421349 | 0.0021 |  |  |  |  |
| `switch.purple-drop-3.sensor` | TP3 | 0.744771 | 0.423698 | 0.0019 |  |  |  |  |
| `switch.red-drop-1.sensor` | TR1 | 0.236607 | 0.296353 | 0.0037 |  |  |  |  |
| `switch.red-drop-2.sensor` | TR2 | 0.256434 | 0.270517 | 0.0045 |  |  |  |  |
| `switch.red-drop-3.sensor` | TR3 | 0.276261 | 0.244871 | 0.0054 |  |  |  |  |
| `switch.red-drop-4.sensor` | TR4 | 0.295693 | 0.219921 | 0.0064 |  |  |  |  |
| `switch.swinging-target.sensor` | swinging target contact | 0.593 | 0.396 |  | 0.0007 | 0.0015 | 0.0002 | 0.0051 |
| `switch.left-yellow-rollovers.sensor-1` | SW40 | 0.569853 | 0.157675 | 0.0012 | 0.0008 | 0.0016 |  |  |
| `switch.left-yellow-rollovers.sensor-2` | SW40b | 0.068954 | 0.707887 | 0.0009 | 0.0021 | 0.0017 |  |  |
| `switch.white-rollover-targets.sensor-1` | SW41 | 0.674895 | 0.157421 | 0.0009 | 0.0031 | 0.0012 |  |  |
| `switch.white-rollover-targets.sensor-2` | TargetSW41a | 0.810447 | 0.204258 | 0.0229 | 0.0012 | 0.0012 * |  |  |
| `switch.white-rollover-targets.sensor-3` | TargetSW41c | 0.101532 | 0.506767 | 0.0162 | 0.0017 | 0.0021 | 0.0008 |  |
| `switch.right-yellow-rollovers.sensor-1` | SW44 | 0.850315 | 0.548632 | 0.0011 | 0.0019 | 0.0 |  |  |
| `switch.right-yellow-rollovers.sensor-2` | SW44b | 0.84892 | 0.70656 | 0.0027 | 0.0009 | 0.0008 |  |  |
| `switch.ten-point-contacts.sensor-1` | SW54a | 0.092 | 0.601 | 0.0028 | 0.0027 | 0.0021 | 0.0019 | 0.001 |
| `switch.ten-point-contacts.sensor-2` | SW54b | 0.207 | 0.356 | 0.0049 | 0.0008 | 0.0005 | 0.0021 | 0.0038 |
| `switch.ten-point-contacts.sensor-3` | SW54c | 0.236 | 0.252 | 0.0101 |  |  |  |  |
| `switch.ten-point-contacts.sensor-4` | SW54d | 0.85 | 0.27 | 0.0042 | 0.0026 | 0.0005 | 0.0005 | 0.0034 |
| `switch.ten-point-contacts.sensor-5` | SW54e | 0.424 | 0.366 | 0.0041 | 0.0021 | 0.002 | 0.0013 |  |
| `switch.ten-point-contacts.sensor-6` | SW54f | 0.418 | 0.395 | 0.0106 |  |  |  |  |
| `switch.ten-point-contacts.sensor-7` | SW54g | 0.668 | 0.373 | 0.0047 | 0.0029 | 0.0014 | 0.0012 | 0.0022 |
| `switch.ten-point-contacts.sensor-8` | SW54h | 0.662 | 0.406 | 0.0218 |  |  |  |  |
| `switch.red-rollover.sensor` | SW70 | 0.36187 | 0.157928 | 0.0003 | 0.0036 | 0.0014 * |  |  |
| `switch.purple-rollover.sensor` | SW71 | 0.466912 | 0.157928 | 0.0005 | 0.0015 | 0.0012 * |  |  |
| `switch.star-rollovers.sensor-1` | SW74a | 0.128676 | 0.391464 | 0.0002 | 0.0034 | 0.0003 |  |  |
| `switch.star-rollovers.sensor-2` | SW74b | 0.11292 | 0.316489 | 0.0012 | 0.0013 | 0.0008 |  |  |
| `switch.star-rollovers.sensor-3` | SW74c | 0.127626 | 0.241515 | 0.0025 | 0.0023 | 0.0007 |  |  |
| `switch.star-rollovers.sensor-4` | SW74d | 0.171744 | 0.169326 | 0.0011 | 0.0008 | 0.002 * |  |  |

## Coils at table objects

A bumper coil sits around the bumper's axis.

| Placement | Part | x | y | Table object | From above | Second board | On the back | From below |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `coil.pop-bumper-left.effect` | Bumper1 | 0.471113 | 0.281915 | 0.0012 | 0.0015 | 0.0018 |  |  |
| `coil.pop-bumper-right.effect` | Bumper2 | 0.689601 | 0.266211 | 0.001 | 0.0028 | 0.001 |  |  |

## Flipper pivots

Not placements: the flipper coils are placed where they hang, in the last section. Their notes name these pivots.

| Placement | Part | x | y | Table object | From above | Second board | On the back | From below |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `RightFlipper` | pivot | 0.634716 | 0.796353 | 0.0016 | 0.0005 | 0.0009 | 0.0012 |  |
| `Flipper1` | pivot | 0.76812 | 0.753673 | 0.0039 | 0.0007 | 0.0014 | 0.0017 |  |
| `LeftFlipper` | pivot | 0.284401 | 0.796353 | 0.001 | 0.0032 | 0.0015 | 0.0011 |  |
| `Flipper2` | pivot | 0.150735 | 0.753673 | 0.0039 | 0.0015 | 0.0006 | 0.0014 * |  |

## Lamps

The table's lights are inserts without a bulb. Each lamp is placed at the centre of its insert in the playfield picture, and the opening drilled behind the insert (on the back) or the socket itself (from below) has to be there too. The sockets stand above the wood, so they come out farther from the middle of the picture from below.

| Placement | Part | x | y | Table object | From above | Second board | On the back | From below |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `lamp.shoot-again.emitter` | L4 | 0.46 | 0.81 | 0.0006 | 0.0004 | 0.0002 | 0.0006 | 0.006 |
| `lamp.red-rollover-special.emitter` | L5 | 0.362 | 0.104 | 0.0002 | 0.0012 |  | 0.0016 * | 0.0038 * |
| `lamp.purple-rollover-extra-ball.emitter` | L6 | 0.465 | 0.104 | 0.0003 | 0.0012 |  |  | 0.0019 * |
| `lamp.top-yellow-rollover.emitter` | L7 | 0.569 | 0.104 | 0.0003 | 0.0005 |  |  | 0.0025 * |
| `lamp.left-yellow-rollover.emitter` | L8 | 0.068 | 0.663 | 0.0004 | 0.0022 | 0.0008 | 0.0005 * | 0.0017 * |
| `lamp.white-rollover.emitter` | L9 | 0.673 | 0.104 | 0.0012 | 0.0018 |  |  | 0.002 * |
| `lamp.upper-white-target.emitter` | L10 | 0.796 | 0.238 | 0.001 | 0.0008 | 0.0015 | 0.0009 | 0.0078 |
| `lamp.left-white-target.emitter` | L11 | 0.152 | 0.539 | 0.0007 | 0.0018 | 0.0018 | 0.0017 | 0.0061 |
| `lamp.advance-1.emitter` | L14 | 0.608 | 0.33 | 0.0008 | 0.0002 | 0.0005 | 0.0008 | 0.0036 |
| `lamp.advance-2.emitter` | L15 | 0.801 | 0.379 | 0.001 | 0.0023 | 0.0017 | 0.0024 | 0.0064 |
| `lamp.advance-3.emitter` | L16 | 0.784 | 0.496 | 0.0006 | 0.0027 | 0.0005 | 0.0022 |  |
| `lamp.advance-4.emitter` | L17 | 0.611 | 0.563 | 0.001 | 0.0016 | 0.0009 | 0.0008 | 0.008 |
| `lamp.advance-5-add-bonus.emitter` | L18 | 0.519 | 0.477 | 0.0014 | 0.0011 | 0.0011 | 0.0015 | 0.0051 |
| `lamp.bonus-5x.emitter` | L19 | 0.234 | 0.567 | 0.0009 | 0.0023 | 0.0016 | 0.0019 | 0.0014 |
| `lamp.bonus-3x.emitter` | L20 | 0.257 | 0.645 | 0.0014 | 0.0012 | 0.0018 | 0.0016 | 0.0025 |
| `lamp.bonus-4x.emitter` | L21 | 0.239 | 0.606 | 0.0011 | 0.0011 | 0.0019 | 0.0012 | 0.0025 |
| `lamp.bonus-2x.emitter` | L22 | 0.287 | 0.684 | 0.0012 | 0.0012 | 0.0012 | 0.001 | 0.0017 |
| `lamp.bonus-1000.emitter` | L23 | 0.461 | 0.75 | 0.0008 | 0.0014 | 0.0018 | 0.0015 | 0.0135 |
| `lamp.bonus-2000.emitter` | L24 | 0.447 | 0.721 | 0.0013 | 0.0018 | 0.0017 | 0.0014 | 0.0119 |
| `lamp.bonus-3000.emitter` | L25 | 0.434 | 0.691 | 0.0003 | 0.0017 | 0.0016 | 0.0004 |  |
| `lamp.bonus-4000.emitter` | L26 | 0.419 | 0.662 | 0.0008 | 0.0016 | 0.0012 | 0.0003 | 0.0094 |
| `lamp.bonus-5000.emitter` | L27 | 0.405 | 0.633 | 0.0009 | 0.0015 | 0.001 | 0.0008 | 0.0074 |
| `lamp.bonus-6000.emitter` | L28 | 0.391 | 0.603 | 0.0014 | 0.0013 | 0.0014 | 0.0009 | 0.0062 |
| `lamp.bonus-7000.emitter` | L29 | 0.377 | 0.575 | 0.0011 | 0.0022 | 0.0024 | 0.0011 | 0.0054 |
| `lamp.bonus-8000.emitter` | L30 | 0.363 | 0.546 | 0.0011 | 0.0021 | 0.0017 | 0.0013 | 0.0067 |
| `lamp.bonus-9000.emitter` | L31 | 0.35 | 0.517 | 0.0004 | 0.0011 | 0.0011 | 0.0007 | 0.0154 |
| `lamp.bonus-10000.emitter` | L32 | 0.336 | 0.488 | 0.0004 | 0.0013 | 0.0011 | 0.0007 | 0.005 |
| `lamp.right-middle-yellow-rollover.emitter` | L33 | 0.85 | 0.497 | 0.0009 | 0.0018 | 0.0032 |  | 0.0113 |
| `lamp.right-lower-yellow-rollover.emitter` | L34 | 0.849 | 0.662 | 0.0007 | 0.0016 | 0.0013 | 0.0016 | 0.004 |

## General illumination

Without a controller address. Lamps in round holes are placed at the centre of the hole in the playfield picture, and the value from below is that of the socket. The lamp of a star button is placed at its socket, measured from below, because it hangs on a bracket at the side of the opening; its value is the distance from the socket to the middle of the button, at most 0.035. For the lamps of the standup targets and the bumpers the values are those of the hole and of the bumper; the bulbs themselves are seen in photographs of lit playfields.

| Placement | Part | x | y |  | From above | Second board | On the back | From below |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `gi.playfield.lane-guide-left` | round hole | 0.31 | 0.157 |  | 0.0008 | 0.001 * | 0.0011 * | 0.0024 |
| `gi.playfield.lane-guide-right` | round hole | 0.726 | 0.157 |  | 0.0012 | 0.001 * |  | 0.0057 * |
| `gi.playfield.left-lower-rollover` | round hole | 0.118 | 0.708 |  | 0.0002 | 0.0004 | 0.001 * | 0.0061 |
| `gi.playfield.left-side-1` | round hole | 0.084 | 0.178 |  | 0.0008 | 0.0016 * | 0.0017 * | 0.0059 * |
| `gi.playfield.left-side-2` | round hole | 0.055 | 0.267 |  | 0.0028 | 0.0003 * | 0.0003 * | 0.0033 * |
| `gi.playfield.left-side-3` | round hole | 0.055 | 0.352 |  | 0.0045 | 0.0023 | 0.0012 * | 0.003 * |
| `gi.playfield.left-side-4` | round hole | 0.068 | 0.563 |  | 0.0024 | 0.0013 | 0.0032 * | 0.003 * |
| `gi.playfield.purple-bank` | round hole | 0.736 | 0.38 |  | 0.0033 | 0.0023 | 0.0008 | 0.0093 |
| `gi.playfield.red-bank` | round hole | 0.215 | 0.232 |  | 0.0026 | 0.0011 | 0.0016 |  |
| `gi.playfield.right-lower-rollover` | round hole | 0.801 | 0.706 |  | 0.0014 | 0.0023 | 0.0009 | 0.009 |
| `gi.playfield.right-middle-rollover` | round hole | 0.799 | 0.549 |  | 0.0021 | 0.0016 |  | 0.0084 |
| `gi.playfield.right-side-1` | round hole | 0.859 | 0.231 |  | 0.0022 | 0.0007 * | 0.0018 * | 0.0066 * |
| `gi.playfield.right-side-2` | round hole | 0.856 | 0.31 |  | 0.0005 | 0.0012 | 0.0017 | 0.0081 * |
| `gi.playfield.top-lanes-1` | round hole | 0.415 | 0.158 |  | 0.0008 | 0.0012 * | 0.0016 * | 0.0018 |
| `gi.playfield.top-lanes-2` | round hole | 0.519 | 0.158 |  | 0.0014 | 0.0011 * | 0.0009 * | 0.002 |
| `gi.playfield.top-lanes-3` | round hole | 0.622 | 0.157 |  | 0.0008 | 0.001 * | 0.0004 * | 0.0024 |
| `gi.playfield.white-target` | round hole | 0.202 | 0.37 |  | 0.0006 | 0.0017 | 0.0013 | 0.0066 |
| `gi.playfield.yellow-bank` | round hole | 0.383 | 0.371 |  | 0.0016 | 0.002 | 0.0006 | 0.005 |
| `gi.playfield.star-rollover-4` | star button socket | 0.181 | 0.165 |  |  |  |  | 0.0111 |
| `gi.playfield.star-rollover-3` | star button socket | 0.141 | 0.239 |  |  |  |  | 0.0156 |
| `gi.playfield.star-rollover-2` | star button socket | 0.116 | 0.313 |  |  |  |  | 0.006 |
| `gi.playfield.star-rollover-1` | star button socket | 0.098 | 0.381 |  |  |  |  | 0.032 |
| `gi.playfield.standup-target-upper-right` | hole of the standup target | 0.828955 | 0.194744 |  | 0.0012 | 0.0012 * |  |  |
| `gi.playfield.standup-target-left` | hole of the standup target | 0.087617 | 0.496529 |  | 0.0017 | 0.0021 | 0.0008 |  |
| `gi.playfield.bumper-left` | bumper cap | 0.471113 | 0.281915 |  | 0.0015 | 0.0018 |  |  |
| `gi.playfield.bumper-right` | bumper cap | 0.689601 | 0.266211 |  | 0.0028 | 0.001 |  |  |

## Measured from below

These parts can be seen in the photograph of the underside only. The points of that photograph surround all of them, both in the photograph itself and in table coordinates.

| Placement | Part | x | y |
| --- | --- | ---: | ---: |
| `coil.left-flippers.effect-1` | lower left flipper coil | 0.345 | 0.771 |
| `coil.left-flippers.effect-2` | upper left flipper coil | 0.207 | 0.725 |
| `coil.outhole.effect` | outhole coil | 0.65 | 0.905 |
| `coil.purple-reset.effect` | purple bank reset coil | 0.814 | 0.526 |
| `coil.red-reset.effect` | red bank reset coil | 0.39 | 0.337 |
| `coil.right-flippers.effect-1` | lower right flipper coil | 0.572 | 0.773 |
| `coil.right-flippers.effect-2` | upper right flipper coil | 0.702 | 0.73 |
| `coil.white-yellow-reset.effect` | white and yellow bank reset coil | 0.11 | 0.498 |
| `switch.left-flippers-end-of-stroke.sensor-1` | lower left flipper end-of-stroke contact | 0.281 | 0.768 |
| `switch.left-flippers-end-of-stroke.sensor-2` | upper left flipper end-of-stroke contact | 0.146 | 0.714 |
| `switch.outhole.sensor` | outhole switch | 0.513 | 0.915 |
| `switch.pop-bumper-left-firing.sensor` | left bumper contacts | 0.473 | 0.241 |
| `switch.pop-bumper-right-firing.sensor` | right bumper contacts | 0.693 | 0.222 |
| `switch.pop-bumpers.sensor-1` | left bumper contacts | 0.473 | 0.241 |
| `switch.pop-bumpers.sensor-2` | right bumper contacts | 0.693 | 0.222 |
| `switch.right-flippers-end-of-stroke.sensor-1` | lower right flipper end-of-stroke contact | 0.625 | 0.763 |
| `switch.right-flippers-end-of-stroke.sensor-2` | upper right flipper end-of-stroke contact | 0.76 | 0.717 |
| `switch.tilt.sensor` | weighted tilt switch, contacts | 0.49 | 0.51 |

Other parts read there, which no placement uses. The two relays lie behind the points that hold the photograph, so their positions are coarse.

| Part | x | y |
| --- | ---: | ---: |
| relay, left | 0.755 | 0.048 |
| relay, right | 0.811 | 0.049 |
| swinging target switch, blade stack | 0.581 | 0.332 |

## Decision

author_ready: every used playfield device has a placement that agrees with a photograph of a real playfield, or was measured in one, and every other device has a controlled not-applicable record.
