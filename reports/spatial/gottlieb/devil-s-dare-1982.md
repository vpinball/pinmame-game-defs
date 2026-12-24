# Devil's Dare spatial evidence

Coverage: **author-ready**. Every used playfield device is placed and every placement has a comparison that could have failed. All but the tilt contact, which only the underside photograph shows, were compared with a second source that shows the part, its opening or its callout.

Player view: x runs from 0 at the left to 1 at the right, y from 0 at the rear to 1 at the apron.

127 placements on 89 devices, all validated. The factory location drawings agree with 46 of the 47 placements they cover, the photographs confirm 45 table positions, and 36 positions are measured in a photograph. Object coordinates and source hashes are in the companion JSON.

## Where the positions sit

- **Lamps:** Each controlled playfield lamp sits at its insert, as the table's textured overlay places it, or at the bumper centre for lamp 16. Both photographs of a bare board show the insert there, and the underside photograph shows 35 of the sockets behind the inserts.
- **Illumination:** The table's 18 illumination bulbs are not used. The bulbs are placed at the lamp holes of the bare board: 24 small holes, each with a socket or a bulb in another photograph, and the three pop bumper openings.
- **Ball saver:** The two red arrows of the left outlane have no address of their own. A contact of relay B lights them, so they are placed on the relay.
- **Coils:** Drop bank resets use the middle target of their bank and the two hole kickers use their hole. They mark where the mechanism acts, not a coil centre. The outhole kicker and the ball release are placed at the cut-outs their coils lie over.
- **Contacts:** The two trough switches are placed at the middle of their slots, the rollunder and the right ten point contact at their holes, the left ten point contact at its notch behind the right bank, and the playfield tilt at the base of its leaf switch. Of the retained photographs only the underside one shows the tilt. It is the only weighted blade there, and the factory drawing prints SW57, without a leader, in the same area. Its place is read twice: with the fit of the whole photograph, and from three parts around it alone, the inserts of lamps 3 and 39 and a corner of the outhole cut-out, which the photographs of bare boards place. The outhole switch keeps the table's drain, which lies in the cut-out over the switch blade.

## Not used as socket evidence

- GI_1 to GI_18: the table's illumination bulbs, up to 0.04 from the holes, six fewer than there are holes, and one without a hole (GI_8).
- BallSaveA, BallSaveB and xLBallSaver: script-driven lights; the two arrows are placed at their inserts instead.
- xL50, xL51 and xL55: trough status lights on the table's apron.

## Photographs

`board` is a bare board seen from straight above, `oblique` another bare board, `underside` a complete playfield from below. `fitted` is the part or socket itself in the underside photograph, `drawing` its callout on the factory drawing, and `neighbours` the place that three known parts around it in the same photograph give it.

| Photograph | Controls | Largest leave-one-out distance |
| --- | ---: | ---: |
| board | 41 | 0.0113 |
| oblique | 74 | 0.0124 |
| underside | 39 | 0.0125 |

Distances are normalized. The build stops when a control lies more than 0.014 from where the others put it, a corner of the bare board more than 0.02 from the table's bounds, an edge of the board more than 0.012 from the same edge of the bare board, a table position more than 0.015 from its hole or slot, a hole of one bare board more than 0.01 from the same hole of the other, a fitted part more than 0.015 from its hole, a part more than 0.07 from its callout, more than 0.015 from where its neighbours put it, a measured part more than 0.01 from its place in the excerpt, or when a reading lies outside the outline of the points that check its photograph.

| Bare board | Distance from the table's bounds |
| --- | ---: |
| rear left | 0.0052 |
| rear right | 0.0036 |
| front left | 0.0192 |
| front right | 0.0026 |
| right edge, front end | 0.0064 |

| Photograph | Edge | Distance from the bare board's |
| --- | --- | ---: |
| oblique | left | 0.0063 |
| underside | left | 0.0083 |
| underside | rear | 0.0085 |

## Table positions the photographs confirm

| Placement | Part | board | oblique | underside | fitted | drawing | neighbours |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `coil.top-drop-bank-reset.sw14` | slot of the top bank | 0.0073 | 0.0051 |  |  |  |  |
| `lamp.extra-ball.lamp43` | insert | 0.0013 | 0.0020 | 0.0011 |  |  |  |
| `lamp.hole-capture.lamp34` | insert | 0.0051 | 0.0056 |  |  |  |  |
| `lamp.hole-two-ball-multiball.lamp33` | insert | 0.0044 | 0.0048 |  |  |  |  |
| `lamp.inside-return-rollover.lamp40a` | insert | 0.0020 | 0.0011 | 0.0021 |  |  |  |
| `lamp.inside-return-rollover.lamp40b` | insert | 0.0011 | 0.0027 | 0.0043 |  |  |  |
| `lamp.left-bottom-target-lower.lamp37` | insert | 0.0024 | 0.0008 | 0.0031 |  |  |  |
| `lamp.left-bottom-target-upper.lamp36` | insert | 0.0020 | 0.0014 | 0.0013 |  |  |  |
| `lamp.left-drop-target-1.lamp18` | insert | 0.0042 | 0.0057 |  |  |  |  |
| `lamp.left-drop-target-2.lamp19` | insert | 0.0068 | 0.0094 |  |  |  |  |
| `lamp.left-drop-target-3.lamp20` | insert | 0.0086 | 0.0104 |  |  |  |  |
| `lamp.left-drop-target-4.lamp21` | insert | 0.0075 | 0.0088 |  |  |  |  |
| `lamp.left-drop-target-5.lamp22` | insert | 0.0113 | 0.0124 |  |  |  |  |
| `lamp.left-outside-return-rollover.lamp41` | insert | 0.0024 | 0.0017 | 0.0017 |  |  |  |
| `lamp.left-spin-target.lamp31` | insert | 0.0061 | 0.0048 |  |  |  |  |
| `lamp.left-top-target-1.lamp44` | insert | 0.0056 | 0.0072 | 0.0015 |  |  |  |
| `lamp.left-top-target-2.lamp45` | insert | 0.0052 | 0.0074 | 0.0014 |  |  |  |
| `lamp.left-top-target-3.lamp46` | insert | 0.0066 | 0.0094 | 0.0039 |  |  |  |
| `lamp.left-top-target-4.lamp47` | insert | 0.0057 | 0.0074 | 0.0013 |  |  |  |
| `lamp.multiplier-2x.lamp38` | insert | 0.0031 | 0.0007 | 0.0029 |  |  |  |
| `lamp.multiplier-3x.lamp39` | insert | 0.0036 | 0.0010 | 0.0028 |  |  |  |
| `lamp.pop-bumper.l16a` | pop bumper opening | 0.0025 | 0.0020 |  |  |  |  |
| `lamp.pop-bumper.l16b` | pop bumper opening | 0.0036 | 0.0051 |  |  |  |  |
| `lamp.pop-bumper.l16c` | pop bumper opening | 0.0046 | 0.0039 |  |  |  |  |
| `lamp.right-bottom-target-1.lamp4` | insert | 0.0010 | 0.0006 | 0.0034 |  |  |  |
| `lamp.right-bottom-target-2.lamp5` | insert | 0.0014 | 0.0009 | 0.0036 |  |  |  |
| `lamp.right-bottom-target-3.lamp7` | insert | 0.0023 | 0.0009 | 0.0043 |  |  |  |
| `lamp.right-bottom-target-4.lamp6` | insert | 0.0012 | 0.0021 | 0.0039 |  |  |  |
| `lamp.right-drop-target-1.lamp26` | insert | 0.0053 | 0.0042 |  |  |  |  |
| `lamp.right-drop-target-2.lamp27` | insert | 0.0030 | 0.0047 |  |  |  |  |
| `lamp.right-drop-target-3.lamp28` | insert | 0.0075 | 0.0080 |  |  |  |  |
| `lamp.right-drop-target-4.lamp29` | insert | 0.0061 | 0.0075 |  |  |  |  |
| `lamp.right-drop-target-5.lamp30` | insert | 0.0021 | 0.0039 |  |  |  |  |
| `lamp.right-outside-return-rollover.lamp17` | insert | 0.0023 | 0.0021 | 0.0054 |  |  |  |
| `lamp.right-outside-rollover-special.lamp15` | insert | 0.0005 | 0.0009 | 0.0024 |  |  |  |
| `lamp.right-spin-target.lamp32` | insert | 0.0041 | 0.0026 |  |  |  |  |
| `lamp.rollunder.lamp42` | insert | 0.0059 | 0.0043 |  |  |  |  |
| `lamp.shoot-again.lamp3` | insert | 0.0106 | 0.0098 | 0.0100 |  |  |  |
| `lamp.top-drop-target-1.lamp23` | insert | 0.0034 | 0.0019 |  |  |  |  |
| `lamp.top-drop-target-2.lamp24` | insert | 0.0026 | 0.0036 |  |  |  |  |
| `lamp.top-drop-target-3.lamp25` | insert | 0.0031 | 0.0035 |  |  |  |  |
| `lamp.top-kicker-capture.lamp35` | insert | 0.0050 | 0.0052 | 0.0039 |  |  |  |
| `switch.kicking-rubber.sw52a` | slot of the upper left kicking rubber | 0.0062 | 0.0076 |  |  |  |  |
| `switch.outhole.drain` | left half of the left leg of the outhole cut-out, where the ball rests; from below, the blade of its switch | 0.0045 |  |  | 0.0125 |  |  |
| `switch.ten-point.sw35b` | hole of the ten point contact right of the right pop bumper | 0.0028 | 0.0017 |  | 0.0032 |  |  |

## Positions measured in a photograph

| Placement | Part | Measured in | board | oblique | underside | fitted | drawing | neighbours |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `gi.playboard-illumination.socket-1` | lamp hole: rear left corner, behind the Captive Pit | board |  | 0.0039 |  |  |  |  |
| `gi.playboard-illumination.socket-2` | lamp hole: rear left corner, beside the Captive Pit | board |  | 0.0020 |  | 0.0084 |  |  |
| `gi.playboard-illumination.socket-3` | lamp hole: behind the Captive Pit, right | board |  | 0.0022 |  |  |  |  |
| `gi.playboard-illumination.socket-4` | lamp hole: left of the left top targets | board |  | 0.0025 |  | 0.0035 |  |  |
| `gi.playboard-illumination.socket-5` | lamp hole: behind the left top targets | board |  | 0.0021 |  | 0.0034 |  |  |
| `gi.playboard-illumination.socket-6` | lamp hole: rear edge, between the left top targets and the top bank | board |  | 0.0025 |  | 0.0033 |  |  |
| `gi.playboard-illumination.socket-7` | lamp hole: right top targets, left | board |  | 0.0021 |  | 0.0024 |  |  |
| `gi.playboard-illumination.socket-8` | lamp hole: right top targets, right | board |  | 0.0013 |  | 0.0040 |  |  |
| `gi.playboard-illumination.socket-9` | lamp hole: rear right corner, beside the top flipper | board |  | 0.0007 |  | 0.0044 |  |  |
| `gi.playboard-illumination.socket-10` | lamp hole: behind the upper left kicking rubber, left | board |  | 0.0019 |  | 0.0018 |  |  |
| `gi.playboard-illumination.socket-11` | lamp hole: behind the upper left kicking rubber, right | board |  | 0.0022 |  | 0.0015 |  |  |
| `gi.playboard-illumination.socket-12` | lamp hole: right edge, below the top flipper | board |  | 0.0012 |  | 0.0035 |  |  |
| `gi.playboard-illumination.socket-13` | lamp hole: rear end of the left bank | board |  | 0.0020 |  | 0.0022 |  |  |
| `gi.playboard-illumination.socket-14` | lamp hole: rear left of the centre plastic | board |  | 0.0011 |  | 0.0018 |  |  |
| `gi.playboard-illumination.socket-15` | lamp hole: rear right of the centre plastic | board |  | 0.0019 |  | 0.0030 |  |  |
| `gi.playboard-illumination.socket-16` | lamp hole: front left of the centre plastic | board |  | 0.0011 |  | 0.0018 |  |  |
| `gi.playboard-illumination.socket-17` | lamp hole: front right of the centre plastic | board |  | 0.0006 |  | 0.0018 |  |  |
| `gi.playboard-illumination.socket-18` | lamp hole: left edge, behind the left bottom targets | board |  | 0.0001 |  | 0.0008 |  |  |
| `gi.playboard-illumination.socket-19` | lamp hole: left edge, between the left bottom targets | board |  | 0.0016 |  | 0.0020 |  |  |
| `gi.playboard-illumination.socket-20` | lamp hole: left edge, in front of the left bottom targets | board |  | 0.0016 |  | 0.0048 |  |  |
| `gi.playboard-illumination.socket-21` | lamp hole: left slingshot, rear | board |  | 0.0014 |  | 0.0078 |  |  |
| `gi.playboard-illumination.socket-22` | lamp hole: right slingshot, rear | board |  | 0.0010 |  | 0.0064 |  |  |
| `gi.playboard-illumination.socket-23` | lamp hole: left slingshot, front | board |  | 0.0007 |  | 0.0054 |  |  |
| `gi.playboard-illumination.socket-24` | lamp hole: right slingshot, front | board |  | 0.0003 |  | 0.0099 |  |  |
| `gi.playboard-illumination.bumper-left` | opening of the left pop bumper | board |  | 0.0014 |  |  |  |  |
| `gi.playboard-illumination.bumper-top` | opening of the top pop bumper | board |  | 0.0016 |  |  |  |  |
| `gi.playboard-illumination.bumper-right` | opening of the right pop bumper | board |  | 0.0012 |  |  |  |  |
| `relay.ball-save.lamp-rear` | rear red arrow in the left outlane | board |  | 0.0009 |  | 0.0051 | 0.0125 |  |
| `relay.ball-save.lamp-front` | front red arrow in the left outlane | board |  | 0.0008 |  | 0.0023 | 0.0134 |  |
| `switch.rollunder.sw16` | hole through which the gate moves the rollunder switch | board |  | 0.0015 |  | 0.0011 |  |  |
| `switch.ten-point.sw35a` | notch in the rear edge of the right bank slot, in which the contact stands | board |  | 0.0065 |  |  |  |  |
| `switch.first-position-trough.photo` | right slot under the trough | board |  | 0.0012 |  | 0.0023 |  |  |
| `switch.third-position-trough.photo` | left slot under the trough | board |  | 0.0004 |  | 0.0000 |  |  |
| `switch.tilt.photo` | base of the leaf switch with a weighted blade | underside |  |  |  |  |  | 0.0050 |
| `coil.outhole-kicker.effect` | right leg of the outhole cut-out, over which the coil lies | board |  | 0.0019 |  | 0.0047 | 0.0483 |  |
| `coil.ball-release.effect` | cut-out over which the ball release coil lies | board |  |  |  | 0.0079 | 0.0189 |  |
