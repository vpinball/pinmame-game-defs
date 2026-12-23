# Count-Down (Gottlieb, 1979) spatial audit

Retained VPX SHA-256 `fdd77369c9b3a2c3bee940860d587717930c5496cd259b06e8494c67c4da39ac`; script `7502b66aadae5c4609c3fb582f5aa25ccb34cd87c42819daa2f55bc08511cb52`; 498-file extraction manifest `77c5838dfac2307242f64ca288c0713597bbec0211d5827acd72e6dc203e7407`.

Bounds: `left=0 top=0 right=952 bottom=1974`. Coordinates are x/952 and y/1974, rounded to six places.

65 devices have 74 placements; 151 devices have a controlled `not_applicable` record.

## Photograph check

No factory location drawing is available, so the positions taken from the table are checked against two photographs of real playfields: a stripped playfield from above and the underside of sample game 01007. Each is checked in one of them or in both, wherever its part can be seen; an empty cell means that it cannot. The exceptions are listed under Projections. Each photograph is fitted with a plane homography ([tool](../../../tools/photo_fit.py)) through parts read in it ([seed](../../../tools/seeds/gottlieb/count-down-1979-photos.json)). The distances below are normalized; the build stops above 0.015 from above and 0.03 from below. A part used for the fit is predicted by the others. A drop target is measured from the line of its bank's slot, inside which the four must also lie in order. The hole kicker and the outhole are checked from below against their coil and switch, which hang a little off the ball's position. The photographs also settle which red target is which, on which the two retained tables disagree: see the [readings of the leads](../../../evidence/excerpts/gottlieb.count-down.1979/playfield-photos.md).

| Placement | Table object | From above | From below |
| --- | --- | ---: | ---: |
| `device.hole-kicker.effect` | `sw41` | 0.0036 | 0.0117 |
| `device.outhole-kicker.effect` | `Drain` |  | 0.0185 |
| `lamp.blue-lane-5000.emitter` | `li35` | 0.0056 | 0.0095 |
| `lamp.blue-targets-5000.emitter` | `li7` | 0.0059 | 0.0016 |
| `lamp.bonus-1000.emitter` | `li23` | 0.0041 | 0.0033 |
| `lamp.bonus-10000.emitter` | `li32` | 0.0039 | 0.0022 |
| `lamp.bonus-2000.emitter` | `li24` | 0.0036 | 0.0049 |
| `lamp.bonus-20000.emitter` | `li33` | 0.005 | 0.0014 |
| `lamp.bonus-2x.emitter` | `li21` | 0.0019 | 0.0015 |
| `lamp.bonus-3000.emitter` | `li25` | 0.0036 | 0.0066 |
| `lamp.bonus-3x.emitter` | `li22` | 0.0046 | 0.0043 |
| `lamp.bonus-4000.emitter` | `li26` | 0.0071 | 0.0043 |
| `lamp.bonus-4x.emitter` | `li20` | 0.0017 | 0.004 |
| `lamp.bonus-5000.emitter` | `li27` | 0.0051 | 0.0034 |
| `lamp.bonus-5x.emitter` | `li19` | 0.0026 | 0.0012 |
| `lamp.bonus-6000.emitter` | `li28` | 0.007 | 0.0035 |
| `lamp.bonus-7000.emitter` | `li29` | 0.008 | 0.007 |
| `lamp.bonus-8000.emitter` | `li30` | 0.0051 | 0.0016 |
| `lamp.bonus-9000.emitter` | `li31` | 0.0061 | 0.0058 |
| `lamp.count-down-bonus.emitter` | `li15` | 0.0015 |  |
| `lamp.extra-ball.emitter` | `li16` | 0.0067 | 0.0152 |
| `lamp.green-lane-5000.emitter` | `li6` | 0.0042 | 0.0016 |
| `lamp.green-targets-5000.emitter` | `li10` | 0.0049 | 0.0022 |
| `lamp.hole-5000.emitter` | `li13` | 0.0007 |  |
| `lamp.left-star-rollover.emitter` | `li12` | 0.0034 | 0.0085 |
| `lamp.red-lane-5000.emitter` | `li5` | 0.0038 | 0.0094 |
| `lamp.red-targets-5000.emitter` | `li9` | 0.005 | 0.0033 |
| `lamp.right-star-rollover.emitter` | `li11` | 0.0036 | 0.0071 |
| `lamp.same-player-shoots-again.emitter` | `li4` | 0.0041 | 0.0026 |
| `lamp.special.emitter` | `li14` | 0.0051 | 0.0284 |
| `lamp.yellow-lane-5000.emitter` | `li36` | 0.0059 | 0.0051 |
| `lamp.yellow-targets-5000.emitter` | `li8` | 0.0044 |  |
| `switch.blue-drop-target-1.sensor` | `sw70` | 0.0057 |  |
| `switch.blue-drop-target-2.sensor` | `sw71` | 0.006 |  |
| `switch.blue-drop-target-3.sensor` | `sw73` | 0.0062 |  |
| `switch.blue-drop-target-4.sensor` | `sw74` | 0.0068 |  |
| `switch.blue-lane-rollover.sensor` | `sw14` | 0.0073 | 0.0057 |
| `switch.count-down-hole.sensor` | `sw41` | 0.0036 | 0.0117 |
| `switch.extra-ball-lane-rollover.sensor` | `sw43` | 0.0029 |  |
| `switch.green-drop-target-1.sensor` | `sw30` | 0.0033 |  |
| `switch.green-drop-target-2.sensor` | `sw31` | 0.003 |  |
| `switch.green-drop-target-3.sensor` | `sw33` | 0.0028 |  |
| `switch.green-drop-target-4.sensor` | `sw34` | 0.0028 |  |
| `switch.green-lane-rollover.sensor` | `sw11` | 0.0006 | 0.0061 |
| `switch.left-star-rollover.sensor` | `sw40` | 0.0034 | 0.0085 |
| `switch.outhole.sensor` | `Drain` |  | 0.0185 |
| `switch.pop-bumper.sensor` | `Bumper1` | 0.0022 |  |
| `switch.red-drop-target-1.sensor` | `sw20` | 0.0044 |  |
| `switch.red-drop-target-2.sensor` | `sw21` | 0.0044 |  |
| `switch.red-drop-target-3.sensor` | `sw23` | 0.0044 |  |
| `switch.red-drop-target-4.sensor` | `sw24` | 0.0041 |  |
| `switch.red-lane-rollover.sensor` | `sw10` | 0.0045 | 0.0096 |
| `switch.right-star-rollover.sensor` | `sw50` | 0.0036 | 0.0071 |
| `switch.special-lane-rollover.sensor` | `sw44` | 0.0106 |  |
| `switch.ten-point-contacts.sensor-1` | `sw53a` | 0.0048 |  |
| `switch.ten-point-contacts.sensor-10` | `sw53j` | 0.0014 |  |
| `switch.ten-point-contacts.sensor-2` | `sw53b` | 0.0054 |  |
| `switch.ten-point-contacts.sensor-3` | `sw53c` | 0.0117 |  |
| `switch.ten-point-contacts.sensor-4` | `sw53d` | 0.0029 |  |
| `switch.ten-point-contacts.sensor-5` | `sw53e` | 0.0027 |  |
| `switch.ten-point-contacts.sensor-6` | `sw53f` | 0.0034 |  |
| `switch.ten-point-contacts.sensor-7` | `sw53g` | 0.0034 |  |
| `switch.ten-point-contacts.sensor-8` | `sw53h` | 0.0082 |  |
| `switch.ten-point-contacts.sensor-9` | `sw53i` | 0.0017 |  |
| `switch.yellow-drop-target-1.sensor` | `sw60` | 0.0078 |  |
| `switch.yellow-drop-target-2.sensor` | `sw61` | 0.0055 |  |
| `switch.yellow-drop-target-3.sensor` | `sw63` | 0.0037 |  |
| `switch.yellow-drop-target-4.sensor` | `sw64` | 0.0015 |  |
| `switch.yellow-lane-rollover.sensor` | `sw13` | 0.0085 | 0.0046 |

## Projections

- `device.blue-drop-target-reset.effect`: centre of the four blue targets the coil raises; the coil itself hangs under the playfield (under_playfield_parts).
- `device.green-drop-target-reset.effect`: centre of the four green targets the coil raises; the coil itself hangs under the playfield (under_playfield_parts).
- `device.red-drop-target-reset.effect`: centre of the four red targets the coil raises; the coil itself hangs under the playfield (under_playfield_parts).
- `device.yellow-drop-target-reset.effect`: centre of the four yellow targets the coil raises; the coil itself hangs under the playfield (under_playfield_parts).
- `lamp.right-star-rollover.emitter`: the lamp stands under the star button of switch 50, which hides it in the photographs; the distances are the button's.
- `lamp.left-star-rollover.emitter`: the lamp stands under the star button of switch 40, which hides it in the photographs; the distances are the button's.
- `switch.outhole.sensor`: the ball's resting place in the outhole; its distance from below is to the switch beside it, and from above it lies inside the outhole opening.
- `device.outhole-kicker.effect`: the ball's resting place in the outhole, where the kicker acts; the coil sits to its right.

## Placement taken from the photograph

- `switch.tilt.sensor`: the contacts of the weighted tilt switch, measured from below; the pendulum tilt on the same circuit hangs in the cabinet. The switch lies in front of the lower flippers and thus outside the parts used for the fit, but behind the outhole corners, on which both photographs agree.

## Outside the controls

The controls end at the hole in the rear and at the lower flippers in front. Two things bound the fit beyond them. The board's rear corners, which played no part in it, come out at the table's corners. The corners of the routed outhole come out in the same places from both photographs, which show different machines. Together with the controls these corners enclose every placement, and the build stops if one lies outside.

| Rear corner | x | y |
| --- | ---: | ---: |
| left | 0.001 | 0.0117 |
| right | 0.9995 | -0.0061 |

| Outhole corner | From above | From below |
| --- | --- | --- |
| front left | 0.4201, 0.9748 | 0.4172, 0.9688 |
| left | 0.3902, 0.9418 | 0.3871, 0.939 |
| rear | 0.6037, 0.8938 |  |
| right | 0.6625, 0.9572 | 0.6568, 0.9523 |
| front right | 0.5945, 0.9726 | 0.5857, 0.9688 |
| inner | 0.5577, 0.946 | 0.5533, 0.942 |

The placed `Drain` lies inside the opening. VPW's table keeps its ball at 0.502108, 0.912094, just behind the opening, so that position was not used.

## Parts seen from below

Approximate positions of parts that no table object stands for, measured in the photograph of the underside.

| Part | x | y |
| --- | ---: | ---: |
| blue bank reset coil | 0.576 | 0.605 |
| bumper coil | 0.453 | 0.267 |
| fuses | 0.838 | 0.111 |
| green bank reset coil | 0.097 | 0.241 |
| hole coil | 0.449 | 0.161 |
| outhole coil | 0.596 | 0.943 |
| outhole switch | 0.453 | 0.935 |
| power transistor, left | 0.37 | 0.021 |
| power transistor, right | 0.463 | 0.016 |
| red bank reset coil | 0.328 | 0.605 |
| relay, left | 0.722 | 0.026 |
| relay, right | 0.853 | 0.019 |
| weighted tilt switch | 0.374 | 0.832 |
| yellow bank reset coil | 0.813 | 0.222 |

## Parts PinMAME does not control

The playfield's general illumination and the flippers have no controller address, so they are listed here and not in the definition. `gi17` is the lamp in the pop bumper; the other sixteen holes are visible in the photograph from above.

| Part | x | y | From above |
| --- | ---: | ---: | ---: |
| `gi1` | 0.719076 | 0.684633 | 0.0011 |
| `gi2` | 0.180209 | 0.685133 | 0.0052 |
| `gi3` | 0.089487 | 0.575933 | 0.0035 |
| `gi4` | 0.086378 | 0.51646 | 0.0019 |
| `gi5` | 0.045963 | 0.437497 | 0.0028 |
| `gi6` | 0.811775 | 0.577432 | 0.002 |
| `gi7` | 0.819029 | 0.518459 | 0.0054 |
| `gi8` | 0.857372 | 0.437497 | 0.0061 |
| `gi9` | 0.802449 | 0.326049 | 0.0067 |
| `gi10` | 0.103995 | 0.328548 | 0.0021 |
| `gi11` | 0.074979 | 0.190112 | 0.003 |
| `gi12` | 0.137156 | 0.15263 | 0.0034 |
| `gi13` | 0.239748 | 0.162125 | 0.0032 |
| `gi14` | 0.634571 | 0.166623 | 0.0043 |
| `gi15` | 0.738199 | 0.135638 | 0.0055 |
| `gi16` | 0.834573 | 0.178618 | 0.0053 |
| `gi17` | 0.452768 | 0.32165 |  |
| `LeftFlipper1` | 0.097223 | 0.420413 | 0.0024 |
| `LeftFlipper2` | 0.270078 | 0.797601 | 0.0042 |
| `RightFlipper1` | 0.809882 | 0.418534 | 0.0064 |
| `RightFlipper2` | 0.633751 | 0.797927 | 0.0023 |

## Decision

author_ready: every used playfield device has a placement that agrees with a photograph of the real playfield, directly or through the part named under the projections, and every other device has a controlled not-applicable record.
