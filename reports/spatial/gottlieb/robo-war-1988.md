# Robo-War spatial evidence

Coverage: **author-ready**. Every used playfield device has a placement that agrees with the factory drawing or with photographs of real playfields, or was measured in them. Every other device has a controlled not-applicable record.

One normalized playfield: x=0 left, x=1 right; y=0 rear/backglass, y=1 apron. Table bounds (0,0)-(1024,2240) from the retained extraction's gamedata.json; normalize by those bounds and round once to six decimals.

143 placements on 87 devices, all validated. The folio 48 callout check agrees with 31 of the 32 it covers, the photographs confirm 47 table positions, and 58 positions are measured in a photograph and 10 from three together.

## Evidence and transformation

vpxtool git:v0.33.3 extracted the retained table completely with a canonical manifest. The embedded script's bindings choose each object; the session's extract_objects.py dumps every object's kind, stored point and file digest to objects.json, and the spatial-mapping excerpt lists every placement's object, raw point and normalized value. The factory location drawing on folio 48 was read independently (107 callouts) and fitted on its three pop-bumper caps and two flipper pivots (control RMS 0.003) and on its own callouts; agreeing placements are validated by tools/drawing_callouts.py. Five photographs of real playfields are fitted with a plane homography (tools/photo_fit.py): the bare reproduction board on the lamp inserts and pop-bumper openings the table models, the other four on those they show and on points read on the reproduction board: cut-outs for the bare original underside, the front view and the wired underside, the two rear corners for the rear view. The table has no part at the edges of the board, so the edges are compared between the photographs instead, and every reading lies inside the points and edges checked this way. Positions measured in a photograph are rounded to three decimals.

- Bank reset coils are placed at the mean of their targets, which lies in the slot of the bank; the hole, outhole and ball-release coils where they meet the ball; the Stargate ramp coil between the two slots of its levers, with a second placement at the LAUNCH ATTACK lamp the raised ramp lights. None is a coil body.
- The twenty Playboard Light Show lamps are placed on relay A, which turns them on, at the centres of their triangular holes in the bare underside. So are the ten Glass Stop lamps that light with them: they stand in the upright panel behind the board, above its plane, and are placed where the sight lines of three photographs meet, on the plane of the panel.
- The kicking-rubber scoring switch (33) has one placement per kicking rubber at the slingshot wall's drag-point centroid.
- Each insert lamp is placed at the centre of its insert, where the hole behind the insert lies; both bulbs of lamps 15-18 are placed at their own brackets. Each pop-bumper lamp is placed on the axis of its bumper.
- A dome's bulb is placed at the foot of its upright socket, which stands on the board.

## Photographs

| Photograph | Controls | Largest leave-one-out distance |
| --- | ---: | ---: |
| board | 35 | 0.0081 |
| underside | 48 | 0.0086 |
| rear | 21 | 0.0083 |
| front | 30 | 0.0074 |
| wired | 28 | 0.0103 |

Distances are normalized. The build stops when a control lies more than 0.012 from where the others put it, when a table position lies more than 0.015 from its hole or slot, when two photographs place one part more than 0.015 apart, when a dome's socket or a light show lamp lies more than 0.03 from its cap or triangle on the factory drawing, when a contact lies more than 0.015 from its bracket on the bare underside, when a measured part lies more than 0.01 from its place in the excerpt, when an edge of the board lies more than 0.02 from the table's bound or more than 0.01 from the middle of its readings, or when a reading lies outside the outline of the points that check its photograph. Those points are the controls and the board's own edges, which no fit uses.

| Board edge | Read at | Photographs |
| --- | --- | --- |
| left | x -0.0198 to -0.0084 | board, front, underside |
| right | x 1.0002 to 1.0061 | front, underside, wired |
| front | y 0.9995 to 1.0028 | board, front |

| Assembly seen as an outline on the bare underside and fitted in the wired one | Distance |
| --- | ---: |
| playboard tilt bracket | 0.0027 |
| right flipper bracket, front left corner | 0.0012 |
| right flipper bracket, front right corner | 0.0047 |
| right flipper bracket, rear right corner | 0.0028 |

## Glass Stop lamps

The ten lamps stand in an upright panel behind the board, above its plane, so one photograph does not place them. Three photographs of complete machines do: the inserts on the board, and in the view from above five marks printed on it, show where each camera stood, and a part lies where its sight lines meet. The build stops when one of these controls lies more than 0.012 from where the others put it, when a line misses that point by more than 0.01, when a part whose place on the board is known lands more than 0.015 from it, or when a lamp lies more than 0.01 from an even, straight row. All ten are placed on the plane of the panel, the mean of their y. Heights are in table units of about 0.5 mm.

| Photograph | Controls | Largest distance from where the others put it |
| --- | ---: | ---: |
| above | 20 | 0.0031 |
| lit | 25 | 0.0040 |
| front | 19 | 0.0038 |

| Known part, its top | Distance from its place | Height |
| --- | ---: | ---: |
| `lamp.top-left-pop-bumper.bumper1` | 0.0036 | 85 |
| `lamp.top-right-pop-bumper.bumper2` | 0.0020 | 86 |
| `lamp.bottom-pop-bumper.bumper3` | 0.0018 | 89 |
| `coil.top-bank-reset-and-right-top-dome.dome` | 0.0132 | 105 |

| Lamp, from the left | Largest miss of a sight line | From the even row | Height |
| --- | ---: | ---: | ---: |
| `relay.aux-lamp-a.glass-stop-1` | 0.0032 | 0.0029 | 142 |
| `relay.aux-lamp-a.glass-stop-10` | 0.0049 | 0.0037 | 144 |
| `relay.aux-lamp-a.glass-stop-2` | 0.0033 | 0.0028 | 143 |
| `relay.aux-lamp-a.glass-stop-9` | 0.0028 | 0.0018 | 143 |
| `relay.aux-lamp-a.glass-stop-3` | 0.0038 | 0.0025 | 142 |
| `relay.aux-lamp-a.glass-stop-8` | 0.0037 | 0.0019 | 140 |
| `relay.aux-lamp-a.glass-stop-4` | 0.0030 | 0.0016 | 139 |
| `relay.aux-lamp-a.glass-stop-7` | 0.0026 | 0.0025 | 137 |
| `relay.aux-lamp-a.glass-stop-5` | 0.0044 | 0.0031 | 136 |
| `relay.aux-lamp-a.glass-stop-6` | 0.0023 | 0.0039 | 134 |

## Table positions the photographs confirm

| Placement | Part | board | underside | rear | front | wired | bracket | drawing |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `coil.alpha-one-reset-and-left-top-dome.alpha1` | slot of the single left drop target, where the coil lifts it | 0.0074 | 0.0028 |  |  |  |  |  |
| `coil.alpha-three-reset-and-left-bottom-dome.alpha-three-targets` | slot of the three right drop targets, where the coil lifts them | 0.0042 | 0.0027 |  |  |  |  |  |
| `coil.alpha-two-reset-and-left-center-dome.alpha-two-targets` | slot of the two center drop targets, where the coil lifts them | 0.0061 | 0.0021 |  |  |  |  |  |
| `coil.ball-release.ballrelease` | right end of the trough's slot, one ball wide, where the coil pushes the ball out | 0.0070 |  |  | 0.0062 |  |  |  |
| `coil.hole-kicker-and-stargate-flashers.kicker` | the hole, out of which the coil kicks the ball | 0.0050 | 0.0049 |  |  |  |  |  |
| `coil.outhole.drain` | lower half of the slot of the outhole switch's plate, where the ball lies that the coil kicks into the trough | 0.0009 |  |  | 0.0045 |  |  |  |
| `coil.top-bank-reset-and-right-top-dome.top-targets` | slot of the four top drop targets, where the coil lifts them | 0.0025 | 0.0024 |  |  |  |  |  |
| `lamp.bonus-1-r.l5` | insert | 0.0018 | 0.0005 |  | 0.0027 | 0.0030 |  |  |
| `lamp.bonus-2-o.l6` | insert | 0.0022 | 0.0035 |  | 0.0024 | 0.0025 |  |  |
| `lamp.bonus-3-b.l7` | insert | 0.0025 | 0.0012 |  | 0.0018 | 0.0068 |  |  |
| `lamp.bonus-4-o.l8` | insert | 0.0021 | 0.0009 |  | 0.0007 | 0.0010 |  |  |
| `lamp.bonus-5-w.l9` | insert | 0.0028 | 0.0013 |  | 0.0015 | 0.0062 |  |  |
| `lamp.bonus-6-a.l10` | insert | 0.0051 | 0.0035 |  | 0.0047 | 0.0046 |  |  |
| `lamp.bonus-7-r.l11` | insert | 0.0023 | 0.0017 |  | 0.0032 | 0.0073 |  |  |
| `lamp.bottom-pop-bumper.bumper3` | pop bumper opening | 0.0081 | 0.0062 |  |  |  |  |  |
| `lamp.center-drop-targets-alpha-ii.l33` | insert | 0.0005 | 0.0015 |  |  | 0.0023 |  |  |
| `lamp.left-drop-target-alpha-i.l34` | insert | 0.0021 | 0.0028 | 0.0021 |  |  |  |  |
| `lamp.left-return-rollover-special.l37` | insert | 0.0014 | 0.0026 |  | 0.0018 | 0.0032 |  |  |
| `lamp.left-side-spot-target-advance-multiplier.l39` | insert | 0.0016 | 0.0018 | 0.0031 | 0.0031 |  |  |  |
| `lamp.left-side-spot-target-special.l35` | insert | 0.0028 | 0.0016 | 0.0022 | 0.0074 | 0.0103 |  |  |
| `lamp.right-drop-targets-alpha-iii.l32` | insert | 0.0013 | 0.0012 |  |  |  |  |  |
| `lamp.right-out-rollover-special.l38` | insert | 0.0024 | 0.0017 |  | 0.0036 | 0.0024 |  |  |
| `lamp.right-return-rollover-advance-multiplier.l41` | insert | 0.0020 | 0.0025 |  | 0.0023 | 0.0006 |  |  |
| `lamp.right-side-rollover-special.l36` | insert | 0.0046 | 0.0032 |  | 0.0041 |  |  |  |
| `lamp.shoot-again.l3` | insert | 0.0078 | 0.0040 |  | 0.0034 | 0.0049 |  |  |
| `lamp.spinner.l44` | insert | 0.0026 | 0.0017 | 0.0029 |  |  |  |  |
| `lamp.stargate-advance-multiplier.l42` | insert |  | 0.0013 | 0.0008 |  |  |  |  |
| `lamp.stargate-battle-station.l43` | insert |  | 0.0021 | 0.0005 |  |  |  |  |
| `lamp.top-drop-target-1-b.l27` | insert | 0.0012 | 0.0023 | 0.0028 |  |  |  |  |
| `lamp.top-drop-target-2-e.l28` | insert | 0.0009 | 0.0019 | 0.0031 |  |  |  |  |
| `lamp.top-drop-target-3-t.l29` | insert | 0.0030 | 0.0006 | 0.0024 |  |  |  |  |
| `lamp.top-drop-target-4-a.l30` | insert | 0.0019 | 0.0016 | 0.0034 |  |  |  |  |
| `lamp.top-drop-targets-base.l31` | insert | 0.0014 | 0.0013 |  |  |  |  |  |
| `lamp.top-left-pop-bumper.bumper1` | pop bumper opening | 0.0042 | 0.0014 |  |  |  |  |  |
| `lamp.top-right-pop-bumper.bumper2` | pop bumper opening | 0.0045 | 0.0030 |  |  |  |  |  |
| `lamp.top-right-rollunder-advance-multiplier.l40` | insert | 0.0060 | 0.0023 | 0.0028 |  |  |  |  |
| `lamp.top-rollover-1-extra-ball.l19` | insert |  | 0.0018 | 0.0001 |  | 0.0034 |  |  |
| `lamp.top-rollover-1-r.l23` | insert | 0.0007 | 0.0016 | 0.0008 |  |  |  |  |
| `lamp.top-rollover-2-extra-ball.l20` | insert |  | 0.0009 | 0.0013 |  | 0.0023 |  |  |
| `lamp.top-rollover-2-o.l24` | insert | 0.0014 | 0.0011 | 0.0022 |  |  |  |  |
| `lamp.top-rollover-3-b.l25` | insert | 0.0027 | 0.0012 | 0.0013 |  |  |  |  |
| `lamp.top-rollover-3-extra-ball.l21` | insert |  | 0.0010 | 0.0024 |  | 0.0030 |  |  |
| `lamp.top-rollover-4-extra-ball.l22` | insert |  | 0.0008 | 0.0010 |  | 0.0066 |  |  |
| `lamp.top-rollover-4-o.l26` | insert | 0.0047 | 0.0012 | 0.0015 |  |  |  |  |
| `switch.left-drop-target.alpha1` | slot of the single left drop target | 0.0074 | 0.0028 |  |  |  |  |  |
| `switch.outhole.drain` | lower half of the slot of the outhole switch's plate, where the ball comes to rest on its lever | 0.0009 |  |  | 0.0045 |  |  |  |
| `switch.stargate-spot-target.stargatetarget` | slot at the rear end of the Stargate lane, in which the round target stands | 0.0060 |  | 0.0125 |  |  |  |  |

## Positions measured in a photograph

| Placement | Part | Measured in | board | underside | rear | front | wired | bracket | drawing |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `gi.playboard-illumination.socket-1` | lamp hole between top rollover lanes 1 and 2 | board |  | 0.0007 |  |  |  |  |  |
| `gi.playboard-illumination.socket-2` | lamp hole between top rollover lanes 2 and 3 | board |  | 0.0011 |  |  |  |  |  |
| `gi.playboard-illumination.socket-3` | lamp hole between top rollover lanes 3 and 4 | board |  | 0.0015 |  |  |  |  |  |
| `gi.playboard-illumination.socket-4` | lamp hole under the plastic left of the top rollover lanes | board |  | 0.0036 |  |  |  |  |  |
| `gi.playboard-illumination.socket-5` | lamp hole under the plastic left of the hole | board |  | 0.0021 |  |  |  |  |  |
| `gi.playboard-illumination.socket-6` | lamp hole under the plastic right of the hole | board |  | 0.0004 |  |  |  |  |  |
| `gi.playboard-illumination.socket-7` | lamp hole beside the spinner | board |  | 0.0032 |  |  |  |  |  |
| `gi.playboard-illumination.socket-8` | lamp hole below the hole | board |  | 0.0007 |  |  |  |  |  |
| `gi.playboard-illumination.socket-9` | lamp hole beside the top drop targets, left | board |  | 0.0018 |  |  |  |  |  |
| `gi.playboard-illumination.socket-10` | lamp hole left edge, above the left spot target | board |  | 0.0016 |  |  |  |  |  |
| `gi.playboard-illumination.socket-11` | lamp hole right edge, above the right side flasher | board |  | 0.0019 |  |  |  |  |  |
| `gi.playboard-illumination.socket-12` | lamp hole left edge, above the left out lane | board |  | 0.0032 |  |  |  |  |  |
| `gi.playboard-illumination.socket-13` | lamp hole left kicking rubber, rear | board |  | 0.0031 |  |  |  |  |  |
| `gi.playboard-illumination.socket-14` | lamp hole right kicking rubber, rear | board |  | 0.0019 |  |  |  |  |  |
| `gi.playboard-illumination.socket-15` | lamp hole left kicking rubber, front | board |  | 0.0051 |  |  |  |  |  |
| `gi.playboard-illumination.socket-16` | lamp hole right kicking rubber, front | board |  | 0.0007 |  |  |  |  |  |
| `flasher.right-side.rpf` | #67 hole at the right edge | board |  | 0.0016 |  |  |  |  |  |
| `flasher.left-side.lpf` | #67 hole at the left edge | board |  | 0.0015 | 0.0015 |  |  |  |  |
| `coil.hole-kicker-and-stargate-flashers.stargate-flasher-1` | rear #67 hole beside the Stargate ramp | board |  | 0.0059 | 0.0011 |  |  |  |  |
| `coil.hole-kicker-and-stargate-flashers.stargate-flasher-2` | front #67 hole beside the Stargate ramp | board |  | 0.0037 | 0.0021 |  |  |  |  |
| `coil.alpha-one-reset-and-left-top-dome.dome` | foot of the socket under the dome | rear |  |  |  |  |  |  | 0.0142 |
| `coil.alpha-two-reset-and-left-center-dome.dome` | foot of the socket under the dome | rear |  |  |  |  |  |  | 0.0103 |
| `coil.alpha-three-reset-and-left-bottom-dome.dome` | foot of the socket under the dome | rear |  |  |  |  |  |  | 0.0132 |
| `coil.top-bank-reset-and-right-top-dome.dome` | foot of the socket under the dome | rear |  |  |  |  |  |  | 0.0135 |
| `lamp.multiplier-8x.l18.bulb-1` | left socket of the oval, at the outline its bracket left | underside |  |  |  |  | 0.0057 |  |  |
| `lamp.multiplier-8x.l18.bulb-2` | right socket of the oval, at the outline its bracket left | underside |  |  |  |  | 0.0052 |  |  |
| `lamp.multiplier-4x.l17.bulb-1` | left socket of the oval, at the outline its bracket left | underside |  |  |  |  | 0.0096 |  |  |
| `lamp.multiplier-4x.l17.bulb-2` | right socket of the oval, at the outline its bracket left | underside |  |  |  |  | 0.0102 |  |  |
| `lamp.multiplier-2x.l16.bulb-1` | left socket of the oval, at the outline its bracket left | underside |  |  |  |  | 0.0043 |  |  |
| `lamp.multiplier-2x.l16.bulb-2` | right socket of the oval, at the outline its bracket left | underside |  |  |  |  | 0.0046 |  |  |
| `lamp.multiplier-1x.l15.bulb-1` | left socket of the oval, at the outline its bracket left | underside |  |  |  |  | 0.0024 |  |  |
| `lamp.multiplier-1x.l15.bulb-2` | right socket of the oval, at the outline its bracket left | underside |  |  |  |  | 0.0066 |  |  |
| `switch.shooter-lane-rollover.shooterlane` | wire of the rollover at the front end of the shooter lane | front |  |  |  |  | 0.0061 |  |  |
| `switch.trough-2.contact` | lever of the trough switch, where it comes up through the trough's slot | front |  |  |  |  | 0.0046 |  |  |
| `switch.right-flipper-switch.rightflipper` | contacts on top of the right flipper's leaf stack | wired |  |  |  |  |  | 0.0065 |  |
| `switch.tilt.playboard-contact` | contact block of the playboard tilt | wired |  |  |  |  |  | 0.0110 |  |
| `coil.stargate-ramp.stargateramp` | middle between the two slots through which the coil's levers lift the ramp | board |  | 0.0022 |  |  |  |  |  |
| `coil.stargate-ramp.launch-attack-lamp` | lamp hole under the LAUNCH ATTACK insert | underside |  |  | 0.0010 |  |  |  |  |
| `relay.aux-lamp-a.light-show-1a` | triangular lamp hole #1, rear one of the pair | underside | 0.0006 |  |  |  |  |  | 0.0051 |
| `relay.aux-lamp-a.light-show-1b` | triangular lamp hole #1, front one of the pair | underside | 0.0063 |  |  |  |  |  | 0.0111 |
| `relay.aux-lamp-a.light-show-2a` | triangular lamp hole #2, rear one of the pair | underside | 0.0031 |  |  |  |  |  | 0.0096 |
| `relay.aux-lamp-a.light-show-2b` | triangular lamp hole #2, front one of the pair | underside | 0.0028 |  |  |  |  |  | 0.0077 |
| `relay.aux-lamp-a.light-show-3a` | triangular lamp hole #3, rear one of the pair | underside | 0.0011 |  |  |  |  |  | 0.0067 |
| `relay.aux-lamp-a.light-show-3b` | triangular lamp hole #3, front one of the pair | underside | 0.0006 |  |  |  |  |  | 0.0024 |
| `relay.aux-lamp-a.light-show-4a` | triangular lamp hole #4, rear one of the pair | underside | 0.0033 |  |  |  |  |  | 0.0088 |
| `relay.aux-lamp-a.light-show-4b` | triangular lamp hole #4, front one of the pair | underside | 0.0023 |  |  |  |  |  | 0.0079 |
| `relay.aux-lamp-a.light-show-5a` | triangular lamp hole #5, rear one of the pair | underside | 0.0038 |  |  |  |  |  | 0.0128 |
| `relay.aux-lamp-a.light-show-5b` | triangular lamp hole #5, front one of the pair | underside | 0.0058 |  |  |  |  |  | 0.0106 |
| `relay.aux-lamp-a.light-show-6a` | triangular lamp hole #6, rear one of the pair | underside | 0.0041 |  |  |  |  |  | 0.0160 |
| `relay.aux-lamp-a.light-show-6b` | triangular lamp hole #6, front one of the pair | underside | 0.0009 |  |  |  |  |  | 0.0015 |
| `relay.aux-lamp-a.light-show-7a` | triangular lamp hole #7, rear one of the pair | underside | 0.0012 |  |  |  |  |  | 0.0124 |
| `relay.aux-lamp-a.light-show-7b` | triangular lamp hole #7, front one of the pair | underside | 0.0035 |  |  |  |  |  | 0.0103 |
| `relay.aux-lamp-a.light-show-8a` | triangular lamp hole #8, rear one of the pair | underside | 0.0054 |  |  |  |  |  | 0.0114 |
| `relay.aux-lamp-a.light-show-8b` | triangular lamp hole #8, front one of the pair | underside | 0.0063 |  |  |  |  |  | 0.0100 |
| `relay.aux-lamp-a.light-show-9a` | triangular lamp hole #9, rear one of the pair | underside | 0.0031 |  |  |  |  |  | 0.0150 |
| `relay.aux-lamp-a.light-show-9b` | triangular lamp hole #9, front one of the pair | underside | 0.0017 |  |  |  |  |  | 0.0025 |
| `relay.aux-lamp-a.light-show-10a` | triangular lamp hole #10, rear one of the pair | underside | 0.0035 |  |  |  |  |  | 0.0119 |
| `relay.aux-lamp-a.light-show-10b` | triangular lamp hole #10, front one of the pair | underside | 0.0036 |  |  |  |  |  | 0.0035 |
