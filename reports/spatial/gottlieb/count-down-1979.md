# Count-Down (Gottlieb, 1979) spatial audit

Retained VPX SHA-256 `fdd77369c9b3a2c3bee940860d587717930c5496cd259b06e8494c67c4da39ac`; script `7502b66aadae5c4609c3fb582f5aa25ccb34cd87c42819daa2f55bc08511cb52`; 498-file extraction manifest `77c5838dfac2307242f64ca288c0713597bbec0211d5827acd72e6dc203e7407`.

Bounds: `left=0 top=0 right=952 bottom=1974`. Coordinates are x/952 and y/1974, rounded to six places; positions measured in a photograph are rounded to three.

72 devices have 102 placements; 156 devices have a controlled `not_applicable` record.

## Method

No factory location drawing is available. A part that the ball touches or that the table models is placed at the table's object and checked against photographs. A contact or coil under the board, and each 10-point contact, is placed where a photograph shows it.

Three photographs are used ([readings](../../../tools/seeds/gottlieb/count-down-1979-photos.json)), each fitted with a plane homography ([tool](../../../tools/photo_fit.py)):

- *above*: RightNut's restored playfield, stripped, from above;
- *board*: the same board bare before the restoration, seen whole;
- *below*: the underside of sample game 01007.

All three are held by parts of the table and by points of the picture the table stretches over its playfield: nail holes at the rear, the corners of the print, and the openings at the front. The board's outline, measured on the bare board, holds the photograph from below out to its edges. The distances below are normalized; the build stops above 0.015 from above and on the bare board and above 0.03 from below. A part that holds a fit is checked by a fit without it. An empty cell means that no comparison was made in that photograph, mostly because the part is hidden there.

Every placement lies inside the points that hold the photograph it rests on; the build stops otherwise.

Parts under the board stand off it, and the camera then sees them shifted away from the point it stood over. The published positions are not corrected for this, because the heights are not known. The flipper hubs, whose pivots are known, are an example: `RightFlipper2` +0.0147, +0.0063; `RightFlipper1` +0.0229, -0.0159; `LeftFlipper2` -0.0107, +0.0079; `LeftFlipper1` -0.0247, -0.016. They set no upper limit: a part that stands farther off shifts more. The bumper's coil, read on its lower end, appears 0.0523 from the bumper's axis, around which it sits.

## Placements at the table's objects

A drop target is measured from the line of its bank's slot, inside which the four must also lie in order. The photographs also settle which red target is which, on which the two retained tables disagree: see the [readings of the leads](../../../evidence/excerpts/gottlieb.count-down.1979/playfield-photos.md).

| Placement | Table object | Above | Board | Below |
| --- | --- | ---: | ---: | ---: |
| `device.pop-bumper.effect` | `Bumper1` | 0.0009 |  |  |
| `gi.playfield.emitter-1` | `gi1` | 0.0023 | 0.0042 | 0.0019 |
| `gi.playfield.emitter-10` | `gi10` | 0.0023 | 0.0011 | 0.0054 |
| `gi.playfield.emitter-11` | `gi11` | 0.0018 | 0.0021 | 0.0117 |
| `gi.playfield.emitter-12` | `gi12` | 0.0029 | 0.002 |  |
| `gi.playfield.emitter-13` | `gi13` | 0.0041 | 0.0018 |  |
| `gi.playfield.emitter-14` | `gi14` | 0.0052 | 0.0017 |  |
| `gi.playfield.emitter-15` | `gi15` | 0.0045 | 0.0028 |  |
| `gi.playfield.emitter-16` | `gi16` | 0.004 | 0.0028 | 0.0061 |
| `gi.playfield.emitter-17` | `gi17` |  |  |  |
| `gi.playfield.emitter-2` | `gi2` | 0.0052 | 0.0051 | 0.0045 |
| `gi.playfield.emitter-3` | `gi3` | 0.0027 | 0.0046 | 0.0061 |
| `gi.playfield.emitter-4` | `gi4` | 0.001 | 0.003 | 0.005 |
| `gi.playfield.emitter-5` | `gi5` | 0.0013 | 0.0035 | 0.005 |
| `gi.playfield.emitter-6` | `gi6` | 0.0031 | 0.0046 | 0.0022 |
| `gi.playfield.emitter-7` | `gi7` | 0.0045 | 0.0052 | 0.0045 |
| `gi.playfield.emitter-8` | `gi8` | 0.0038 | 0.0022 | 0.005 |
| `gi.playfield.emitter-9` | `gi9` | 0.0045 | 0.0022 | 0.0054 |
| `lamp.blue-lane-5000.emitter` | `li35` | 0.0073 |  | 0.0064 |
| `lamp.blue-targets-5000.emitter` | `li7` | 0.0071 |  | 0.0027 |
| `lamp.bonus-1000.emitter` | `li23` | 0.007 |  | 0.0058 |
| `lamp.bonus-10000.emitter` | `li32` | 0.005 |  | 0.0036 |
| `lamp.bonus-2000.emitter` | `li24` | 0.0062 |  | 0.006 |
| `lamp.bonus-20000.emitter` | `li33` | 0.0058 |  | 0.0023 |
| `lamp.bonus-2x.emitter` | `li21` | 0.0023 |  | 0.0012 |
| `lamp.bonus-3000.emitter` | `li25` | 0.0052 |  | 0.0034 |
| `lamp.bonus-3x.emitter` | `li22` | 0.0051 |  | 0.004 |
| `lamp.bonus-4000.emitter` | `li26` | 0.009 |  | 0.0054 |
| `lamp.bonus-4x.emitter` | `li20` | 0.0018 |  | 0.0029 |
| `lamp.bonus-5000.emitter` | `li27` | 0.0073 |  | 0.0062 |
| `lamp.bonus-5x.emitter` | `li19` | 0.0027 |  | 0.002 |
| `lamp.bonus-6000.emitter` | `li28` | 0.0081 |  | 0.004 |
| `lamp.bonus-7000.emitter` | `li29` | 0.0092 |  | 0.0063 |
| `lamp.bonus-8000.emitter` | `li30` | 0.006 |  | 0.0029 |
| `lamp.bonus-9000.emitter` | `li31` | 0.0073 |  | 0.0046 |
| `lamp.count-down-bonus.emitter` | `li15` | 0.0009 |  |  |
| `lamp.extra-ball.emitter` | `li16` | 0.0055 |  | 0.0129 |
| `lamp.green-lane-5000.emitter` | `li6` | 0.0048 |  | 0.0022 |
| `lamp.green-targets-5000.emitter` | `li10` | 0.0037 |  | 0.0013 |
| `lamp.hole-5000.emitter` | `li13` | 0.0021 |  |  |
| `lamp.left-star-rollover.emitter` | `li12` | 0.0038 |  | 0.0088 |
| `lamp.red-lane-5000.emitter` | `li5` | 0.004 |  | 0.0028 |
| `lamp.red-targets-5000.emitter` | `li9` | 0.0052 |  | 0.0032 |
| `lamp.right-star-rollover.emitter` | `li11` | 0.0021 |  | 0.0071 |
| `lamp.same-player-shoots-again.emitter` | `li4` | 0.0079 |  | 0.0021 |
| `lamp.special.emitter` | `li14` | 0.005 |  | 0.0055 |
| `lamp.yellow-lane-5000.emitter` | `li36` | 0.0079 |  | 0.0045 |
| `lamp.yellow-targets-5000.emitter` | `li8` | 0.0026 |  |  |
| `switch.blue-drop-target-1.sensor` | `sw70` | 0.0073 |  |  |
| `switch.blue-drop-target-2.sensor` | `sw71` | 0.0076 |  |  |
| `switch.blue-drop-target-3.sensor` | `sw73` | 0.0079 |  |  |
| `switch.blue-drop-target-4.sensor` | `sw74` | 0.0086 |  |  |
| `switch.blue-lane-rollover.sensor` | `sw14` | 0.0049 |  | 0.0088 |
| `switch.count-down-hole.sensor` | `sw41` | 0.0043 |  |  |
| `switch.extra-ball-lane-rollover.sensor` | `sw43` | 0.005 |  |  |
| `switch.green-drop-target-1.sensor` | `sw30` | 0.002 |  |  |
| `switch.green-drop-target-2.sensor` | `sw31` | 0.0017 |  |  |
| `switch.green-drop-target-3.sensor` | `sw33` | 0.0016 |  |  |
| `switch.green-drop-target-4.sensor` | `sw34` | 0.0016 |  |  |
| `switch.green-lane-rollover.sensor` | `sw11` | 0.0018 |  | 0.0074 |
| `switch.left-star-rollover.sensor` | `sw40` | 0.0038 |  | 0.0088 |
| `switch.red-drop-target-1.sensor` | `sw20` | 0.0051 |  |  |
| `switch.red-drop-target-2.sensor` | `sw21` | 0.005 |  |  |
| `switch.red-drop-target-3.sensor` | `sw23` | 0.0049 |  |  |
| `switch.red-drop-target-4.sensor` | `sw24` | 0.0044 |  |  |
| `switch.red-lane-rollover.sensor` | `sw10` | 0.0051 |  | 0.0106 |
| `switch.right-star-rollover.sensor` | `sw50` | 0.0021 |  | 0.0071 |
| `switch.special-lane-rollover.sensor` | `sw44` | 0.0096 |  |  |
| `switch.yellow-drop-target-1.sensor` | `sw60` | 0.0086 |  |  |
| `switch.yellow-drop-target-2.sensor` | `sw61` | 0.0061 |  |  |
| `switch.yellow-drop-target-3.sensor` | `sw63` | 0.0042 |  |  |
| `switch.yellow-drop-target-4.sensor` | `sw64` | 0.002 |  |  |
| `switch.yellow-lane-rollover.sensor` | `sw13` | 0.0093 |  | 0.0078 |

## Placements measured in a photograph

The 10-point contacts are measured from above and compared with the bare board, with the underside where they can be seen, and with the rubber the table marks in front of them.

| Placement | Part | Photograph | Board | Below | Table's rubber |
| --- | --- | --- | ---: | ---: | ---: |
| `device.blue-drop-target-reset.effect` | blue bank reset coil | below |  |  |  |
| `device.green-drop-target-reset.effect` | green bank reset coil | below |  |  |  |
| `device.hole-kicker.effect` | hole coil | below |  |  |  |
| `device.outhole-kicker.effect` | outhole coil | below |  |  |  |
| `device.red-drop-target-reset.effect` | red bank reset coil | below |  |  |  |
| `device.yellow-drop-target-reset.effect` | yellow bank reset coil | below |  |  |  |
| `gi.playfield.emitter-18` | hole lamp socket | below |  |  |  |
| `switch.left-flippers-end-of-stroke.sensor-1` | lower left flipper end-of-stroke contact | below |  |  |  |
| `switch.left-flippers-end-of-stroke.sensor-2` | upper left flipper end-of-stroke contact | below |  |  |  |
| `switch.outhole.sensor` | outhole switch | below |  |  |  |
| `switch.pop-bumper-firing.sensor` | bumper contact stack | below |  |  |  |
| `switch.pop-bumper.sensor` | bumper contact stack | below |  |  |  |
| `switch.right-flippers-end-of-stroke.sensor-1` | lower right flipper end-of-stroke contact | below |  |  |  |
| `switch.right-flippers-end-of-stroke.sensor-2` | upper right flipper end-of-stroke contact | below |  |  |  |
| `switch.ten-point-contacts.sensor-1` | opening of sw53a | above | 0.0023 |  | 0.0064 |
| `switch.ten-point-contacts.sensor-10` | opening of sw53j | above | 0.0043 | 0.0112 | 0.0034 |
| `switch.ten-point-contacts.sensor-2` | opening of sw53b | above | 0.003 |  | 0.0055 |
| `switch.ten-point-contacts.sensor-3` | opening of sw53c | above | 0.0049 |  | 0.0133 |
| `switch.ten-point-contacts.sensor-4` | opening of sw53d | above | 0.0036 |  | 0.0046 |
| `switch.ten-point-contacts.sensor-5` | opening of sw53e | above | 0.004 |  | 0.0009 |
| `switch.ten-point-contacts.sensor-6` | opening of sw53f | above | 0.004 |  | 0.0022 |
| `switch.ten-point-contacts.sensor-7` | opening of sw53g | above | 0.0066 |  | 0.0046 |
| `switch.ten-point-contacts.sensor-8` | opening of sw53h | above | 0.0018 |  | 0.0089 |
| `switch.ten-point-contacts.sensor-9` | opening of sw53i | above | 0.0031 | 0.0048 | 0.0005 |
| `switch.tilt.sensor` | weighted tilt switch | below |  |  |  |
| `virtual.left-flippers-hold-synthetic.effect-1` | lower left flipper coil | below |  |  |  |
| `virtual.left-flippers-hold-synthetic.effect-2` | upper left flipper coil | below |  |  |  |
| `virtual.right-flippers-hold-synthetic.effect-1` | lower right flipper coil | below |  |  |  |
| `virtual.right-flippers-hold-synthetic.effect-2` | upper right flipper coil | below |  |  |  |

## Flipper pivots

Not placements: the flipper coils are placed where they hang. Their notes name these pivots.

| Table object | x | y | Above | Hub, below |
| --- | ---: | ---: | ---: | ---: |
| `RightFlipper2` | 0.633751 | 0.797927 | 0.0035 | 0.016 |
| `RightFlipper1` | 0.809882 | 0.418534 | 0.003 | 0.0279 |
| `LeftFlipper2` | 0.270078 | 0.797601 | 0.0033 | 0.0133 |
| `LeftFlipper1` | 0.097223 | 0.420413 | 0.0002 | 0.0294 |

## Projections

- `lamp.right-star-rollover.emitter`: the lamp stands under the star button of switch 50, which hides it in the photographs; the distances are the button's.
- `lamp.left-star-rollover.emitter`: the lamp stands under the star button of switch 40, which hides it in the photographs; the distances are the button's.
- `device.pop-bumper.effect`: the axis of the bumper, around which the coil sits under the board; the distance is the axis's, and the coil itself was read only at its lower end, which the photograph from below shows shifted.
- `gi.playfield.emitter-17`: the lamp in the pop bumper, at the table's light on the bumper's axis; lit photographs show the cap glowing, but no photograph shows the bulb.

## Outhole

The switch and the kicker's coil are placed under the board. The ball itself comes to rest in the routed opening, whose corners, from above, are:

| Corner | x | y |
| --- | ---: | ---: |
| front left | 0.42 | 0.968 |
| left | 0.3902 | 0.9357 |
| rear | 0.6035 | 0.8879 |
| right | 0.662 | 0.95 |
| front right | 0.5941 | 0.9652 |
| inner | 0.5574 | 0.9393 |

The retained table keeps its ball at 0.455454, 0.953002 (`Drain`), inside the opening and 0.018 from the switch.

## Points that hold the photographs

Beside the table's objects. The distance is from where all other points put it.

| Point | Above | Board | Below |
| --- | ---: | ---: | ---: |
| front hole, left | 0.0021 | 0.003 | 0.004 |
| front hole, right | 0.0019 | 0.0044 |  |
| left notch |  |  | 0.0018 |
| left shoulder |  |  | 0.0008 |
| nail 1 | 0.0009 | 0.0024 |  |
| nail 2 | 0.0034 | 0.0006 |  |
| nail 3 | 0.0046 | 0.0021 |  |
| nail 4 | 0.0027 | 0.0008 |  |
| nail 5 | 0.0038 | 0.0069 |  |
| outhole, front left | 0.0007 | 0.0039 | 0.0027 |
| outhole, front right | 0.003 | 0.0047 | 0.0073 |
| outhole, inner | 0.0041 | 0.0052 | 0.0061 |
| outhole, left | 0.0013 | 0.0027 | 0.0045 |
| outhole, rear | 0.0026 | 0.0036 |  |
| outhole, right | 0.0055 | 0.0046 | 0.0057 |
| print, front tip | 0.001 | 0.0034 |  |
| print, left front | 0.0048 | 0.0044 |  |
| print, left rear | 0.003 | 0.0027 |  |
| print, right front | 0.0028 | 0.0038 |  |
| rear left corner |  |  | 0.0153 |
| rear right corner |  |  | 0.0168 |
| right notch |  |  | 0.0047 |
| right shoulder |  |  | 0.011 |
| trough slot, front left | 0.0038 | 0.0017 | 0.0028 |
| trough slot, front right | 0.0003 | 0.0021 | 0.0009 |
| trough slot, rear left | 0.0031 | 0.0039 | 0.0048 |
| trough slot, rear right | 0.0003 | 0.001 | 0.0019 |

The outermost of these points are not enclosed by the others, so their own distances are extrapolated. The parts they are there to enclose are not: the build stops if one is.

## Parts seen from below

Every part read in the photograph of the underside, placed or not.

| Part | x | y |
| --- | ---: | ---: |
| blue bank reset coil | 0.578 | 0.604 |
| bumper coil | 0.449 | 0.269 |
| bumper contact stack | 0.479 | 0.242 |
| fuses | 0.832 | 0.121 |
| green bank reset coil | 0.091 | 0.244 |
| hole coil | 0.448 | 0.169 |
| hole lamp socket | 0.445 | 0.103 |
| lower left flipper coil | 0.161 | 0.78 |
| lower left flipper end-of-stroke contact | 0.148 | 0.807 |
| lower right flipper coil | 0.747 | 0.778 |
| lower right flipper end-of-stroke contact | 0.759 | 0.806 |
| outhole coil | 0.606 | 0.941 |
| outhole switch | 0.456 | 0.935 |
| power transistor, left | 0.369 | 0.03 |
| power transistor, right | 0.461 | 0.027 |
| red bank reset coil | 0.329 | 0.604 |
| relay, left | 0.717 | 0.038 |
| relay, right | 0.846 | 0.033 |
| upper left flipper coil | 0.227 | 0.332 |
| upper left flipper end-of-stroke contact | 0.139 | 0.353 |
| upper right flipper coil | 0.701 | 0.322 |
| upper right flipper end-of-stroke contact | 0.775 | 0.349 |
| weighted tilt switch | 0.366 | 0.837 |
| yellow bank reset coil | 0.806 | 0.244 |

## Decision

author_ready: every used playfield device has a placement that agrees with a photograph of the real playfield, was measured in one, or stands on the axis of a part that does, as the projections say. Every other device has a controlled not-applicable record.
