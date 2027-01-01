# Pool Sharks (Bally, 1990) spatial evidence

**Decision: author_ready.** Missing: nothing.

x=0 left, x=1 right; y=0 rear/backglass, y=1 apron; normalized VPX/player view.

Spatial seed `tools/seeds/bally/pool-sharks-1990-spatial.json` SHA-256 `893ddfdb06f853ca0f11d19594421005cf590071686a6c2c3d859a8dbfc77376`.

The photo register finds each hole, slot, insert and socket on the table's flat picture of the playfield and on photographs of a bare board and of undersides. The callout check fits the manual's location drawings to the playfield and compares the end of each numbered leader. Cameras solved from photographs taken at an angle locate the parts above the board. Where a table object lies within 0.02 of the measurement its exact coordinate is recorded, otherwise the measurement. The excerpt `placement-method.md` describes the pictures; the JSON report lists every offset.

- Photo register: 121 positions on 15 pictures, limit 0.035.
- Callout check: 88 placements against 3 drawings, limit 0.07; excluded callouts:
  - lamps 20: printed beside the drop targets without a leader
  - lamps 21: printed beside the drop targets without a leader
  - lamps 22: printed beside the drop targets without a leader
  - lamps 23: printed beside the drop targets without a leader
  - lamps 40: its leader ends between the two rear bumpers, at the arm that holds the lampshade; the lamp itself is measured on photographs
  - lamps 62: the drawing prints 63 at the fourth and 62 at the fifth place of the rear row; the ROM and the traces of the lamp board show that the two numbers are exchanged
  - lamps 63: the drawing prints 63 at the fourth and 62 at the fifth place of the rear row; the ROM and the traces of the lamp board show that the two numbers are exchanged
  - solenoids 15: its two leaders end at the small holes of the rear wood strip, which hold bulbs of the general illumination; the flashers stand on brackets beside them
  - solenoids 18: printed beside the part without a leader
  - solenoids 1A: printed in the ball trough without a leader
  - solenoids 20: printed beside the part without a leader
  - solenoids 2A: printed in the ball trough without a leader
  - solenoids 3A: printed beside the part without a leader
  - solenoids 4A: printed beside the part without a leader
  - solenoids 6A: printed in the notch of the diverter without a leader
  - solenoids 9: its two leaders end at the small holes of the rear wood strip, which hold bulbs of the general illumination; the flashers stand on brackets beside them
  - switches 10: printed in the ball trough without a leader
  - switches 11: printed in the ball trough without a leader
  - switches 12: printed in the ball trough without a leader
  - switches 17: printed beside the part without a leader
  - switches 18: printed beside the part without a leader
  - switches 19: printed beside the part without a leader
  - switches 20: printed beside the part without a leader
  - switches 21: printed beside the part without a leader
  - switches 22: printed beside the part without a leader
  - switches 23: printed beside the part without a leader
  - switches 29: printed beside the part without a leader
  - switches 30: printed beside the part without a leader
  - switches 33: printed in the notch of the diverter without a leader
  - switches 39: printed beside the slingshot without a leader
  - switches 40: printed beside the slingshot without a leader
  - switches 42: the leader ends at the bracket beside the ramp; the label "42 wire" is the middle of the switch wire drawn across the ramp, where the ball passes
- Cameras above the playfield: 3 parts on 6 photographs.
  - center of the lampshade: (0.506, 0.328); other lenses and the second reader's points move it by at most 0.014, all reads off the worst way at once by 0.015.
  - center of the lampshade, machine 4: (0.518, 0.36); other lenses and the second reader's points move it by at most 0.003, all reads off the worst way at once by 0.003.
  - center of the lampshade, machines 1 and 3: (0.52, 0.337); other lenses and the second reader's points move it by at most 0.003, all reads off the worst way at once by 0.004.
  - The focal lengths tried, in lengths of each photograph's long side: `machine 1` 0.714 to 0.749; `machine 2, view 1` 0.805 to 0.843; `machine 2, view 2` 0.627 to 1.327; `machine 3` 1.071 to 1.504; `machine 4, view 1` 0.748 to 0.799; `machine 4, view 2` 0.697 to 0.753. A range ends where the residual of the controls has grown by 10 %.

## Placed devices

| Device | Binding | Placements |
| --- | --- | --- |
| `switch.matrix-10` | pinmame.input.switch 10 | (0.548, 0.964) validated |
| `switch.matrix-11` | pinmame.input.switch 11 | (0.826, 0.94) validated |
| `switch.matrix-12` | pinmame.input.switch 12 | (0.776, 0.891) validated |
| `switch.matrix-13` | pinmame.input.switch 13 | (0.060494, 0.78012) validated |
| `switch.matrix-14` | pinmame.input.switch 14 | (0.133287, 0.740225) validated |
| `switch.matrix-15` | pinmame.input.switch 15 | (0.773428, 0.740125) validated |
| `switch.matrix-16` | pinmame.input.switch 16 | (0.845825, 0.780596) validated |
| `switch.matrix-17` | pinmame.input.switch 17 | (0.109272, 0.567526) validated |
| `switch.matrix-18` | pinmame.input.switch 18 | (0.117148, 0.539895) validated |
| `switch.matrix-19` | pinmame.input.switch 19 | (0.125024, 0.51146) validated |
| `switch.matrix-20` | pinmame.input.switch 20 | (0.430967, 0.41784) validated |
| `switch.matrix-21` | pinmame.input.switch 21 | (0.480645, 0.432862) validated |
| `switch.matrix-22` | pinmame.input.switch 22 | (0.530323, 0.447079) validated |
| `switch.matrix-23` | pinmame.input.switch 23 | (0.580606, 0.461565) validated |
| `switch.matrix-24` | pinmame.input.switch 24 | (0.89105, 0.180375) validated |
| `switch.matrix-25` | pinmame.input.switch 25 | (0.843943, 0.540566) validated |
| `switch.matrix-26` | pinmame.input.switch 26 | (0.843943, 0.567757) validated |
| `switch.matrix-27` | pinmame.input.switch 27 | (0.843943, 0.594949) validated |
| `switch.matrix-28` | pinmame.input.switch 28 | (0.41929, 0.200709) validated |
| `switch.matrix-29` | pinmame.input.switch 29 | (0.523862, 0.20427) validated |
| `switch.matrix-30` | pinmame.input.switch 30 | (0.62763, 0.209613) validated |
| `switch.matrix-31` | pinmame.input.switch 31 | (0.777207, 0.199791) validated |
| `switch.matrix-32` | pinmame.input.switch 32 | (0.169675, 0.123352) validated |
| `switch.matrix-33` | pinmame.input.switch 33 | (0.432, 0.054) validated |
| `switch.matrix-34` | pinmame.input.switch 34 | (0.851351, 0.148995) validated |
| `switch.matrix-35` | pinmame.input.switch 35 | (0.683536, 0.28878) validated |
| `switch.matrix-36` | pinmame.input.switch 36 | (0.468616, 0.293076) validated |
| `switch.matrix-37` | pinmame.input.switch 37 | (0.584529, 0.374361) validated |
| `switch.matrix-38` | pinmame.input.switch 38 | (0.264323, 0.165456) validated |
| `switch.matrix-39` | pinmame.input.switch 39 | (0.206, 0.736) validated |
| `switch.matrix-40` | pinmame.input.switch 40 | (0.698, 0.736) validated |
| `switch.matrix-41` | pinmame.input.switch 41 | (0.945891, 0.906434) validated |
| `switch.matrix-42` | pinmame.input.switch 42 | (0.862416, 0.525151) validated |
| `switch.matrix-43` | pinmame.input.switch 43 | (0.043521, 0.524171) validated |
| `switch.matrix-44` | pinmame.input.switch 44 | (0.941, 0.571) validated |
| `device.outhole-kicker` | pinmame.output.solenoid 1 | (0.548, 0.964) validated |
| `device.ball-shooter-lane-feeder` | pinmame.output.solenoid 2 | (0.826, 0.94) validated |
| `device.left-drop-target-reset` | pinmame.output.solenoid 3 | (0.113, 0.538) validated |
| `device.right-drop-target-reset` | pinmame.output.solenoid 4 | (0.509, 0.439) validated |
| `device.top-eject` | pinmame.output.solenoid 5 | (0.851351, 0.148995) validated |
| `device.diverter` | pinmame.output.solenoid 6 | (0.432, 0.054) validated |
| `device.shark-eject-hole` | pinmame.output.solenoid 8 | (0.777207, 0.199791) validated |
| `device.back-left-flasher` | pinmame.output.solenoid 9 | (0.07, 0.051) validated; (0.237, 0.031) validated |
| `device.playfield-g-i-relay` | pinmame.output.solenoid 10 | (0.794, 0.164) validated; (0.32, 0.174) validated; (0.212, 0.18) validated; (0.366, 0.196) validated; (0.47, 0.197) validated; (0.576, 0.202) validated; (0.68, 0.211) validated; (0.485, 0.395) validated; (0.618, 0.417) validated; (0.059, 0.443) validated; (0.052, 0.52) validated; (0.885, 0.541) validated; (0.053, 0.554) validated; (0.885, 0.598) validated; (0.074, 0.628) validated; (0.703, 0.752) validated; (0.203, 0.754) validated; (0.212, 0.828) validated; (0.69, 0.828) validated; (0.172, 0.023) validated; (0.296, 0.023) validated; (0.624, 0.022) validated; (0.822, 0.023) validated; (0.468616, 0.293076) validated; (0.683536, 0.28878) validated; (0.584529, 0.374361) validated |
| `device.talking-shark` | pinmame.output.solenoid 13 | (0.75281, 0.21683) validated |
| `device.back-right-flasher` | pinmame.output.solenoid 15 | (0.726, 0.031) validated; (0.913, 0.059) validated |
| `device.left-jet-bumper` | pinmame.output.solenoid 17 | (0.468616, 0.293076) validated |
| `device.left-kicker` | pinmame.output.solenoid 18 | (0.206, 0.736) validated |
| `device.right-jet-bumper` | pinmame.output.solenoid 19 | (0.683536, 0.28878) validated |
| `device.right-kicker` | pinmame.output.solenoid 20 | (0.698, 0.736) validated |
| `device.center-jet-bumper` | pinmame.output.solenoid 21 | (0.584529, 0.374361) validated |
| `device.captive-ball-flasher` | pinmame.output.solenoid 25 | (0.254202, 0.137674) validated |
| `device.shark-flasher` | pinmame.output.solenoid 26 | (0.836114, 0.186627) validated |
| `device.right-drop-target-flasher` | pinmame.output.solenoid 27 | (0.584223, 0.427219) validated |
| `device.left-drop-target-flasher` | pinmame.output.solenoid 28 | (0.066399, 0.466407) validated |
| `device.standups-flasher` | pinmame.output.solenoid 29 | (0.88462, 0.539885) validated |
| `device.right-flipper-flasher` | pinmame.output.solenoid 30 | (0.755696, 0.80723) validated |
| `device.left-flipper-flasher` | pinmame.output.solenoid 31 | (0.148093, 0.80836) validated |
| `lamp.matrix-1` | pinmame.output.lamp 1 | (0.301494, 0.326854) validated |
| `lamp.matrix-2` | pinmame.output.lamp 2 | (0.309174, 0.362562) validated |
| `lamp.matrix-3` | pinmame.output.lamp 3 | (0.314485, 0.385988) validated |
| `lamp.matrix-4` | pinmame.output.lamp 4 | (0.32, 0.409234) validated |
| `lamp.matrix-5` | pinmame.output.lamp 5 | (0.325516, 0.432479) validated |
| `lamp.matrix-6` | pinmame.output.lamp 6 | (0.331644, 0.456719) validated |
| `lamp.matrix-7` | pinmame.output.lamp 7 | (0.337363, 0.481412) validated |
| `lamp.matrix-8` | pinmame.output.lamp 8 | (0.342164, 0.503436) validated |
| `lamp.matrix-9` | pinmame.output.lamp 9 | (0.354379, 0.542982) validated |
| `lamp.matrix-10` | pinmame.output.lamp 10 | (0.355536, 0.785171) validated |
| `lamp.matrix-11` | pinmame.output.lamp 11 | (0.454877, 0.803452) validated |
| `lamp.matrix-12` | pinmame.output.lamp 12 | (0.55059, 0.785301) validated |
| `lamp.matrix-13` | pinmame.output.lamp 13 | (0.055562, 0.7105) validated |
| `lamp.matrix-14` | pinmame.output.lamp 14 | (0.129484, 0.682536) validated |
| `lamp.matrix-15` | pinmame.output.lamp 15 | (0.777005, 0.680909) validated |
| `lamp.matrix-16` | pinmame.output.lamp 16 | (0.853409, 0.707863) validated |
| `lamp.matrix-17` | pinmame.output.lamp 17 | (0.18673, 0.616723) validated |
| `lamp.matrix-18` | pinmame.output.lamp 18 | (0.19964, 0.588875) validated |
| `lamp.matrix-19` | pinmame.output.lamp 19 | (0.210387, 0.561387) validated |
| `lamp.matrix-20` | pinmame.output.lamp 20 | (0.423999, 0.484887) validated |
| `lamp.matrix-21` | pinmame.output.lamp 21 | (0.478931, 0.50335) validated |
| `lamp.matrix-22` | pinmame.output.lamp 22 | (0.531547, 0.518167) validated |
| `lamp.matrix-23` | pinmame.output.lamp 23 | (0.584378, 0.533842) validated |
| `lamp.matrix-24` | pinmame.output.lamp 24 | (0.216763, 0.335812) validated |
| `lamp.matrix-25` | pinmame.output.lamp 25 | (0.78575, 0.545296) validated |
| `lamp.matrix-26` | pinmame.output.lamp 26 | (0.785936, 0.573241) validated |
| `lamp.matrix-27` | pinmame.output.lamp 27 | (0.785889, 0.602341) validated |
| `lamp.matrix-28` | pinmame.output.lamp 28 | (0.411922, 0.142816) validated |
| `lamp.matrix-29` | pinmame.output.lamp 29 | (0.522573, 0.152889) validated |
| `lamp.matrix-30` | pinmame.output.lamp 30 | (0.628743, 0.162811) validated |
| `lamp.matrix-31` | pinmame.output.lamp 31 | (0.85337, 0.426725) validated |
| `lamp.matrix-32` | pinmame.output.lamp 32 | (0.250885, 0.431643) validated |
| `lamp.matrix-33` | pinmame.output.lamp 33 | (0.79627, 0.50799) validated |
| `lamp.matrix-34` | pinmame.output.lamp 34 | (0.235906, 0.397064) validated |
| `lamp.matrix-35` | pinmame.output.lamp 35 | (0.82264, 0.474792) validated |
| `lamp.matrix-36` | pinmame.output.lamp 36 | (0.070513, 0.279453) validated |
| `lamp.matrix-37` | pinmame.output.lamp 37 | (0.108668, 0.391608) validated |
| `lamp.matrix-40` | pinmame.output.lamp 40 | (0.506, 0.328) validated |
| `lamp.matrix-41` | pinmame.output.lamp 41 | (0.343279, 0.755071) validated |
| `lamp.matrix-42` | pinmame.output.lamp 42 | (0.415699, 0.755007) validated |
| `lamp.matrix-43` | pinmame.output.lamp 43 | (0.487807, 0.755123) validated |
| `lamp.matrix-44` | pinmame.output.lamp 44 | (0.560324, 0.755094) validated |
| `lamp.matrix-45` | pinmame.output.lamp 45 | (0.784396, 0.336314) validated |
| `lamp.matrix-46` | pinmame.output.lamp 46 | (0.734321, 0.417326) validated |
| `lamp.matrix-47` | pinmame.output.lamp 47 | (0.693597, 0.485368) validated |
| `lamp.matrix-48` | pinmame.output.lamp 48 | (0.652799, 0.551932) validated |
| `lamp.matrix-49` | pinmame.output.lamp 49 | (0.453707, 0.711858) validated |
| `lamp.matrix-50` | pinmame.output.lamp 50 | (0.416305, 0.683957) validated |
| `lamp.matrix-51` | pinmame.output.lamp 51 | (0.492748, 0.683069) validated |
| `lamp.matrix-52` | pinmame.output.lamp 52 | (0.380191, 0.656411) validated |
| `lamp.matrix-53` | pinmame.output.lamp 53 | (0.530213, 0.655035) validated |
| `lamp.matrix-54` | pinmame.output.lamp 54 | (0.417526, 0.627507) validated |
| `lamp.matrix-55` | pinmame.output.lamp 55 | (0.494775, 0.627145) validated |
| `lamp.matrix-56` | pinmame.output.lamp 56 | (0.458129, 0.598386) validated |
| `lamp.matrix-57` | pinmame.output.lamp 57 | (0.456592, 0.655469) validated |
| `lamp.matrix-58` | pinmame.output.lamp 58 | (0.339488, 0.628159) validated |
| `lamp.matrix-59` | pinmame.output.lamp 59 | (0.301696, 0.598386) validated |
| `lamp.matrix-60` | pinmame.output.lamp 60 | (0.381206, 0.598458) validated |
| `lamp.matrix-61` | pinmame.output.lamp 61 | (0.567435, 0.62671) validated |
| `lamp.matrix-62` | pinmame.output.lamp 62 | (0.533222, 0.598386) validated |
| `lamp.matrix-63` | pinmame.output.lamp 63 | (0.606045, 0.598168) validated |
| `lamp.matrix-64` | pinmame.output.lamp 64 | (0.454654, 0.847011) validated |

## Excluded table objects

- Light.li62 and Light.li63: the table lights the two inserts the other way round, as the manual prints them; each public lamp is recorded at the insert that the ROM and the lamp board give it
- Trigger.sw44: the slot is 0.05 nearer to the rear on two photographed playfields, so the measured slot is recorded
- Flashers f9, f9a, f9b and f15 to f32 and their companions: light effects; each flasher is recorded at its socket
