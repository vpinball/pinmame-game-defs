# Joker Poker (Gottlieb, 1978) spatial audit

Retained VPX SHA-256 `dfab53a93623a396010f83c3d062014189cc185083bd5f9296f1a184ee2ed518`; script `07c82d5f27b3c49961676cd8ef6840caf5a0720ecdafe6b3910994a40bed02b1`; 1031-file extraction manifest `debf1ef824468121b6b5d323ed5a6bf2ff545cf3a81eac13314e9aae14926539`.

Bounds: `left=0 top=0 right=952 bottom=1927`. Coordinates are x/952 and y/1927, rounded to six places.

62 devices have 97 placements; 171 devices have a controlled `not_applicable` record.

## Photograph check

No factory location drawing is available, so the positions taken from the table are checked against three photographs of real playfields: an unused bare board from above, the back of the same board, and the underside of a complete game. Each photograph is fitted with a plane homography ([tool](../../../tools/photo_fit.py)) through parts read in it ([seed](../../../tools/seeds/gottlieb/joker-poker-1978-photos.json)). The distances below are normalized; the build stops above 0.015 from above, 0.015 on the back and 0.03 from below. A part that helps to hold a photograph is measured by a fit without it. A drop target is measured from the line of its slot, inside which the targets must also lie in order. An empty cell means that the part was not read there.

| Placement | Table object | From above | On the back | From below |
| --- | --- | ---: | ---: | ---: |
| `coil.pop-bumper-left.effect` | `Bumper1` | 0.0049 | 0.0029 |  |
| `coil.pop-bumper-right.effect` | `Bumper2` | 0.0063 | 0.004 |  |
| `leftslingshot` of `switch.ten-point-contacts` | `LeftSlingShot` | 0.0067 |  |  |
| `signal.left-flipper-48.effect` | `LeftFlipper` | 0.0008 | 0.0007 |  |
| `signal.right-flipper-46.effect-1` | `RightFlipper` | 0.0038 | 0.0017 |  |
| `signal.right-flipper-46.effect-2` | `RightFlipper1` | 0.0028 | 0.0021 |  |
| `sw11` of `switch.a-rollovers` | `sw11` | 0.0041 | 0.0011 | 0.0037 |
| `sw11b` of `switch.a-rollovers` | `sw11b` | 0.0052 | 0.0019 | 0.002 |
| `sw12` of `switch.b-rollovers` | `sw12` | 0.0032 | 0.001 | 0.0038 |
| `sw12b` of `switch.b-rollovers` | `sw12b` | 0.0025 | 0.0019 | 0.0029 |
| `sw12d` of `switch.b-rollovers` | `sw12d` | 0.0046 | 0.0014 | 0.0029 |
| `sw13` of `switch.c-rollovers` | `sw13` | 0.0035 | 0.0013 | 0.0041 |
| `sw13b` of `switch.c-rollovers` | `sw13b` | 0.0037 | 0.0022 | 0.0032 |
| `sw20` of `switch.extra-ball-target` | `sw20` | 0.0093 |  | 0.006 |
| `sw21` of `switch.ten-drop` | `sw21` | 0.0005 |  |  |
| `sw22` of `switch.jack-drop-1` | `sw22` | 0.0013 |  |  |
| `sw23` of `switch.jack-drop-2` | `sw23` | 0.0016 |  |  |
| `sw30` of `switch.special-rollover` | `sw30` | 0.0067 | 0.0029 | 0.0015 |
| `sw31` of `switch.queen-drop-1` | `sw31` | 0.0003 |  |  |
| `sw32` of `switch.queen-drop-2` | `sw32` | 0.0001 |  |  |
| `sw33` of `switch.queen-drop-3` | `sw33` | 0.0007 |  |  |
| `sw41` of `switch.king-drop-1` | `sw41` | 0.0049 |  |  |
| `sw42` of `switch.king-drop-2` | `sw42` | 0.0047 |  |  |
| `sw43` of `switch.king-drop-3` | `sw43` | 0.0047 |  |  |
| `sw44` of `switch.king-drop-4` | `sw44` | 0.005 |  |  |
| `sw50` of `switch.ace-drop-1` | `sw50` | 0.0025 |  |  |
| `sw51` of `switch.ace-drop-2` | `sw51` | 0.003 |  |  |
| `sw52` of `switch.joker-drop` | `sw52` | 0.0032 |  |  |
| `sw53` of `switch.ace-drop-3` | `sw53` | 0.0034 |  |  |
| `sw54` of `switch.ace-drop-4` | `sw54` | 0.0035 |  |  |

## Lamp sockets

The table's lights are inserts without a bulb and mark no socket. Each lamp is therefore placed at the opening drilled through the wood behind its insert, where its socket stands, measured on the back of the bare board. No lamp or insert takes part in that fit. It rests on bumpers, flippers, outhole and lane switches and on the board's own outline, which encloses every opening (see Controls). The insert seen from above, the table's insert and the socket itself in the photograph from below check the result. The sockets seen from below come out as much as 0.01 farther from the middle of that picture, because they stand above the wood. The 5X lamp is the one whose socket cannot be seen: the mechanism of the ten and jacks covers it. Its opening is as clear as the others.

| Placement | x | y | Insert from above | Table's insert | Socket from below |
| --- | ---: | ---: | ---: | ---: | ---: |
| `lamp.aces-bonus.emitter` | 0.494 | 0.559 | 0.002 | 0.0025 | 0.0054 |
| `lamp.bonus-1000.emitter` | 0.526 | 0.754 | 0.0011 | 0.004 | 0.0069 |
| `lamp.bonus-2000.emitter` | 0.536 | 0.707 | 0.003 | 0.0032 | 0.0067 |
| `lamp.bonus-3000.emitter` | 0.548 | 0.659 | 0.0021 | 0.0031 | 0.0059 |
| `lamp.bonus-4000.emitter` | 0.559 | 0.612 | 0.002 | 0.0022 | 0.0064 |
| `lamp.bonus-5000.emitter` | 0.57 | 0.563 | 0.0012 | 0.0024 | 0.0065 |
| `lamp.bonus-5x.emitter` | 0.452 | 0.508 | 0.002 | 0.0016 | hidden |
| `lamp.bottom-a.emitter` | 0.055 | 0.639 | 0.0037 | 0.0017 | 0.001 |
| `lamp.bottom-c.emitter` | 0.85 | 0.639 | 0.0057 | 0.0011 | 0.0047 |
| `lamp.extra-ball.emitter` | 0.774 | 0.203 | 0.0039 | 0.0036 | 0.004 |
| `lamp.jacks-bonus.emitter` | 0.463 | 0.703 | 0.0015 | 0.0041 | 0.004 |
| `lamp.kings-bonus.emitter` | 0.484 | 0.608 | 0.0012 | 0.0028 | 0.0059 |
| `lamp.left-bottom-b.emitter` | 0.119 | 0.627 | 0.0036 | 0.0017 | 0.0026 |
| `lamp.queens-bonus.emitter` | 0.473 | 0.655 | 0.0017 | 0.0027 | 0.0044 |
| `lamp.right-bottom-b.emitter` | 0.783 | 0.627 | 0.006 | 0.002 | 0.0103 |
| `lamp.shoot-again.emitter` | 0.453 | 0.847 | 0.0043 | 0.0036 | 0.0103 |
| `lamp.special.emitter` | 0.851 | 0.288 | 0.0054 | 0.002 | 0.0006 |
| `lamp.tens-bonus.emitter` | 0.45 | 0.75 | 0.0023 | 0.0035 | 0.0063 |
| `lamp.top-a.emitter` | 0.538 | 0.085 | 0.0037 | 0.0022 | 0.0033 |
| `lamp.top-b.emitter` | 0.618 | 0.085 | 0.0025 | 0.0021 | 0.0018 |
| `lamp.top-c.emitter` | 0.697 | 0.085 | 0.0028 | 0.0041 | 0.0025 |

## Projections

These devices are placed at a neighbouring part, named with each.

- `coil.pop-bumper-left.effect`: the axis of the bumper, where the coil pulls the ring down.
- `coil.pop-bumper-right.effect`: the axis of the bumper, where the coil pulls the ring down.
- `leftslingshot` of `switch.ten-point-contacts`: the slot of the kicking rubber's arm, which closes the contact below it; the photograph from below shows the arm's mechanism there, but not which of its blades is the scoring contact.
- `signal.left-flipper-48.effect`: the pivot, which the coil turns; the coil itself sits beside it (left flipper coil, under Parts seen from below).
- `signal.right-flipper-46.effect-1`: the pivot, which the coil turns; the coil itself sits beside it (lower right flipper coil, under Parts seen from below).
- `signal.right-flipper-46.effect-2`: the pivot, which the coil turns; the coil itself is hidden behind the plate of the aces' reset.

## Placements taken from a photograph

- `sw40a` of `switch.ten-point-contacts`: the leaf switch in its hole, measured from above; the table marks the rubber in front of it (sw40a), 0.0031 away, and the underside shows the switch 0.0016 from here.
- `sw40b` of `switch.ten-point-contacts`: the leaf switch in the notch behind the kings, measured from above; the table marks the rubber in front of it (sw40b), 0.0185 away.
- `sw40c` of `switch.ten-point-contacts`: the leaf switch in its hole, measured from above; the table marks the rubber in front of it (sw40c), 0.0056 away, and the underside shows the switch 0.007 from here.
- `sw40d` of `switch.ten-point-contacts`: the leaf switch in the notch behind the queens, measured from above; the table marks the rubber in front of it (sw40d), 0.0327 away, and the underside shows the switch 0.0056 from here.
- `sw40e` of `switch.ten-point-contacts`: the leaf switch in the notch behind the jacks, measured from above; the table marks the rubber in front of it (sw40e), 0.0092 away, and the underside shows the switch 0.0103 from here.
- `sw40f` of `switch.ten-point-contacts`: the leaf switch in its hole, measured from above; the table marks the rubber in front of it (sw40f), 0.0067 away, and the underside shows the switch 0.0284 from here.
- `sw40g` of `switch.ten-point-contacts`: the leaf switch in its hole, measured from above; the table marks the rubber in front of it (sw40g), 0.0068 away, and the underside shows the switch 0.0217 from here.
- `sw40h` of `switch.ten-point-contacts`: the leaf switch in its hole, measured from above; the table marks the rubber in front of it (sw40h), 0.0031 away, and the underside shows the switch 0.0044 from here.
- `sw40i` of `switch.ten-point-contacts`: the leaf switch in the notch behind the aces, measured from above; the table marks the rubber in front of it (sw40i), 0.0222 away.
- `sw40j` of `switch.ten-point-contacts`: the leaf switch in its hole, measured from above; the table marks the rubber in front of it (sw40j), 0.0075 away, and the underside shows the switch 0.0143 from here.
- `coil.outhole.effect`: the outhole coil, measured from below.
- `coil.ten-jacks-reset.effect`: the ten and jacks reset coil, measured from below.
- `coil.queens-reset.effect`: the queens reset coil, measured from below.
- `coil.kings-reset.effect`: the kings reset coil, measured from below.
- `coil.aces-reset.effect`: the aces reset coil, measured from below.
- `coil.kicking-rubber.effect`: the kicking rubber coil, measured from below.
- `switch.kicking-rubber-firing-rear.sensor`: the firing switch, rear of the kicking rubber, measured from above in its hole; the underside shows it 0.0046 from here.
- `switch.kicking-rubber-firing-front.sensor`: the firing switch, front of the kicking rubber, measured from above in its hole; the underside shows it 0.0068 from here.
- `switch.outhole.sensor`: the switch of the outhole, measured from below.
- `switch.pop-bumper-left-firing.sensor`: the contact stack of the left bumper, measured from below.
- `switch.pop-bumper-right-firing.sensor`: the contact stack of the right bumper, measured from below.
- `bumper1` of `switch.pop-bumpers`: the contact stack of the left bumper, which also holds the firing contact.
- `bumper2` of `switch.pop-bumpers`: the contact stack of the right bumper, which also holds the firing contact.
- `switch.left-flipper-end-of-stroke.sensor`: the contact beside the left flipper, measured from below.
- `switch.right-flippers-end-of-stroke.sensor-1`: the contact beside the lower right flipper, measured from below.
- `switch.right-flippers-end-of-stroke.sensor-2`: the contact beside the upper right flipper, measured from below.
- `switch.tilt.sensor`: the contacts of the weighted tilt switch, measured from below; the pendulum tilt on the same address hangs in the cabinet.

## Controls

The photograph from above is held by 84 points: the table objects in the first table, and nail holes and routed corners that can also be seen in the picture the table stretches over its whole playfield (`Playfield.png`). They reach from the rear edge to the notches in front and to both sides. That fit gives the coordinates of the board's rear corners and front notches, which hold the other two photographs out to their edges, and of the two openings and the step in front, which help to hold the one from below. There a clip covers each rear corner, so that reading is coarser than the others. The build stops if a placement or a lamp opening lies outside the points that hold the photograph it was measured in.

Some checks reach beyond the other points that hold the photograph, and are only a coarse confirmation there. On the back: `Drain`. The photograph from above encloses every one of them.

The table lists the largest distances between a point that is not a table object and where all the others put it. For a point on the edge that is an extrapolation, since nothing beyond it holds the photograph.

| Photograph | Point | Distance | Enclosed by the others |
| --- | --- | ---: | --- |
| above | artwork 1 | 0.0145 | no |
| above | artwork 2 | 0.013 | no |
| above | artwork 47 | 0.013 | no |
| above | artwork 6 | 0.0091 | no |
| back | right front notch | 0.0049 | no |
| back | rear left corner | 0.0031 | no |
| back | rear right corner | 0.0028 | no |
| back | left front notch | 0.0018 | no |
| below | rear right corner | 0.0102 | no |
| below | rear left corner | 0.01 | no |
| below | slot, left front | 0.0056 | no |
| below | lane opening, right front | 0.0053 | yes |

Points on the edge, which the others do not enclose: above: `artwork 1`, `artwork 2`, `artwork 6`, `artwork 9`, `artwork 41`, `artwork 44`, `artwork 47`, `artwork 49`; back: `left front notch`, `rear left corner`, `rear right corner`, `right front notch`; below: `left front notch`, `rear left corner`, `rear right corner`, `slot, left front`, `front step, inner corner`, `front step, outer corner`.

## Parts seen from below

Approximate positions of parts that no table object stands for, measured in the photograph of the underside.

| Part | x | y |
| --- | ---: | ---: |
| aces reset coil | 0.444 | 0.209 |
| kicking rubber coil | 0.282 | 0.673 |
| kings reset coil | 0.659 | 0.659 |
| left bumper contacts | 0.225 | 0.275 |
| left flipper coil | 0.173 | 0.78 |
| left flipper end-of-stroke contact | 0.155 | 0.808 |
| lower right flipper coil | 0.724 | 0.773 |
| lower right flipper end-of-stroke contact | 0.75 | 0.801 |
| outhole coil | 0.645 | 0.91 |
| outhole switch | 0.505 | 0.91 |
| queens reset coil | 0.729 | 0.42 |
| relay, left | 0.66 | 0.026 |
| relay, right | 0.764 | 0.026 |
| right bumper contacts | 0.654 | 0.201 |
| ten and jacks reset coil | 0.445 | 0.508 |
| upper right flipper end-of-stroke contact | 0.53 | 0.235 |
| weighted tilt switch, contacts | 0.364 | 0.747 |
| weighted tilt switch, weight | 0.361 | 0.68 |

## General illumination

Without a controller address. The holes are measured from above; the same hole on the back and the socket seen from below check them. The two bumper lamps are placed at the table's bumpers.

| Placement | x | y | On the back | From below |
| --- | ---: | ---: | ---: | ---: |
| `gi.playfield.aces-outer` | 0.115 | 0.162 | 0.0028 | 0.0068 |
| `gi.playfield.aces-rear` | 0.202 | 0.141 | 0.0038 | 0.0061 |
| `gi.playfield.kings-front` | 0.86 | 0.554 | 0.004 | 0.0028 |
| `gi.playfield.kings-rear` | 0.842 | 0.47 | 0.004 | 0.001 |
| `gi.playfield.left-side-1` | 0.046 | 0.239 | 0.004 | 0.0059 |
| `gi.playfield.left-side-2` | 0.043 | 0.33 | 0.0035 | 0.0003 |
| `gi.playfield.left-side-3` | 0.066 | 0.437 | 0.0038 | 0.0034 |
| `gi.playfield.left-side-4` | 0.044 | 0.536 | 0.0027 | 0.0038 |
| `gi.playfield.left-triangle-front` | 0.215 | 0.716 | 0.001 | 0.0065 |
| `gi.playfield.left-triangle-rear` | 0.172 | 0.629 | 0.0018 | 0.0024 |
| `gi.playfield.queens` | 0.519 | 0.333 | 0.0014 | 0.0018 |
| `gi.playfield.right-triangle` | 0.716 | 0.686 | 0.0026 | 0.0004 |
| `gi.playfield.special-lane` | 0.803 | 0.359 | 0.0024 | 0.0017 |
| `gi.playfield.top-lanes-1` | 0.484 | 0.131 | 0.0039 | 0.001 |
| `gi.playfield.top-lanes-2` | 0.576 | 0.131 | 0.0034 | 0.0014 |
| `gi.playfield.top-lanes-3` | 0.658 | 0.131 | 0.0035 | 0.0015 |
| `gi.playfield.top-lanes-4` | 0.751 | 0.132 | 0.0023 | 0.0049 |
| `gi.playfield.bumper-left` | 0.229779 | 0.324728 | Bumper1 |  |
| `gi.playfield.bumper-right` | 0.648897 | 0.253114 | Bumper2 |  |

## Decision

author_ready: every used playfield device has a placement that agrees with a photograph of a real playfield, or was measured in one, and every other device has a controlled not-applicable record.
