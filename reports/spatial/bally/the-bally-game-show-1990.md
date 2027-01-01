# The Bally Game Show (Bally, 1990) spatial evidence

**Decision: partial.** Missing: spatial_placement.

x=0 left, x=1 right; y=0 rear/backglass, y=1 apron; normalized VPX/player view.

Spatial seed `tools/seeds/bally/the-bally-game-show-1990-spatial.json` SHA-256 `c43bc7ae227584e32f92bf93d6a7319c7c97c7d5471c8cc8c7ab73f9ee3e6a71`.

The photo register finds each hole, slot, insert and socket on the table's flat picture of the playfield and on photographs of a bare board and of undersides. The callout check fits the manual's location drawings to the playfield and compares the end of each numbered leader. Cameras solved from photographs taken at an angle locate the parts above the board. Where a table object lies within 0.02 of the measurement its exact coordinate is recorded, otherwise the measurement. The excerpt `placement-method.md` describes the pictures; the JSON report lists every offset.

- Photo register: 94 positions on 3 pictures, limit 0.035.
- Callout check: 105 placements against 4 drawings, limit 0.07; excluded callouts:
  - lamps 42: a number beside the lanes without a drawn bulb; the sockets are measured on the bare playfield
  - lamps 43: a number beside the lanes without a drawn bulb; the sockets are measured on the bare playfield
  - parts 12 and 32: the drawing prints one number with a leader to each target of the bank; the letter added here names the target, from the rear to the front
  - parts 14: item of another part, kept as a check of the fit only
  - parts 18: item of another part, kept as a check of the fit only
  - parts 35: item of another part, kept as a check of the fit only
  - solenoids 10: printed inside the ball hole beside the gate, without a leader
  - solenoids 1A: printed at the ends of the trough without a leader
  - solenoids 2A: printed at the ends of the trough without a leader
  - solenoids 3C: printed without a leader
  - switches 10: printed without a leader
  - switches 11: printed without a leader
  - switches 12: printed without a leader
  - switches 27: printed beside the two targets without a leader; the parts drawing points at each of them
  - switches 28: printed beside the two targets without a leader; the parts drawing points at each of them
  - switches 29: the same targets as item 12 of the parts drawing, whose four leaders end at them
  - switches 30: the same targets as item 12 of the parts drawing, whose four leaders end at them
  - switches 31: the same targets as item 12 of the parts drawing, whose four leaders end at them
  - switches 32: the same targets as item 12 of the parts drawing, whose four leaders end at them
  - switches 41: printed between two lines without a leader; the parts drawing points at the switch gate
  - switches 57: printed beside the flippers; the contacts are at the flipper buttons of the cabinet
  - switches 58: printed beside the flippers; the contacts are at the flipper buttons of the cabinet
- Cameras above the playfield: 11 parts on 8 photographs.
  - left $ window: (0.35, 0.0); other lenses and the second reader's points move it by at most 0.009, all reads off the worst way at once by 0.015.
  - left $ window, machines 4 and 5: (0.348, 0.0); other lenses and the second reader's points move it by at most 0.05, all reads off the worst way at once by 0.078.
  - middle $ window: (0.457, 0.0); other lenses and the second reader's points move it by at most 0.005, all reads off the worst way at once by 0.01.
  - middle $ window, machines 4 and 5: (0.457, 0.0); other lenses and the second reader's points move it by at most 0.054, all reads off the worst way at once by 0.061.
  - red dome: (0.092, 0.059), 0.023 from Light.S129; other lenses and the second reader's points move it by at most 0.039, all reads off the worst way at once by 0.09.
  - red dome, machine 2: (0.107, 0.085); other lenses and the second reader's points move it by at most 0.054, all reads off the worst way at once by 0.141.
  - red dome, machine 3: (0.091, 0.051); other lenses and the second reader's points move it by at most 0.109, all reads off the worst way at once by 0.228.
  - red dome, machines 4 and 5: (0.104, 0.075); other lenses and the second reader's points move it by at most 0.023, all reads off the worst way at once by 0.09.
  - upper yellow dome: (0.836, 0.0); other lenses and the second reader's points move it by at most 0.025, all reads off the worst way at once by 0.045.
  - upper yellow dome, machine 1: (0.841, 0.0); other lenses and the second reader's points move it by at most 0.035, all reads off the worst way at once by 0.095.
  - upper yellow dome, machines 4 and 5: (0.849, 0.0); other lenses and the second reader's points move it by at most 0.044, all reads off the worst way at once by 0.063.
  - The focal lengths tried, in lengths of each photograph's long side: `machine 1, view 1` 0.638 to 0.662; `machine 1, view 2` 0.644 to 0.678; `machine 2, view 1` 0.767 to 0.791; `machine 2, view 2` 0.768 to 0.783; `machine 3, view 1` 0.666 to 0.695; `machine 3, view 2` 0.72 to 0.742; `machine 4` 0.722 to 0.769; `machine 5` 0.661 to 0.698. A range ends where the residual of the controls has grown by 10 %.

## Placed devices

| Device | Binding | Placements |
| --- | --- | --- |
| `switch.matrix-10` | pinmame.input.switch 10 | (0.461659, 0.962411) observed |
| `switch.matrix-11` | pinmame.input.switch 11 | (0.849, 0.863) observed |
| `switch.matrix-12` | pinmame.input.switch 12 | (0.768, 0.863) observed |
| `switch.matrix-14` | pinmame.input.switch 14 | (0.942747, 0.878132) validated |
| `switch.matrix-16` | pinmame.input.switch 16 | (0.258184, 0.070091) observed |
| `switch.matrix-17` | pinmame.input.switch 17 | (0.350856, 0.119353) validated |
| `switch.matrix-18` | pinmame.input.switch 18 | (0.457448, 0.111006) validated |
| `switch.matrix-19` | pinmame.input.switch 19 | (0.561731, 0.118965) validated |
| `switch.matrix-20` | pinmame.input.switch 20 | (0.828775, 0.299636) validated |
| `switch.matrix-21` | pinmame.input.switch 21 | (0.92443, 0.073498) validated |
| `switch.matrix-23` | pinmame.input.switch 23 | (0.054453, 0.498386) validated |
| `switch.matrix-25` | pinmame.input.switch 25 | (0.199617, 0.309455) validated |
| `switch.matrix-26` | pinmame.input.switch 26 | (0.473964, 0.446709) validated |
| `switch.matrix-27` | pinmame.input.switch 27 | (0.356465, 0.319777) validated |
| `switch.matrix-28` | pinmame.input.switch 28 | (0.388099, 0.335893) validated |
| `switch.matrix-29` | pinmame.input.switch 29 | (0.843724, 0.42297) validated |
| `switch.matrix-30` | pinmame.input.switch 30 | (0.852712, 0.451388) validated |
| `switch.matrix-31` | pinmame.input.switch 31 | (0.862313, 0.480795) validated |
| `switch.matrix-32` | pinmame.input.switch 32 | (0.871964, 0.509881) validated |
| `switch.matrix-33` | pinmame.input.switch 33 | (0.138493, 0.441556) validated |
| `switch.matrix-34` | pinmame.input.switch 34 | (0.138875, 0.471041) validated |
| `switch.matrix-35` | pinmame.input.switch 35 | (0.13811, 0.500156) validated |
| `switch.matrix-36` | pinmame.input.switch 36 | (0.137727, 0.530383) validated |
| `switch.matrix-37` | pinmame.input.switch 37 | (0.137345, 0.561909) validated |
| `switch.matrix-39` | pinmame.input.switch 39 | (0.196855, 0.119924) validated |
| `switch.matrix-41` | pinmame.input.switch 41 | (0.835824, 0.146941) validated |
| `switch.matrix-42` | pinmame.input.switch 42 | (0.713874, 0.143432) validated |
| `switch.matrix-43` | pinmame.input.switch 43 | (0.123273, 0.046755) validated |
| `switch.matrix-45` | pinmame.input.switch 45 | (0.054386, 0.683737) validated |
| `switch.matrix-46` | pinmame.input.switch 46 | (0.166035, 0.68278) validated |
| `switch.matrix-47` | pinmame.input.switch 47 | (0.81418, 0.694684) validated |
| `switch.matrix-48` | pinmame.input.switch 48 | (0.877842, 0.694109) validated |
| `switch.matrix-60` | pinmame.input.switch 60 | (0.390593, 0.225889) validated |
| `switch.matrix-61` | pinmame.input.switch 61 | (0.590512, 0.190562) validated |
| `switch.matrix-62` | pinmame.input.switch 62 | (0.555383, 0.291993) validated |
| `switch.matrix-63` | pinmame.input.switch 63 | (0.256149, 0.701377) validated |
| `switch.matrix-64` | pinmame.input.switch 64 | (0.73231, 0.712272) validated |
| `device.outhole-kicker` | pinmame.output.solenoid 1 | (0.461659, 0.962411) observed |
| `device.shooter-lane-feeder` | pinmame.output.solenoid 2 | (0.849, 0.863) observed |
| `device.ball-locker` | pinmame.output.solenoid 5 | (0.057, 0.551) validated |
| `device.car-drop-target-reset` | pinmame.output.solenoid 8 | (0.196855, 0.119924) validated |
| `device.playfield-g-i-relay` | pinmame.output.solenoid 9 | (0.299, 0.126) validated; (0.616, 0.125) validated; (0.136, 0.137) validated; (0.051, 0.3) validated; (0.043, 0.383) validated; (0.498, 0.395) validated; (0.876, 0.355) validated; (0.11, 0.471) validated; (0.11, 0.53) validated; (0.886, 0.455) validated; (0.873, 0.586) validated; (0.112, 0.683) validated; (0.253, 0.735) validated; (0.735, 0.741) validated; (0.236, 0.798) observed; (0.249715, 0.100458) observed; (0.390593, 0.225889) validated; (0.590512, 0.190562) validated; (0.555383, 0.291993) validated; (0.35, 0.0) validated; (0.457, 0.0) validated; (0.565, 0) observed |
| `device.top-ramp-gate` | pinmame.output.solenoid 10 | (0.254, 0.055) observed |
| `device.center-ramp-flasher` | pinmame.output.solenoid 11 | (0.454314, 0.381563) validated |
| `device.ball-popper` | pinmame.output.solenoid 14 | (0.92443, 0.073498) validated |
| `device.left-jet-bumper` | pinmame.output.solenoid 17 | (0.390593, 0.225889) validated |
| `device.left-kicker-sling` | pinmame.output.solenoid 18 | (0.256149, 0.701377) validated |
| `device.right-jet-bumper` | pinmame.output.solenoid 19 | (0.590512, 0.190562) validated |
| `device.right-kicker-sling` | pinmame.output.solenoid 20 | (0.73231, 0.712272) validated |
| `device.bottom-jet-bumper` | pinmame.output.solenoid 21 | (0.555383, 0.291993) validated |
| `device.top-center-lane-flashers` | pinmame.output.solenoid 25 | (0.457, 0.0) validated |
| `device.3-million-flashers` | pinmame.output.solenoid 26 | (0.911, 0) observed |
| `device.left-playfield-flashers` | pinmame.output.solenoid 27 | (0.034564, 0.341419) validated |
| `device.right-playfield-flashers` | pinmame.output.solenoid 28 | (0.869421, 0.376196) validated |
| `device.upper-left-flasher` | pinmame.output.solenoid 29 | (0.092, 0.059) validated |
| `device.wheel-flashers` | pinmame.output.solenoid 30 | (0.847016, 0.005947) validated |
| `lamp.matrix-1` | pinmame.output.lamp 1 | (0.501118, 0.850834) validated |
| `lamp.matrix-2` | pinmame.output.lamp 2 | (0.501123, 0.587058) validated |
| `lamp.matrix-3` | pinmame.output.lamp 3 | (0.388293, 0.711058) validated |
| `lamp.matrix-4` | pinmame.output.lamp 4 | (0.462313, 0.711016) validated |
| `lamp.matrix-5` | pinmame.output.lamp 5 | (0.537031, 0.710918) validated |
| `lamp.matrix-6` | pinmame.output.lamp 6 | (0.61175, 0.711505) validated |
| `lamp.matrix-7` | pinmame.output.lamp 7 | (0.447718, 0.490569) validated |
| `lamp.matrix-8` | pinmame.output.lamp 8 | (0.506028, 0.490288) validated |
| `lamp.matrix-9` | pinmame.output.lamp 9 | (0.415725, 0.752571) validated |
| `lamp.matrix-10` | pinmame.output.lamp 10 | (0.472188, 0.7525) validated |
| `lamp.matrix-11` | pinmame.output.lamp 11 | (0.52747, 0.752619) validated |
| `lamp.matrix-12` | pinmame.output.lamp 12 | (0.584451, 0.752928) validated |
| `lamp.matrix-13` | pinmame.output.lamp 13 | (0.415484, 0.780814) validated |
| `lamp.matrix-14` | pinmame.output.lamp 14 | (0.471064, 0.780906) validated |
| `lamp.matrix-15` | pinmame.output.lamp 15 | (0.527824, 0.780826) validated |
| `lamp.matrix-16` | pinmame.output.lamp 16 | (0.583762, 0.780989) validated |
| `lamp.matrix-17` | pinmame.output.lamp 17 | (0.540797, 0.532021) validated |
| `lamp.matrix-18` | pinmame.output.lamp 18 | (0.592, 0.552) validated |
| `lamp.matrix-19` | pinmame.output.lamp 19 | (0.601, 0.586) validated |
| `lamp.matrix-20` | pinmame.output.lamp 20 | (0.592, 0.619) validated |
| `lamp.matrix-21` | pinmame.output.lamp 21 | (0.536519, 0.643835) validated |
| `lamp.matrix-22` | pinmame.output.lamp 22 | (0.456893, 0.649698) validated |
| `lamp.matrix-23` | pinmame.output.lamp 23 | (0.401759, 0.620923) validated |
| `lamp.matrix-24` | pinmame.output.lamp 24 | (0.378735, 0.584532) validated |
| `lamp.matrix-25` | pinmame.output.lamp 25 | (0.407012, 0.553198) validated |
| `lamp.matrix-26` | pinmame.output.lamp 26 | (0.461436, 0.523749) validated |
| `lamp.matrix-27` | pinmame.output.lamp 27 | (0.311464, 0.353072) validated |
| `lamp.matrix-28` | pinmame.output.lamp 28 | (0.354471, 0.371106) validated |
| `lamp.matrix-29` | pinmame.output.lamp 29 | (0.77443, 0.457462) validated |
| `lamp.matrix-30` | pinmame.output.lamp 30 | (0.783439, 0.486493) validated |
| `lamp.matrix-31` | pinmame.output.lamp 31 | (0.792536, 0.516328) validated |
| `lamp.matrix-32` | pinmame.output.lamp 32 | (0.802019, 0.545362) validated |
| `lamp.matrix-33` | pinmame.output.lamp 33 | (0.215949, 0.441985) validated |
| `lamp.matrix-34` | pinmame.output.lamp 34 | (0.215693, 0.471307) validated |
| `lamp.matrix-35` | pinmame.output.lamp 35 | (0.216523, 0.501143) validated |
| `lamp.matrix-36` | pinmame.output.lamp 36 | (0.217051, 0.531391) validated |
| `lamp.matrix-37` | pinmame.output.lamp 37 | (0.2154, 0.560287) validated |
| `lamp.matrix-38` | pinmame.output.lamp 38 | (0.672819, 0.588153) validated |
| `lamp.matrix-39` | pinmame.output.lamp 39 | (0.553292, 0.665043) validated |
| `lamp.matrix-40` | pinmame.output.lamp 40 | (0.362157, 0.634766) validated |
| `lamp.matrix-41` | pinmame.output.lamp 41 | (0.268759, 0.298781) validated |
| `lamp.matrix-42` | pinmame.output.lamp 42 | (0.407815, 0.113694) validated |
| `lamp.matrix-43` | pinmame.output.lamp 43 | (0.503474, 0.113572) validated |
| `lamp.matrix-44` | pinmame.output.lamp 44 | (0.172, 0) observed; (0.258, 0) observed |
| `lamp.matrix-45` | pinmame.output.lamp 45 | (0.05715, 0.728845) validated |
| `lamp.matrix-46` | pinmame.output.lamp 46 | (0.362794, 0.538159) validated |
| `lamp.matrix-47` | pinmame.output.lamp 47 | (0.555006, 0.509101) validated |
| `lamp.matrix-48` | pinmame.output.lamp 48 | (0.879697, 0.730652) validated |
| `lamp.matrix-49` | pinmame.output.lamp 49 | (0.234727, 0.378415) validated |
| `lamp.matrix-50` | pinmame.output.lamp 50 | (0.17788, 0.352477) validated |
| `lamp.matrix-51` | pinmame.output.lamp 51 | (0.176858, 0.389872) validated |
| `lamp.matrix-52` | pinmame.output.lamp 52 | (0.654067, 0.316309) validated |
| `lamp.matrix-53` | pinmame.output.lamp 53 | (0.673811, 0.282973) validated |
| `lamp.matrix-54` | pinmame.output.lamp 54 | (0.695554, 0.223936) validated |
| `lamp.matrix-55` | pinmame.output.lamp 55 | (0.353381, 0.067075) validated |
| `lamp.matrix-56` | pinmame.output.lamp 56 | (0.45959, 0.058612) validated |
| `lamp.matrix-57` | pinmame.output.lamp 57 | (0.567463, 0.067053) validated |
| `lamp.matrix-58` | pinmame.output.lamp 58 | (0.65888, 0.51458) validated |
| `lamp.matrix-59` | pinmame.output.lamp 59 | (0.700087, 0.460438) validated |
| `lamp.matrix-60` | pinmame.output.lamp 60 | (0.720374, 0.430779) validated |
| `lamp.matrix-61` | pinmame.output.lamp 61 | (0.741665, 0.40153) validated |
| `lamp.matrix-62` | pinmame.output.lamp 62 | (0.761765, 0.370365) validated |
| `lamp.matrix-63` | pinmame.output.lamp 63 | (0.781074, 0.341646) validated |
| `lamp.matrix-64` | pinmame.output.lamp 64 | (0.843296, 0.247354) validated |

## Excluded table objects

- Trigger.sw16 and Kicker.Drain: the sources do not settle the two switches; the objects' positions are recorded as observed
- Gate.LockGate: 0.04 away from the gate bracket on photographs of four machines
- Flashers F55, F56 and F57: the table lights the three $ windows of the back panel with lamps 55 to 57; the back of the panel shows general illumination and the flasher 25 there
- Primitive P126 is bound to 26 by the script; the wire colours on the back of the panel make the upper dome circuit 06C, so it is recorded for 30
- Flashers 131 to 146: the chase lights of the back panel, which the table runs from a timer
