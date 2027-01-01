# Bugs Bunny's Birthday Ball (Bally, 1990) spatial evidence

**Decision: partial.** Missing: spatial_placement.

x=0 left, x=1 right; y=0 rear/backglass, y=1 apron; normalized VPX/player view.

Spatial seed `tools/seeds/bally/bugs-bunny-s-birthday-ball-1990-spatial.json` SHA-256 `3195503e2c29e89d1f217db532fe5ca67648bbcd5a11741fe25d9bdac5673621`.

The photo register finds each hole, slot, insert and socket on the table's flat picture of the playfield and on photographs of a bare board and of undersides. The callout check fits the manual's location drawings to the playfield and compares the end of each numbered leader. Cameras solved from photographs taken at an angle locate the parts above the board. Where a table object lies within 0.02 of the measurement its exact coordinate is recorded, otherwise the measurement. The excerpt `placement-method.md` describes the pictures; the JSON report lists every offset.

- Photo register: 81 positions on 6 pictures, limit 0.035.
- Callout check: 110 placements against 3 drawings, limit 0.07; excluded callouts:
  - lamps 10: printed in a box behind the drawn playfield, without a leader to its window in the back panel
  - lamps 11: printed in a box behind the drawn playfield, without a leader to its window in the back panel
  - lamps 12: printed in a box behind the drawn playfield, without a leader to its window in the back panel
  - lamps 13: printed in a box behind the drawn playfield, without a leader to its window in the back panel
  - lamps 17: the drawing prints 17 and 19 the wrong way round: the ROM counts a hit on target 62 only while 17 is lit, on 61 with 18 and on 60 with 19, and the switch drawing puts 62 at the front left and 60 at the rear right
  - lamps 19: the drawing prints 17 and 19 the wrong way round: the ROM counts a hit on target 62 only while 17 is lit, on 61 with 18 and on 60 with 19, and the switch drawing puts 62 at the front left and 60 at the rear right
  - lamps 5: printed in a box behind the drawn playfield, without a leader to its window in the back panel
  - lamps 6: printed in a box behind the drawn playfield, without a leader to its window in the back panel
  - lamps 7: printed in a box behind the drawn playfield, without a leader to its window in the back panel
  - lamps 8: printed in a box behind the drawn playfield, without a leader to its window in the back panel
  - lamps 9: printed in a box behind the drawn playfield, without a leader to its window in the back panel
  - solenoids 14: printed without a leader
  - solenoids 18: the drawing and the names of the manual disagree about the side, so the number does not settle the position
  - solenoids 1A: printed without a leader
  - solenoids 1C upper: the upper of the two 1C labels has no leader
  - solenoids 20: the drawing and the names of the manual disagree about the side, so the number does not settle the position
  - solenoids 2A: printed without a leader
  - solenoids 7C: printed outside the ends of the back panel, without a leader
  - solenoids 8C: printed outside the ends of the back panel, without a leader
  - switches 10: printed without a leader
  - switches 11: printed without a leader
  - switches 12: printed without a leader
  - switches 14: printed without a leader
  - switches 18: the number can hardly be read
  - switches 55: the drawing and the names of the manual disagree about the side, so the number does not settle the position
  - switches 56: the drawing and the names of the manual disagree about the side, so the number does not settle the position
  - switches 57: printed beside the flippers; the contacts are on the Backbox Interconnect Board
  - switches 58: printed beside the flippers; the contacts are on the Backbox Interconnect Board
- Cameras above the playfield: 16 parts on 4 photographs.
  - 10,000 window: (0.297, 0.088); other lenses and the second reader's points move it by at most 0.005, all reads off the worst way at once by 0.008.
  - 10,000 window, other machines: (0.298, 0.088); other lenses and the second reader's points move it by at most 0.027, all reads off the worst way at once by 0.042.
  - 100,000 window: (0.177, 0.088); other lenses and the second reader's points move it by at most 0.006, all reads off the worst way at once by 0.008.
  - 100,000 window, other machines: (0.176, 0.088); other lenses and the second reader's points move it by at most 0.049, all reads off the worst way at once by 0.07.
  - 100K window: (0.425, 0.088); other lenses and the second reader's points move it by at most 0.008, all reads off the worst way at once by 0.01.
  - 100K window, other machines: (0.429, 0.088); other lenses and the second reader's points move it by at most 0.015, all reads off the worst way at once by 0.024.
  - 250K window: (0.522, 0.088); other lenses and the second reader's points move it by at most 0.01, all reads off the worst way at once by 0.012.
  - 250K window, other machines: (0.524, 0.088); other lenses and the second reader's points move it by at most 0.008, all reads off the worst way at once by 0.018.
  - 50,000 window: (0.237, 0.088); other lenses and the second reader's points move it by at most 0.006, all reads off the worst way at once by 0.009.
  - 50,000 window, other machines: (0.238, 0.088); other lenses and the second reader's points move it by at most 0.037, all reads off the worst way at once by 0.052.
  - 500K window: (0.617, 0.088); other lenses and the second reader's points move it by at most 0.009, all reads off the worst way at once by 0.01.
  - 500K window, other machines: (0.617, 0.088); other lenses and the second reader's points move it by at most 0.01, all reads off the worst way at once by 0.017.
  - 50K window: (0.328, 0.088); other lenses and the second reader's points move it by at most 0.009, all reads off the worst way at once by 0.011.
  - 50K window, other machines: (0.333, 0.088); other lenses and the second reader's points move it by at most 0.022, all reads off the worst way at once by 0.033.
  - EXTRA BALL window: (0.714, 0.088); other lenses and the second reader's points move it by at most 0.009, all reads off the worst way at once by 0.01.
  - EXTRA BALL window, other machines: (0.715, 0.088); other lenses and the second reader's points move it by at most 0.011, all reads off the worst way at once by 0.015.
  - The focal lengths tried, in lengths of each photograph's long side: `view 1` 0.777 to 0.79; `view 2` 0.805 to 0.845; `view 3` 0.817 to 0.841; `view 4` 0.761 to 0.789. A range ends where the residual of the controls has grown by 10 %.

## Placed devices

| Device | Binding | Placements |
| --- | --- | --- |
| `switch.matrix-10` | pinmame.input.switch 10 | (0.542, 0.954) validated |
| `switch.matrix-11` | pinmame.input.switch 11 | (0.876844, 0.86496) observed |
| `switch.matrix-12` | pinmame.input.switch 12 | (0.819755, 0.879861) observed |
| `switch.matrix-14` | pinmame.input.switch 14 | (0.940469, 0.882523) observed |
| `switch.matrix-15` | pinmame.input.switch 15 | (0.100166, 0.555487) validated |
| `switch.matrix-16` | pinmame.input.switch 16 | (0.365991, 0.447341) validated |
| `switch.matrix-17` | pinmame.input.switch 17 | (0.074871, 0.101502) validated |
| `switch.matrix-18` | pinmame.input.switch 18 | (0.190818, 0.159457) validated |
| `switch.matrix-19` | pinmame.input.switch 19 | (0.571947, 0.377811) validated |
| `switch.matrix-20` | pinmame.input.switch 20 | (0.592482, 0.417413) validated |
| `switch.matrix-21` | pinmame.input.switch 21 | (0.644587, 0.430784) validated |
| `switch.matrix-22` | pinmame.input.switch 22 | (0.696632, 0.444009) validated |
| `switch.matrix-23` | pinmame.input.switch 23 | (0.812868, 0.397921) validated |
| `switch.matrix-24` | pinmame.input.switch 24 | (0.177951, 0.609345) validated |
| `switch.matrix-25` | pinmame.input.switch 25 | (0.302715, 0.574757) validated |
| `switch.matrix-26` | pinmame.input.switch 26 | (0.310589, 0.550024) validated |
| `switch.matrix-27` | pinmame.input.switch 27 | (0.31811, 0.5256) validated |
| `switch.matrix-28` | pinmame.input.switch 28 | (0.426277, 0.38825) validated |
| `switch.matrix-29` | pinmame.input.switch 29 | (0.426405, 0.363747) validated |
| `switch.matrix-30` | pinmame.input.switch 30 | (0.426393, 0.339536) validated |
| `switch.matrix-31` | pinmame.input.switch 31 | (0.817766, 0.534269) validated |
| `switch.matrix-32` | pinmame.input.switch 32 | (0.817645, 0.558795) validated |
| `switch.matrix-33` | pinmame.input.switch 33 | (0.81777, 0.583182) validated |
| `switch.matrix-34` | pinmame.input.switch 34 | (0.817482, 0.607553) validated |
| `switch.matrix-35` | pinmame.input.switch 35 | (0.81777, 0.6318) validated |
| `switch.matrix-36` | pinmame.input.switch 36 | (0.14402, 0.145784) validated |
| `switch.matrix-37` | pinmame.input.switch 37 | (0.246544, 0.145167) validated |
| `switch.matrix-38` | pinmame.input.switch 38 | (0.3499, 0.145182) validated |
| `switch.matrix-39` | pinmame.input.switch 39 | (0.229951, 0.448881) validated |
| `switch.matrix-40` | pinmame.input.switch 40 | (0.231132, 0.576049) validated |
| `switch.matrix-41` | pinmame.input.switch 41 | (0.480027, 0.237105) validated |
| `switch.matrix-42` | pinmame.input.switch 42 | (0.451858, 0.050444) validated |
| `switch.matrix-44` | pinmame.input.switch 44 | (0.098127, 0.295072) validated |
| `switch.matrix-45` | pinmame.input.switch 45 | (0.098381, 0.320577) validated |
| `switch.matrix-46` | pinmame.input.switch 46 | (0.124765, 0.742528) validated |
| `switch.matrix-47` | pinmame.input.switch 47 | (0.191191, 0.743794) validated |
| `switch.matrix-48` | pinmame.input.switch 48 | (0.84777, 0.743482) validated |
| `switch.matrix-49` | pinmame.input.switch 49 | (0.705579, 0.333087) validated |
| `switch.matrix-50` | pinmame.input.switch 50 | (0.749363, 0.109121) validated |
| `switch.matrix-51` | pinmame.input.switch 51 | (0.062417, 0.793216) validated |
| `switch.matrix-52` | pinmame.input.switch 52 | (0.582934, 0.170029) validated |
| `switch.matrix-53` | pinmame.input.switch 53 | (0.779257, 0.199163) validated |
| `switch.matrix-54` | pinmame.input.switch 54 | (0.626158, 0.26206) validated |
| `switch.matrix-55` | pinmame.input.switch 55 | (0.764961, 0.742534) observed |
| `switch.matrix-56` | pinmame.input.switch 56 | (0.26925, 0.751627) observed |
| `switch.matrix-60` | pinmame.input.switch 60 | (0.348363, 0.345421) validated |
| `switch.matrix-61` | pinmame.input.switch 61 | (0.320334, 0.367545) validated |
| `switch.matrix-62` | pinmame.input.switch 62 | (0.291398, 0.389414) validated |
| `device.outhole-kicker` | pinmame.output.solenoid 1 | (0.542, 0.954) validated |
| `device.shooter-lane-feeder` | pinmame.output.solenoid 2 | (0.876844, 0.86496) observed |
| `device.eject-hole` | pinmame.output.solenoid 5 | (0.365991, 0.447341) validated |
| `device.right-drop-target-bank-reset` | pinmame.output.solenoid 6 | (0.644587, 0.430784) validated |
| `device.looney-wheel-relay` | pinmame.output.solenoid 9 | (0.242689, 0.630298) validated; (0.241846, 0.650102) validated; (0.280021, 0.671839) validated; (0.348996, 0.687487) validated; (0.420452, 0.696153) validated; (0.503841, 0.698122) validated |
| `device.playfield-g-i-relay` | pinmame.output.solenoid 10 | (0.092, 0.146) validated; (0.196, 0.146) validated; (0.299, 0.146) validated; (0.402, 0.146) validated; (0.475, 0.176) validated; (0.787, 0.094) observed; (0.935, 0.125) observed; (0.76, 0.352) validated; (0.685, 0.379) validated; (0.732, 0.406) validated; (0.185, 0.55) validated; (0.076, 0.6) validated; (0.234, 0.739) validated; (0.269, 0.781) validated; (0.274, 0.84) observed; (0.792, 0.741) validated; (0.761, 0.772) validated; (0.775, 0.829) validated; (0.484, 0.785) validated; (0.526, 0.783) validated; (0.0546, 0.2151) observed; (0.0511, 0.274) observed; (0.0538, 0.3621) observed; (0.4085, 0.3293) observed; (0.473, 0.2594) observed; (0.4122, 0.2012) observed |
| `device.ball-launcher` | pinmame.output.solenoid 13 | (0.190818, 0.159457) validated |
| `device.left-outlane-kickback` | pinmame.output.solenoid 14 | (0.062417, 0.793216) validated |
| `device.top-kicker-sling` | pinmame.output.solenoid 15 | (0.705579, 0.333087) validated |
| `device.tunes-wheel-relay` | pinmame.output.solenoid 16 | (0.590763, 0.695898) validated; (0.664044, 0.687012) validated; (0.724968, 0.673995) validated; (0.770744, 0.651669) validated; (0.769232, 0.630585) validated |
| `device.left-jet-bumper` | pinmame.output.solenoid 17 | (0.582934, 0.170029) validated |
| `device.left-kicker-sling` | pinmame.output.solenoid 18 | (0.764961, 0.742534) observed |
| `device.right-jet-bumper` | pinmame.output.solenoid 19 | (0.779257, 0.199163) validated |
| `device.right-kicker-sling` | pinmame.output.solenoid 20 | (0.26925, 0.751627) observed |
| `device.lower-jet-bumper` | pinmame.output.solenoid 21 | (0.626158, 0.26206) validated |
| `device.left-ramp-flashers` | pinmame.output.solenoid 25 | (0.075249, 0.620625) validated; (0.242154, 0.157427) observed |
| `device.l-standup-target-flashers` | pinmame.output.solenoid 26 | (0.136369, 0.598601) validated |
| `device.50-million-flashers` | pinmame.output.solenoid 27 | (0.481194, 0.489494) validated |
| `device.tazz-ramp-flashers` | pinmame.output.solenoid 28 | (0.509, 0.244) validated |
| `device.right-drop-bank-standup-flashers` | pinmame.output.solenoid 29 | (0.640181, 0.378827) validated |
| `device.bugs-face-flashers` | pinmame.output.solenoid 30 | (0.504, 0.774) validated |
| `device.top-left-flashers` | pinmame.output.solenoid 31 | (0.099159, 0.087882) observed |
| `device.right-back-panel-flashers` | pinmame.output.solenoid 32 | (0.835527, 0.088206) observed |
| `lamp.matrix-1` | pinmame.output.lamp 1 | (0.507135, 0.874234) validated |
| `lamp.matrix-2` | pinmame.output.lamp 2 | (0.582934, 0.170029) validated |
| `lamp.matrix-3` | pinmame.output.lamp 3 | (0.779257, 0.199163) validated |
| `lamp.matrix-4` | pinmame.output.lamp 4 | (0.626158, 0.26206) validated |
| `lamp.matrix-5` | pinmame.output.lamp 5 | (0.291675, 0.088339) validated |
| `lamp.matrix-6` | pinmame.output.lamp 6 | (0.23166, 0.08817) validated |
| `lamp.matrix-7` | pinmame.output.lamp 7 | (0.170358, 0.088254) validated |
| `lamp.matrix-8` | pinmame.output.lamp 8 | (0.100263, 0.088287) observed |
| `lamp.matrix-9` | pinmame.output.lamp 9 | (0.326446, 0.088066) validated |
| `lamp.matrix-10` | pinmame.output.lamp 10 | (0.423266, 0.087723) validated |
| `lamp.matrix-11` | pinmame.output.lamp 11 | (0.518938, 0.087756) validated |
| `lamp.matrix-12` | pinmame.output.lamp 12 | (0.613672, 0.087889) validated |
| `lamp.matrix-13` | pinmame.output.lamp 13 | (0.712588, 0.087973) validated |
| `lamp.matrix-14` | pinmame.output.lamp 14 | (0.143239, 0.103572) validated |
| `lamp.matrix-15` | pinmame.output.lamp 15 | (0.246997, 0.10322) validated |
| `lamp.matrix-16` | pinmame.output.lamp 16 | (0.349896, 0.103498) validated |
| `lamp.matrix-17` | pinmame.output.lamp 17 | (0.227505, 0.372854) validated |
| `lamp.matrix-18` | pinmame.output.lamp 18 | (0.259908, 0.350653) validated |
| `lamp.matrix-19` | pinmame.output.lamp 19 | (0.294593, 0.326015) validated |
| `lamp.matrix-20` | pinmame.output.lamp 20 | (0.565168, 0.43521) validated |
| `lamp.matrix-21` | pinmame.output.lamp 21 | (0.620461, 0.45063) validated |
| `lamp.matrix-22` | pinmame.output.lamp 22 | (0.677386, 0.462182) validated |
| `lamp.matrix-23` | pinmame.output.lamp 23 | (0.743981, 0.507649) validated |
| `lamp.matrix-24` | pinmame.output.lamp 24 | (0.131066, 0.657567) validated |
| `lamp.matrix-25` | pinmame.output.lamp 25 | (0.852311, 0.544376) validated |
| `lamp.matrix-26` | pinmame.output.lamp 26 | (0.852278, 0.562707) validated |
| `lamp.matrix-27` | pinmame.output.lamp 27 | (0.852217, 0.583648) validated |
| `lamp.matrix-28` | pinmame.output.lamp 28 | (0.853611, 0.604156) validated |
| `lamp.matrix-29` | pinmame.output.lamp 29 | (0.853887, 0.621781) validated |
| `lamp.matrix-30` | pinmame.output.lamp 30 | (0.273628, 0.5633) validated |
| `lamp.matrix-31` | pinmame.output.lamp 31 | (0.27826, 0.547321) validated |
| `lamp.matrix-32` | pinmame.output.lamp 32 | (0.283687, 0.52962) validated |
| `lamp.matrix-33` | pinmame.output.lamp 33 | (0.387256, 0.376031) validated |
| `lamp.matrix-34` | pinmame.output.lamp 34 | (0.38591, 0.360066) validated |
| `lamp.matrix-35` | pinmame.output.lamp 35 | (0.385195, 0.344834) validated |
| `lamp.matrix-36` | pinmame.output.lamp 36 | (0.126995, 0.812065) validated |
| `lamp.matrix-37` | pinmame.output.lamp 37 | (0.061533, 0.696412) validated |
| `lamp.matrix-38` | pinmame.output.lamp 38 | (0.124942, 0.696652) validated |
| `lamp.matrix-39` | pinmame.output.lamp 39 | (0.190955, 0.696533) validated |
| `lamp.matrix-40` | pinmame.output.lamp 40 | (0.849202, 0.695114) validated |
| `lamp.matrix-41` | pinmame.output.lamp 41 | (0.501685, 0.544076) validated |
| `lamp.matrix-42` | pinmame.output.lamp 42 | (0.567686, 0.550602) validated |
| `lamp.matrix-43` | pinmame.output.lamp 43 | (0.633008, 0.553982) validated |
| `lamp.matrix-44` | pinmame.output.lamp 44 | (0.670713, 0.576816) validated |
| `lamp.matrix-45` | pinmame.output.lamp 45 | (0.634354, 0.594105) validated |
| `lamp.matrix-46` | pinmame.output.lamp 46 | (0.571447, 0.600056) validated |
| `lamp.matrix-47` | pinmame.output.lamp 47 | (0.504792, 0.604732) validated |
| `lamp.matrix-48` | pinmame.output.lamp 48 | (0.438667, 0.599606) validated |
| `lamp.matrix-49` | pinmame.output.lamp 49 | (0.375768, 0.59432) validated |
| `lamp.matrix-50` | pinmame.output.lamp 50 | (0.337817, 0.576769) validated |
| `lamp.matrix-51` | pinmame.output.lamp 51 | (0.373381, 0.553193) validated |
| `lamp.matrix-52` | pinmame.output.lamp 52 | (0.432708, 0.556498) validated |
| `lamp.matrix-53` | pinmame.output.lamp 53 | (0.159586, 0.28331) validated |
| `lamp.matrix-54` | pinmame.output.lamp 54 | (0.151529, 0.311988) validated |
| `lamp.matrix-63` | pinmame.output.lamp 63 | (0.230767, 0.53832) validated |
| `lamp.matrix-64` | pinmame.output.lamp 64 | (0.151975, 0.393203) validated |

## Excluded table objects

- Trigger.sw10: 0.056 away from the outhole switch that both undersides show
- Light.f125b: the script lights the bulb under the left ramp with 26, where the drawing prints 1C; recorded as the first emitter of 25
- Lights L17 and L19, L50 and L51: the script's numbers are the wrong way round, the recorded objects are those of the right insert
- Lights and bulb meshes of the table's G.I. and insert layers that only carry glow or light maps
