# WWF Royal Rumble (Data East 1994) spatial audit

35 switches, 52 lamps and 21 coils have one placement each, except `flasher.drop-targets-flash` with 3 and `flasher.left-ramp-flash` with 2 and `flasher.lower-playfield-flash` with 3 and `flasher.right-macho-madness-flash` with 2 and `flasher.right-orbit-flash` with 2 and `flasher.upper-p-f-right-flash` with 2 and `gi.g-i-relay` with 33 and `lamp.special-left-right-outlanes` with 2, 175 in all, and every one is `validated` except `lamp.enter-the-ramp-yellow-upper-playfield-ready.emitter.1`, `lamp.banzai-orange-left-ramp-qualify.emitter.1`, `lamp.right-orbit-qualify-clear.emitter.1`, `lamp.upper-drop-targets-ready.emitter.1`, `lamp.left-over-eject-yellow.emitter.1`, `lamp.right-over-eject-green.emitter.1`, `coil.6-ball-assembly-lockout.effect.1`, `coil.ball-release-eject.effect.1`, `coil.back-panel-diverter.effect.1`, `coil.upper-playfield-left-diverter.effect.1`, `switch.ball-trough-1-left.sensor.1`, `switch.ball-trough-2.sensor.1`, `switch.ball-trough-3.sensor.1`, `switch.ball-trough-4.sensor.1`, `switch.ball-trough-5.sensor.1`, `switch.ball-trough-6.sensor.1`, `switch.ball-trough-7-right.sensor.1`, `switch.left-ramp-enter.sensor.1`, `switch.left-ramp-exit.sensor.1`, `switch.middle-ramp-enter.sensor.1`, `switch.middle-ramp-exit.sensor.1`, `switch.captive-ball.sensor.1`, `switch.upper-playfield-exit.sensor.1`, which are `observed`. The JSON report lists every position with its checks.

## Method

The frame is the retained table's own playfield picture, a photograph of a real bare board that the table draws edge to edge; the raised ring's board has a second picture of its own, which the table lays over the whole playfield, so a pixel divided by the picture's size is a table coordinate. Every photograph and factory drawing is fitted to it by a homography through parts visible in both. A position is measured on one page and checked on others; generation fails when a check lies more than 0.035 away. A table object supplies a coordinate only when the register confirms it. A placement is `validated` only when a page whose controls surround it confirms it, with every control nearer than 0.02 left out of the fit.

Independent readers measured every picture on enlarged, randomly shifted crops with a pixel grid and neutral numbers. They were given descriptions of the features to look for, no coordinates, no definition and no other reader's result.

The curator paired the reads with the parts through the fits of the pages. Left out are reads that the fit of all others puts on another part: three windows on the manual's drawing and one screw head on the photograph of the new ring. The large round hole beside the oval in the ring's board was read again by a later reader, because the first one had taken the oval.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `board-bare` | Bare board, for-sale topic, picture 1689435 | 137 | 0.0144 | 0.0145 |
| `board-new` | Bare new board, for-sale topic, picture 616933 | 139 | 0.0112 | 0.0114 |
| `parts-drawing` | Major assemblies drawing, printed page 38, PDF page 42 | 38 | 0.0098 | 0.0106 |
| `ring-bare` | Bare ring board, for-sale topic, picture 1689434 | 39 | 0.0117 | 0.0123 |
| `ring-new` | New populated ring from above, advertisement 112220 | 14 | 0.0047 | 0.006 |
| `ring-under` | The same new ring from below, advertisement 112220 | 8 | 0.0031 | 0.0146 |
| `table-playfield` | The table's own playfield picture, a photograph of a bare board drawn edge to edge | frame | - | - |
| `table-ring` | The table's own picture of the raised ring's board, a photograph that the table lays over the whole playfield | frame | - | - |
| `top-a1` | Whole playfield from the front, sale advertisement 220750 | 28 | 0.0155 | 0.0179 |
| `top-a2` | Whole playfield of the same machine, another view | 31 | 0.0091 | 0.0103 |
| `top-b` | Whole playfield from the front, sale advertisement 212251 | 30 | 0.0122 | 0.0142 |
| `top-b2` | Right half of the same machine's playfield | 9 | 0.0066 | 0.0254 |
| `top-b3` | Left half of the same machine's playfield | 8 | 0.0038 | 0.034 |
| `under-a` | Wired underside, sale advertisement 152025 | 62 | 0.0153 | 0.0165 |
| `under-b` | Wired underside, sale advertisement 187331 | 63 | 0.0238 | 0.0261 |
| `under-c` | Wired underside, sale advertisement 131743 | 45 | 0.0192 | 0.021 |

## Projections

- `lamp.rumble-left.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lite-extra-ball.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.no-holds-brawl.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.pandemonium.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.rumble-middle.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.search-for-doink.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.super-pops-sleeper-hold.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.raise-the-undertaker.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.rumble-right.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.tag-team-millions.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.championship-belt-round.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.banzai.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.mode-start-2.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.in-the-ring-under-coffin.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.razor-ramon-left-return.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.top-left-stand-up-g.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.middle-left-s-u-a.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.bottom-left-s-u-t.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.top-right-s-u-t.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.middle-right-s-u-a.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.bottom-right-s-u-g.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.extra-ball.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.macho-man-randy-savage-right-return.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.special-left-right-outlanes.emitter.1`: the two outlane windows in the board, left and right; one bulb stands below each.
- `lamp.special-left-right-outlanes.emitter.2`: the two outlane windows in the board, left and right; one bulb stands below each.
- `lamp.collect-tag.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.left-top-lane.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.middle-top-lane.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.right-top-lane.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.yokozuna-left-ramp.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.doink-left-ramp.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.tatanka-left-ramp.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.jackpot-left.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.bret-hitman-hart-middle-ramp.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.hacksaw-jim-duggan-middle-ramp.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.lex-luger-middle-ramp.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.jackpot-middle.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.crush-right-ramp.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.big-boss-man-rt-ramp.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.shawn-michaels-right-ramp.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.jackpot-right.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.mode-start-1.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.upper-p-f-left-drop-target.emitter.1`: the window in the board of the raised ring, which stands about 100 table units above the playfield.
- `lamp.upper-p-f-mid-drop-target.emitter.1`: the window in the board of the raised ring, which stands about 100 table units above the playfield.
- `lamp.upper-p-f-right-d-t.emitter.1`: the window in the board of the raised ring, which stands about 100 table units above the playfield.
- `lamp.increase-jackpot-up-p-f-arrow-top.emitter.1`: the window in the board of the raised ring, which stands about 100 table units above the playfield.
- `lamp.upper-playfield-exit-up-p-f-arrow-bottom.emitter.1`: the window in the board of the raised ring, which stands about 100 table units above the playfield.
- `lamp.macho-madness.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.m-ball-multi-ball-start.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `lamp.left-turbo-bumper.emitter.1`: the jet bumper's opening in the board; the bulb is in the bumper's body.
- `lamp.bottom-turbo-bumper.emitter.1`: the jet bumper's opening in the board; the bulb is in the bumper's body.
- `lamp.right-turbo-bumper.emitter.1`: the jet bumper's opening in the board; the bulb is in the bumper's body.
- `lamp.wrestle-same-player-shoots-again.emitter.1`: the window in the board; the bulb stands in a socket below it.
- `coil.auto-ball-launch-50v.effect.1`: the shooter lane's slot, where the ball rests; the launcher's plunger strikes it from the front.
- `coil.kicker-eject.effect.1`: the ejector's rectangular opening in the board of the raised ring, which stands about 100 table units above the playfield.
- `coil.vuk-50v.effect.1`: the opening in the board over the ball's seat; the coil and the switch hang below it.
- `coil.super-vuk-50v.effect.1`: the opening in the board over the ball's seat; the coil and the switch hang below it.
- `coil.left-4-bank-drop-target.effect.1`: the second of the four drop targets that it raises.
- `coil.upper-p-f-3-bank-drop-target.effect.1`: the middle one of the three drop targets that it raises.
- `gi.g-i-relay.emitter.1`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.2`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.3`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.4`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.5`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.6`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.7`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.8`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.9`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.10`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.11`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.12`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.13`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.14`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.15`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.16`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.17`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.18`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.19`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.20`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.21`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.22`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.23`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.24`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.25`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.26`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.27`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.28`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.29`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.30`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.31`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.32`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `gi.g-i-relay.emitter.33`: the playfield bulbs that the relay switches, each the hole of its socket in the board; the relay is on the power supply board. Bulbs on plastics, on the ring and in the spotlights are not placed.
- `coil.left-turbo-bumper.effect.1`: the jet bumper's opening in the board.
- `coil.bottom-turbo-bumper.effect.1`: the jet bumper's opening in the board.
- `coil.right-turbo-bumper.effect.1`: the jet bumper's opening in the board.
- `coil.left-slingshot.effect.1`: the slot of the kicker arm in the board.
- `coil.right-slingshot.effect.1`: the slot of the kicker arm in the board.
- `coil.upper-playfield-right-diverter.effect.1`: the hole of the diverter's shaft in the board of the raised ring, which stands about 100 table units above the playfield; the coil and its crank are below.
- `flasher.lower-playfield-flash.emitter.1`: the three sockets under the wrestling federation's logo in the middle of the board.
- `flasher.lower-playfield-flash.emitter.2`: the three sockets under the wrestling federation's logo in the middle of the board.
- `flasher.lower-playfield-flash.emitter.3`: the three sockets under the wrestling federation's logo in the middle of the board.
- `flasher.drop-targets-flash.emitter.1`: the IN THE RING window and the two sockets below the cobweb beside the drop targets.
- `flasher.drop-targets-flash.emitter.2`: the IN THE RING window and the two sockets below the cobweb beside the drop targets.
- `flasher.drop-targets-flash.emitter.3`: the IN THE RING window and the two sockets below the cobweb beside the drop targets.
- `flasher.right-macho-madness-flash.emitter.1`: the round window beside the right ramp and the socket beside the MACHO MADNESS window.
- `flasher.right-macho-madness-flash.emitter.2`: the round window beside the right ramp and the socket beside the MACHO MADNESS window.
- `flasher.super-vuk-flash.emitter.1`: the window in front of the middle scoop.
- `flasher.right-orbit-flash.emitter.1`: the window below the right ramp and the hole at the rear right corner.
- `flasher.right-orbit-flash.emitter.2`: the window below the right ramp and the hole at the rear right corner.
- `flasher.left-ramp-flash.emitter.1`: the two windows below the left ramp's entrance; the manual counts three bulbs, and photographs show two sockets under the pair of windows and none for the third.
- `flasher.left-ramp-flash.emitter.2`: the two windows below the left ramp's entrance; the manual counts three bulbs, and photographs show two sockets under the pair of windows and none for the third.
- `flasher.top-lanes-flash.emitter.1`: the oblong window between the top lanes and the bumpers; the manual counts three bulbs below it.
- `flasher.upper-p-f-right-flash.emitter.1`: the two round holes behind the drop targets in the board of the raised ring, which stands about 100 table units above the playfield.
- `flasher.upper-p-f-right-flash.emitter.2`: the two round holes behind the drop targets in the board of the raised ring, which stands about 100 table units above the playfield.
- `switch.shooter-lane.sensor.1`: the middle of the shooter lane's slot, in which the rollover's wire stands.
- `switch.left-outlane.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.left-return-lane.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.left-slingshot.sensor.1`: the slot of the kicker arm in the board.
- `switch.super-vuk-right-side.sensor.1`: the opening in the board over the ball's seat; the coil and the switch hang below it.
- `switch.left-drop-target-1-d.sensor.1`: the target's face where it stands in the board.
- `switch.left-drop-target-2-a.sensor.1`: the target's face where it stands in the board.
- `switch.left-drop-target-3-e.sensor.1`: the target's face where it stands in the board.
- `switch.left-drop-target-4-d.sensor.1`: the target's face where it stands in the board.
- `switch.right-outlane.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.right-return-lane.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.right-slingshot.sensor.1`: the slot of the kicker arm in the board.
- `switch.next-to-eject-switch.sensor.1`: the ejector's rectangular opening in the board of the raised ring, which stands about 100 table units above the playfield.
- `switch.upper-playfield-rollover.sensor.1`: the rollover's slot in the board of the raised ring, which stands about 100 table units above the playfield.
- `switch.upper-playfield-d-t-lt-wwf.sensor.1`: the drop target's place in the long slot in the board of the raised ring, which stands about 100 table units above the playfield.
- `switch.upper-playfield-d-t-mid-wwf.sensor.1`: the drop target's place in the long slot in the board of the raised ring, which stands about 100 table units above the playfield.
- `switch.upper-playfield-d-t-rt-wwf.sensor.1`: the drop target's place in the long slot in the board of the raised ring, which stands about 100 table units above the playfield.
- `switch.amber-lt-3-bank-stand-up-g.sensor.1`: the target's face where it stands in the board.
- `switch.amber-lt-3-bank-stand-up-a.sensor.1`: the target's face where it stands in the board.
- `switch.amber-lt-3-bank-stand-up-t.sensor.1`: the target's face where it stands in the board.
- `switch.yellow-rt-3-bank-stand-up-t.sensor.1`: the target's face where it stands in the board.
- `switch.yellow-rt-3-bank-stand-up-a.sensor.1`: the target's face where it stands in the board.
- `switch.yellow-rt-3-bank-stand-up-g.sensor.1`: the target's face where it stands in the board.
- `switch.under-trough.sensor.1`: the scoop's opening in the board, from which the ball runs over the switch in the trough below.
- `switch.vuk-middle.sensor.1`: the opening in the board over the ball's seat; the coil and the switch hang below it.
- `switch.right-rollover-bottom-lt-hand.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.right-rollover-top.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.left-turbo-bumper.sensor.1`: the jet bumper's opening in the board.
- `switch.bottom-turbo-bumper.sensor.1`: the jet bumper's opening in the board.
- `switch.right-turbo-bumper.sensor.1`: the jet bumper's opening in the board.
- `switch.left-top-rollover.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.middle-top-rollover.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.right-top-rollover.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.out-of-the-ring.sensor.1`: the slot in the board in which the rollover's wire stands.
- `switch.into-the-ring.sensor.1`: the slot in the board in which the rollover's wire stands.

## Extrapolated placements

- `coil.auto-ball-launch-50v.effect.1`: extrapolated from photographs of two boards that agree within 0.0067 (under-a: 0.1199 beyond its controls, 6 controls held out over 0.2474, worst error 0.0111; under-b: 0.1199 beyond its controls, 17 controls held out over 0.2765, worst error 0.0254).
- `gi.g-i-relay.emitter.2`: extrapolated from photographs of two boards that agree within 0.0021 (board-new: 0.0166 beyond its controls, 2 controls held out over 0.0377, worst error 0.0067; board-bare: 0.016 beyond its controls, 2 controls held out over 0.0377, worst error 0.0075).
- `gi.g-i-relay.emitter.12`: extrapolated from photographs of two boards that agree within 0.0015 (board-new: 0.0162 beyond its controls, 2 controls held out over 0.1066, worst error 0.0043; board-bare: 0.0174 beyond its controls, 2 controls held out over 0.1066, worst error 0.0047).
- `gi.g-i-relay.emitter.23`: extrapolated from photographs of two boards that agree within 0.0011 (board-new: 0.0029 beyond its controls, 2 controls held out over 0.0487, worst error 0.0035; board-bare: 0.0069 beyond its controls, 2 controls held out over 0.0321, worst error 0.0017).
- `gi.g-i-relay.emitter.25`: extrapolated from photographs of two boards that agree within 0.0042 (board-new: 0.0522 beyond its controls, 9 controls held out over 0.1079, worst error 0.004; under-c: 0.0541 beyond its controls, 4 controls held out over 0.127, worst error 0.0049).
- `flasher.right-orbit-flash.emitter.2`: extrapolated from photographs of two boards that agree within 0.0007 (board-new: 0.015 beyond its controls, 2 controls held out over 0.1003, worst error 0.004; board-bare: 0.0165 beyond its controls, 2 controls held out over 0.1003, worst error 0.005).
- `switch.shooter-lane.sensor.1`: extrapolated from photographs of two boards that agree within 0.0067 (under-a: 0.1199 beyond its controls, 6 controls held out over 0.2474, worst error 0.0111; under-b: 0.1199 beyond its controls, 17 controls held out over 0.2765, worst error 0.0254).
- `switch.yellow-rt-3-bank-stand-up-t.sensor.1`: extrapolated from photographs of two boards that agree within 0.0071 (top-a2: 0.0287 beyond its controls, 3 controls held out over 0.0817, worst error 0.0066; top-b2: 0.0287 beyond its controls, 2 controls held out over 0.0693, worst error 0.013).
- `switch.yellow-rt-3-bank-stand-up-a.sensor.1`: extrapolated from photographs of two boards that agree within 0.0117 (top-a2: 0.0376 beyond its controls, 3 controls held out over 0.0817, worst error 0.0066; top-b: 0.0376 beyond its controls, 3 controls held out over 0.0817, worst error 0.0078).
- `switch.yellow-rt-3-bank-stand-up-g.sensor.1`: extrapolated from photographs of two boards that agree within 0.0101 (top-a2: 0.0458 beyond its controls, 9 controls held out over 0.2265, worst error 0.0132; top-b: 0.0458 beyond its controls, 10 controls held out over 0.2265, worst error 0.0154).
- `switch.right-rollover-top.sensor.1`: extrapolated from photographs of two boards that agree within 0.0045 (board-new: 0.0019 beyond its controls, 2 controls held out over 0.0363, worst error 0.0062; under-b: 0.0028 beyond its controls, 2 controls held out over 0.0311, worst error 0.0199).

## Unresolved

- `lamp.enter-the-ramp-yellow-upper-playfield-ready.emitter.1`: the yellow cap stands beside lamp 45 on the left ramp's sign, but on one photographed machine only one of the two is fitted there, and on the others they differ. The place is the table's cap. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.banzai-orange-left-ramp-qualify.emitter.1`: the orange cap stands on the left ramp's sign, outside the parts that the photographs' cameras are fitted to. The place is the table's cap, and photographs put it some 0.03 behind that. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.right-orbit-qualify-clear.emitter.1`: one photograph shows the clear cap under the ring's front edge, and the manual's lamp drawing points there; the table's lamp is 0.012 to 0.02 away and stands on the board. The place is read from that photograph alone. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.upper-drop-targets-ready.emitter.1`: photographs of one machine place the red cap over the ring's drop targets, 0.013 from the table's cap, but one of its reads is so uncertain that the place can move by 0.053. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.left-over-eject-yellow.emitter.1`: photographs of one machine place the yellow cap behind the ring's left side, 0.03 from the table's cap. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `lamp.right-over-eject-green.emitter.1`: photographs of one machine place the green cap behind the ring's left side, 0.04 from the table's cap. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `coil.6-ball-assembly-lockout.effect.1`: the ball trough hangs below the board, so photographs of undersides show it shifted by an unknown amount. They show its seven switches in a row from (0.55, 0.96) to about (0.90, 0.86), rising to the right. The place is the 2017 table's ball seat. Resolution path: a photograph of the trough from straight below with the board's front edge, or its removed frame beside a ruler.
- `coil.ball-release-eject.effect.1`: the ball trough hangs below the board, so photographs of undersides show it shifted by an unknown amount. They show its seven switches in a row from (0.55, 0.96) to about (0.90, 0.86), rising to the right. The place is the 2017 table's ball seat. Resolution path: a photograph of the trough from straight below with the board's front edge, or its removed frame beside a ruler.
- `coil.back-panel-diverter.effect.1`: the coil and paddle stand on the back panel; only the table's paddle places them. Resolution path: photographs of the back panel of two machines from straight ahead.
- `coil.upper-playfield-left-diverter.effect.1`: only the table's paddle places it; a hole at about (0.53, 0.19) in the ring's board may be its shaft, but no photograph shows the shaft in it. Resolution path: a photograph of the ring from below with the diverter fitted.
- `switch.ball-trough-1-left.sensor.1`: the ball trough hangs below the board, so photographs of undersides show it shifted by an unknown amount. They show its seven switches in a row from (0.55, 0.96) to about (0.90, 0.86), rising to the right. The place is the 2017 table's ball seat. Resolution path: a photograph of the trough from straight below with the board's front edge, or its removed frame beside a ruler.
- `switch.ball-trough-2.sensor.1`: the ball trough hangs below the board, so photographs of undersides show it shifted by an unknown amount. They show its seven switches in a row from (0.55, 0.96) to about (0.90, 0.86), rising to the right. The place is the 2017 table's ball seat. Resolution path: a photograph of the trough from straight below with the board's front edge, or its removed frame beside a ruler.
- `switch.ball-trough-3.sensor.1`: the ball trough hangs below the board, so photographs of undersides show it shifted by an unknown amount. They show its seven switches in a row from (0.55, 0.96) to about (0.90, 0.86), rising to the right. The place is the 2017 table's ball seat. Resolution path: a photograph of the trough from straight below with the board's front edge, or its removed frame beside a ruler.
- `switch.ball-trough-4.sensor.1`: the ball trough hangs below the board, so photographs of undersides show it shifted by an unknown amount. They show its seven switches in a row from (0.55, 0.96) to about (0.90, 0.86), rising to the right. The place is the 2017 table's ball seat. Resolution path: a photograph of the trough from straight below with the board's front edge, or its removed frame beside a ruler.
- `switch.ball-trough-5.sensor.1`: the ball trough hangs below the board, so photographs of undersides show it shifted by an unknown amount. They show its seven switches in a row from (0.55, 0.96) to about (0.90, 0.86), rising to the right. The place is the 2017 table's ball seat. Resolution path: a photograph of the trough from straight below with the board's front edge, or its removed frame beside a ruler.
- `switch.ball-trough-6.sensor.1`: the ball trough hangs below the board, so photographs of undersides show it shifted by an unknown amount. They show its seven switches in a row from (0.55, 0.96) to about (0.90, 0.86), rising to the right. The place is the 2017 table's ball seat. Resolution path: a photograph of the trough from straight below with the board's front edge, or its removed frame beside a ruler.
- `switch.ball-trough-7-right.sensor.1`: the ball trough hangs below the board, so photographs of undersides show it shifted by an unknown amount. They show its seven switches in a row from (0.55, 0.96) to about (0.90, 0.86), rising to the right. The place is the 2017 table's ball seat. Resolution path: a photograph of the trough from straight below with the board's front edge, or its removed frame beside a ruler.
- `switch.left-ramp-enter.sensor.1`: the wire gate stands on a ramp, and only the table's gate and one manual drawing without enough parts around it show it. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `switch.left-ramp-exit.sensor.1`: the manual's switch drawing puts the bar of the gate about 0.014 from the table's gate, but outside the parts that the drawing is fitted to. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `switch.middle-ramp-enter.sensor.1`: the wire gate stands on a ramp, and only the table's gate and one manual drawing without enough parts around it show it. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `switch.middle-ramp-exit.sensor.1`: the wire gate stands on a ramp, and only the table's gate and one manual drawing without enough parts around it show it. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `switch.captive-ball.sensor.1`: the captive ball's switch hangs under the raised lane; only the table's trigger places it. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.
- `switch.upper-playfield-exit.sensor.1`: the wire gate stands on a ramp, and only the table's gate and one manual drawing without enough parts around it show it. Resolution path: two sharp photographs of one machine from different sides that show it with a dozen parts of the board around it, and the same of a second machine.

## The raised ring

The ring's board has its own photographs, but where it stands over the playfield is the table's: the picture that the table lays over the whole playfield. The cameras of one machine and the manual's parts drawing confirm that.
The parts that have to agree within 0.025 for every lens and read are `belt-2`, `logo`, `triangle`, `arrow-exit-tip`. 15 placements rest on this.

## Raised parts

3 photographs of one assembled machine locate what stands above the board. The camera of each is fitted to flat parts of the playfield, and a part stands where the lines of sight meet. The table's object or the ring's picture has to agree within 0.025. Each photograph also takes every lens that its own controls allow, and every read moves by the largest distance between two independent readers, at least one pixel, all at once and each in the direction that hurts most. `Worst` is the largest distance from the table's place that comes out; `mixed` takes the readers' own points in every mixture and decides nothing.

| Photograph | Controls | Largest offset, pixels |
| --- | ---: | ---: |
| `a1` 220750_5013853.jpg | 39 | 5.5 |
| `a2` 220750_5013852.jpg | 51 | 5.9 |
| `a3` 220750_5013851.jpg | 24 | 1.8 |

The focal lengths tried, in lengths of each photograph's long side: `a1` 0.547 to 0.717; `a2` 0.58 to 0.645; `a3` 0.578 to 0.602. A range ends where the residual of the controls has grown by 10 %.

| Part | x | y | Height | Checked against | Offset | Read error, pixels | Worst | Mixed | Result |
| --- | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: | --- |
| `arrow-exit-tip` | 0.872 | 0.171 | 103 | `arrow-exit-tip` | 0.01 | 1.0 | 0.017 | 0.015 | settled |
| `arrow-multi-tip` | 0.843 | 0.107 | 99 | `arrow-multi-tip` | 0.007 | 6.2 | 0.037 | 0.031 | open |
| `belt-1` | 0.722 | 0.16 | 104 | `belt-1` | 0.009 | 7.0 | 0.034 | 0.015 | open |
| `belt-2` | 0.748 | 0.19 | 106 | `belt-2` | 0.015 | 1.7 | 0.019 | 0.017 | settled |
| `belt-3` | 0.767 | 0.22 | 111 | `belt-3` | 0.014 | 3.8 | 0.024 | 0.017 | settled |
| `cap-47` | 0.503 | 0.463 | 184 | `F47` | 0.015 | 4.8 | 0.023 | 0.019 | settled |
| `cap-52` | 0.706 | 0.14 | 181 | `L52` | 0.013 | 7.3 | 0.053 | 0.031 | open |
| `cap-53` | 0.527 | 0.096 | 177 | - | - | 3.3 | 0.032 | 0.022 | open |
| `cap-54` | 0.549 | 0.097 | 177 | - | - | 3.4 | 0.032 | 0.022 | open |
| `cap-57` | 0.163 | 0.464 | 99 | `F57` | 0.007 | 2.0 | 0.012 | 0.009 | settled |
| `cap-58` | 0.157 | 0.501 | 101 | `F58` | 0.014 | 4.8 | 0.023 | 0.017 | settled |
| `logo` | 0.779 | 0.247 | 104 | `logo` | 0.01 | 1.0 | 0.013 | 0.012 | settled |
| `target-1` | 0.656 | 0.154 | 143 | `sw30` | 0.016 | 2.4 | 0.03 | 0.024 | open |
| `target-2` | 0.7 | 0.142 | 138 | `sw31` | 0.012 | 5.1 | 0.036 | 0.023 | open |
| `target-3` | 0.75 | 0.13 | 136 | `sw32` | 0.014 | 1.9 | 0.025 | 0.022 | settled |
| `triangle` | 0.77 | 0.296 | 102 | `triangle` | 0.007 | 3.4 | 0.014 | 0.009 | settled |

A part without a check has no second source and stays open.

## Bulbs without a placement

- `flasher.left-ramp-flash`: the third playfield bulb of flash drive 6R: the manual counts three playfield bulbs, and photographs show sockets for two. Resolution path: photographs of the left ramp's underside and entrance.
- `flasher.top-lanes-flash`: the separate places of the three bulbs of flash drive 7R: all three stand below one oblong window, whose middle is placed. Resolution path: a photograph of the underside behind the bumpers without the wire bundle.
- `gi.g-i-relay`: the illumination bulbs on plastics, on the ring and in the spotlights: they stand on raised parts that no two photographs locate. Resolution path: photographs of the plastics and of the ring from above, with the parts of the board around them.
