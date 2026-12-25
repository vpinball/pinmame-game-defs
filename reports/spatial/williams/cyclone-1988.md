# Cyclone (Williams, 1988) spatial evidence

**Decision: author_ready.** Missing: nothing.

x=0 left, x=1 right; y=0 rear/backglass, y=1 apron; normalized VPX/player view.

Geometry seed `tools/seeds/williams/cyclone-1988-geometry.json` SHA-256 `6f02f547b7c0f99b4b47fd37eb9f5598a75edac82c25c35be687e30465d6bfe6`.

Three checks settle the placements. The photo register finds each hole, window or socket on the table's flat picture of the playfield and on photographs of the undersides of three boards. The callout check fits the manual's three location drawings to the playfield and compares the end of each numbered leader. Cameras solved from photographs taken at an angle locate the parts above the board and on the panel behind it. Where a table object lies within 0.02 of the measurement its exact coordinate is recorded, otherwise the measurement. The excerpt `placement-method.md` describes the pictures; the JSON report lists every offset.

- Photo register: 122 positions on 6 pictures, limit 0.035.
  - `device.boomerang-flashers.emitter.3` lies 0.0375 outside the controls on the other machine, rear (controls held out as far as 0.1177 from the rest come out within 0.0249), where the photographs of two boards differ by 0.0096.
  - `device.playfield-g-i-relay.emitter.16` lies 0.013 outside the controls on the new board (controls held out as far as 0.0797 from the rest come out within 0.0008) and 0.0138 outside the controls on the old board (controls held out as far as 0.0797 from the rest come out within 0.003), where the photographs of two boards differ by 0.0014.
  - `device.playfield-g-i-relay.emitter.28` lies 0.0112 outside the controls on the new board (controls held out as far as 0.1564 from the rest come out within 0.0028) and 0.0138 outside the controls on the old board (controls held out as far as 0.1564 from the rest come out within 0.0031), where the photographs of two boards differ by 0.0027.
- Callout check: 85 placements against 3 drawings, limit 0.07; excluded callouts:
  - lamps 8: the leader ends in open space inside the ramp loop, far from the insert
  - solenoids 03C: the bulb sits on the back panel, which the drawing does not show to scale
  - solenoids 10: the relay is not on a socket; the callout ends in open space
  - solenoids 16: the leader ends in open space beside the motor under the board, not at the wheel
  - switches 11: the leader ends at a boomerang window; the switch is measured beside it
  - switches 56: the leader merges with other lines of the drawing before it ends
  - switches 9: the ball roll tilt is a cabinet switch
- Cameras: 13 parts on 6 photographs.
  - COMET ramp switch wire: 0.034 from the end of its callout. With any other lens that fits the controls within a tenth of the best residual, and each read a pixel off, it lands up to 0.069 from there. That is more than the photographs' limit of 0.035, so they do not hold the position; the callout does, within 0.07.
  - CYCLONE ramp switch wire: 0.027 from the end of its callout. With any other lens that fits the controls within a tenth of the best residual, and each read a pixel off, it lands up to 0.029 from there. That is within the photographs' limit of 0.035.
  - The focal lengths tried, in lengths of each photograph's long side: `view 1` 0.699 to 0.711; `view 2` 0.71 to 0.716; `second machine` 0.829 to 0.842; `third machine` 0.822 to 0.835; `view 3` 0.71 to 0.731; `view 4` 0.729 to 0.745. A range ends where the residual of the controls has grown by 10 %.
- Retired placements: `device.playfield-g-i-relay.emitter.10` (GILight10), `device.playfield-g-i-relay.emitter.32` (GILight35): no photographed board has a socket there.

## Placed devices

| Device | Binding | Placements |
| --- | --- | --- |
| `switch.matrix-10` | pinmame.input.switch 10 | (0.553, 0.947) validated |
| `switch.matrix-11` | pinmame.input.switch 11 | (0.311, 0.428) validated |
| `switch.matrix-13` | pinmame.input.switch 13 | (0.240273, 0.615178) validated |
| `switch.matrix-14` | pinmame.input.switch 14 | (0.35877, 0.117821) validated |
| `switch.matrix-15` | pinmame.input.switch 15 | (0.464857, 0.11887) validated |
| `switch.matrix-16` | pinmame.input.switch 16 | (0.569148, 0.117875) validated |
| `switch.matrix-17` | pinmame.input.switch 17 | (0.249962, 0.093855) validated |
| `switch.matrix-18` | pinmame.input.switch 18 | (0.457857, 0.431134) validated |
| `switch.matrix-19` | pinmame.input.switch 19 | (0.785995, 0.473897) validated |
| `switch.matrix-20` | pinmame.input.switch 20 | (0.821647, 0.499482) validated |
| `switch.matrix-21` | pinmame.input.switch 21 | (0.853568, 0.524266) validated |
| `switch.matrix-22` | pinmame.input.switch 22 | (0.100934, 0.362653) validated |
| `switch.matrix-23` | pinmame.input.switch 23 | (0.100934, 0.391435) validated |
| `switch.matrix-24` | pinmame.input.switch 24 | (0.100934, 0.419018) validated |
| `switch.matrix-25` | pinmame.input.switch 25 | (0.934135, 0.882011) validated |
| `switch.matrix-26` | pinmame.input.switch 26 | (0.917823, 0.556732) validated |
| `switch.matrix-27` | pinmame.input.switch 27 | (0.917879, 0.494608) validated |
| `switch.matrix-28` | pinmame.input.switch 28 | (0.918252, 0.434514) validated |
| `switch.matrix-29` | pinmame.input.switch 29 | (0.918036, 0.369183) validated |
| `switch.matrix-30` | pinmame.input.switch 30 | (0.918096, 0.302591) validated |
| `switch.matrix-31` | pinmame.input.switch 31 | (0.336056, 0.384388) validated |
| `switch.matrix-32` | pinmame.input.switch 32 | (0.928, 0.059) validated |
| `switch.matrix-34` | pinmame.input.switch 34 | (0.567, 0.242) validated |
| `switch.matrix-35` | pinmame.input.switch 35 | (0.824161, 0.391441) validated |
| `switch.matrix-36` | pinmame.input.switch 36 | (0.759216, 0.244177) validated |
| `switch.matrix-37` | pinmame.input.switch 37 | (0.776869, 0.175514) validated |
| `switch.matrix-53` | pinmame.input.switch 53 | (0.059466, 0.712081) validated |
| `switch.matrix-54` | pinmame.input.switch 54 | (0.846011, 0.714479) validated |
| `switch.matrix-55` | pinmame.input.switch 55 | (0.129494, 0.713998) validated |
| `switch.matrix-56` | pinmame.input.switch 56 | (0.774763, 0.716667) validated |
| `switch.matrix-57` | pinmame.input.switch 57 | (0.285631, 0.833281) validated |
| `switch.matrix-58` | pinmame.input.switch 58 | (0.619237, 0.833281) validated |
| `switch.matrix-59` | pinmame.input.switch 59 | (0.53576, 0.373161) validated |
| `switch.matrix-60` | pinmame.input.switch 60 | (0.307529, 0.210726) validated |
| `switch.matrix-61` | pinmame.input.switch 61 | (0.517833, 0.212099) validated |
| `switch.matrix-62` | pinmame.input.switch 62 | (0.409539, 0.298392) validated |
| `switch.matrix-63` | pinmame.input.switch 63 | (0.23244, 0.707691) validated |
| `switch.matrix-64` | pinmame.input.switch 64 | (0.675013, 0.708215) validated |
| `device.outhole-kicker` | pinmame.output.solenoid 1 | (0.553, 0.947) validated |
| `device.ball-shooter-kickbig` | pinmame.output.solenoid 3 | (0.913635, 0.575925) validated |
| `device.boomerang-kickbig` | pinmame.output.solenoid 4 | (0.240273, 0.615178) validated |
| `device.center-drop-target-reset` | pinmame.output.solenoid 5 | (0.457857, 0.431134) validated |
| `device.spins-mystery-wheel-flasher` | pinmame.output.solenoid 9 | (0.457, 0.529) validated |
| `device.playfield-g-i-relay` | pinmame.output.solenoid 10 | (0.174459, 0.231353) validated; (0.125023, 0.152314) validated; (0.125956, 0.119934) validated; (0.244416, 0.026391) validated; (0.784485, 0.101495) validated; (0.81993, 0.181096) validated; (0.052268, 0.450931) validated; (0.064013, 0.604287) validated; (0.05973, 0.571007) validated; (0.862837, 0.608334) validated; (0.721057, 0.677592) validated; (0.690276, 0.743251) validated; (0.183787, 0.676692) validated; (0.213635, 0.744151) validated; (0.215501, 0.808012) validated; (0.689344, 0.808461) validated; (0.310642, 0.118135) validated; (0.294786, 0.151864) validated; (0.413246, 0.118135) validated; (0.516783, 0.118585) validated; (0.622185, 0.118135) validated; (0.516983, 0.213576) validated; (0.308978, 0.211328) validated; (0.411381, 0.298474) validated; (0.858173, 0.356489) validated; (0.825527, 0.419) validated; (0.900148, 0.608784) validated; (0.812468, 0.160409) validated; (0.053783, 0.338387) validated; (0.485, 0.349) validated; (0.949, 0.071) validated; (0.039, 0.041) validated; (0.135, 0.074) validated; (0.06, 0.384) validated; (0.062, 0.434) validated |
| `device.boomerang-flashers` | pinmame.output.solenoid 15 | (0.277, 0.543) validated; (0.34, 0.477) validated; (0.292, 0.601) validated |
| `device.ferris-wheel-motor-relay` | pinmame.output.solenoid 16 | (0.215118, 0.155829) validated |
| `device.left-jet-bumper` | pinmame.output.solenoid 17 | (0.307529, 0.210726) validated |
| `device.left-kicker-sling` | pinmame.output.solenoid 18 | (0.23244, 0.707691) validated |
| `device.right-jet-bumper` | pinmame.output.solenoid 19 | (0.517833, 0.212099) validated |
| `device.right-kicker-sling` | pinmame.output.solenoid 20 | (0.675013, 0.708215) validated |
| `device.bottom-jet-bumper` | pinmame.output.solenoid 21 | (0.409539, 0.298392) validated |
| `device.left-ferris-wheel-jackpot-flashers` | pinmame.output.solenoid 25 | (0.239466, 0.301068) validated |
| `device.right-ferris-wheel-teeth-flashers` | pinmame.output.solenoid 26 | (0.555603, 0.280192) validated |
| `device.top-middle-left-eye-flashers` | pinmame.output.solenoid 27 | (0.444, 0.0) validated |
| `device.cats-lower-fireworks-flashers` | pinmame.output.solenoid 28 | (0.055501, 0.405048) validated; (0.051, 0.363) validated |
| `device.ducks-right-fireworks-flashers` | pinmame.output.solenoid 29 | (0.837526, 0.449972) validated; (0.851, 0.396) validated |
| `device.ferris-wheel-flashers` | pinmame.output.solenoid 30 | (0.149172, 0.112964) validated; (0.061, 0.0) validated |
| `device.cyclone-right-eye-flashers` | pinmame.output.solenoid 31 | (0.930623, 0.047783) validated |
| `device.spook-house-left-fireworks-flashers` | pinmame.output.solenoid 32 | (0.417, 0.35) validated |
| `lamp.matrix-1` | pinmame.output.lamp 1 | (0.390386, 0.747271) validated |
| `lamp.matrix-2` | pinmame.output.lamp 2 | (0.520454, 0.747036) validated |
| `lamp.matrix-3` | pinmame.output.lamp 3 | (0.402945, 0.796181) validated |
| `lamp.matrix-4` | pinmame.output.lamp 4 | (0.501604, 0.794583) validated |
| `lamp.matrix-5` | pinmame.output.lamp 5 | (0.738009, 0.35611) validated |
| `lamp.matrix-6` | pinmame.output.lamp 6 | (0.798008, 0.358431) validated |
| `lamp.matrix-7` | pinmame.output.lamp 7 | (0.750585, 0.390495) validated |
| `lamp.matrix-8` | pinmame.output.lamp 8 | (0.382279, 0.51441) validated |
| `lamp.matrix-9` | pinmame.output.lamp 9 | (0.149, 0.319) validated; (0.141, 0.303) validated |
| `lamp.matrix-10` | pinmame.output.lamp 10 | (0.298195, 0.661334) validated |
| `lamp.matrix-11` | pinmame.output.lamp 11 | (0.704791, 0.634467) validated |
| `lamp.matrix-12` | pinmame.output.lamp 12 | (0.662027, 0.622515) validated |
| `lamp.matrix-13` | pinmame.output.lamp 13 | (0.707407, 0.610888) validated |
| `lamp.matrix-14` | pinmame.output.lamp 14 | (0.357748, 0.0606) validated |
| `lamp.matrix-15` | pinmame.output.lamp 15 | (0.460382, 0.060495) validated |
| `lamp.matrix-16` | pinmame.output.lamp 16 | (0.566363, 0.060011) validated |
| `lamp.matrix-17` | pinmame.output.lamp 17 | (0.45296, 0.822671) validated |
| `lamp.matrix-18` | pinmame.output.lamp 18 | (0.453598, 0.524507) validated |
| `lamp.matrix-19` | pinmame.output.lamp 19 | (0.764762, 0.50006) validated |
| `lamp.matrix-20` | pinmame.output.lamp 20 | (0.798504, 0.524314) validated |
| `lamp.matrix-21` | pinmame.output.lamp 21 | (0.832245, 0.549455) validated |
| `lamp.matrix-22` | pinmame.output.lamp 22 | (0.160251, 0.375793) validated |
| `lamp.matrix-23` | pinmame.output.lamp 23 | (0.162161, 0.405129) validated |
| `lamp.matrix-24` | pinmame.output.lamp 24 | (0.160094, 0.434631) validated |
| `lamp.matrix-25` | pinmame.output.lamp 25 | (0.058573, 0.652898) validated |
| `lamp.matrix-26` | pinmame.output.lamp 26 | (0.847532, 0.654246) validated |
| `lamp.matrix-27` | pinmame.output.lamp 27 | (0.13, 0.0) validated |
| `lamp.matrix-28` | pinmame.output.lamp 28 | (0.179, 0.0) validated |
| `lamp.matrix-29` | pinmame.output.lamp 29 | (0.227, 0.0) validated |
| `lamp.matrix-30` | pinmame.output.lamp 30 | (0.275, 0.0) validated |
| `lamp.matrix-31` | pinmame.output.lamp 31 | (0.324, 0.0) validated |
| `lamp.matrix-32` | pinmame.output.lamp 32 | (0.372, 0.0) validated |
| `lamp.matrix-49` | pinmame.output.lamp 49 | (0.424317, 0.664667) validated |
| `lamp.matrix-50` | pinmame.output.lamp 50 | (0.395405, 0.641802) validated |
| `lamp.matrix-51` | pinmame.output.lamp 51 | (0.425534, 0.618838) validated |
| `lamp.matrix-52` | pinmame.output.lamp 52 | (0.481049, 0.618951) validated |
| `lamp.matrix-53` | pinmame.output.lamp 53 | (0.508104, 0.641748) validated |
| `lamp.matrix-54` | pinmame.output.lamp 54 | (0.478244, 0.664659) validated |

## Projections

- switch.matrix-57, switch.matrix-58: the lane-change switches are placed at the shafts of their flippers; where on the assembly each is mounted is not printed
- switch.matrix-60, switch.matrix-61, switch.matrix-62, switch.matrix-63, switch.matrix-64: the switches of the jet bumpers and kickers are placed at the centre of the bumper and at the middle of the kicker
- device.outhole-kicker: the coil is placed at the outhole switch, where its arm meets the ball
- device.boomerang-kickbig, device.ball-shooter-kickbig, device.center-drop-target-reset: each coil is placed at the kickbig or drop target it moves
- device.ferris-wheel-motor-relay: the relay is placed at the wheel its motor turns
- device.boomerang-flashers: placement 3 is the visible end of the socket; the kickbig's plate covers the bulb
- lamp.matrix-27, lamp.matrix-28, lamp.matrix-29, lamp.matrix-30, lamp.matrix-31, lamp.matrix-32, device.ferris-wheel-flashers, device.top-middle-left-eye-flashers: the COMET windows, the second Ferris Wheel dome and the Left Eye dome are on the panel that stands behind the playfield, so their y is 0

## Excluded table objects

- Insert-overlay lights lNa and lNb beside the insert light lNa1 of each playfield lamp
- Lights L27-L32 and the COMET overlays on the back panel, and l57-l64 on the backglass, above or behind the playfield
- GILight32-34, GILight36-38 and the GI2 plastic lights: GI-collection lights that model no bulb
- GILight10 and GILight35: bulb-modelling lights of the GI collection where no photographed board has a socket
- Flasher domes Flasher27p and Flasher30p and their lights on the back panel at y < 0; the domes were located on photographs
- Lights F25b, F29b-F29d, F30b-F30d, F31b, F32-F32c and Flash15a-c: glow effects away from the sockets
- Kicker Outhole and triggers sw11, sw32 and sw34: the switches they stand for were found elsewhere
