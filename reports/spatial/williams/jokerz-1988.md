# Jokerz! (Williams, 1988) spatial evidence

**Decision: author_ready.** Missing: nothing.

x=0 left, x=1 right; y=0 rear/backglass, y=1 apron; normalized VPX/player view.

Spatial seed `tools/seeds/williams/jokerz-1988-spatial.json` SHA-256 `802e1270a35d1696078d3a40efadbc68593b32f9ee46ae9cbe923c7c9e26eaff`.

The photo register finds each hole, slot, insert and socket on the table's flat picture of the playfield and on photographs of a bare board and of undersides. The callout check fits the manual's location drawings to the playfield and compares the end of each numbered leader. Cameras solved from photographs taken at an angle locate the parts above the board. Where a table object lies within 0.02 of the measurement its exact coordinate is recorded, otherwise the measurement. The excerpt `placement-method.md` describes the pictures; the JSON report lists every offset.

- Photo register: 111 positions on 5 pictures, limit 0.035.
- Callout check: 112 placements against 3 drawings, limit 0.07; excluded callouts:
  - lamps 31: callouts 31 and 32 are drawn the wrong way round: the cards printed beside the windows, the switch callouts and the names in the lamp test put the Jack fourth and the Ten fifth
  - lamps 32: see 31
  - solenoids 09: its leader ends between the two domes
  - solenoids 15: its leader ends on the motor body beside the ramp opening
  - switches 15: callouts 15 and 16 are drawn the wrong way round: the wire colours on three undersides show switch 15 at the front of the opening and 16 at its rear
  - switches 16: see 15
  - switches 40: printed for the spinner switch and read as 40; its leader does not reach the part
- Callouts beyond the limit, which settle nothing: `device.outhole-kicker.effect`, `switch.matrix-49.sensor`, `switch.matrix-52.sensor`.
- Cameras above the playfield: 8 parts on 14 photographs.
  - left dome at the middle: (0.049, 0.411), 0.012 from drawing callout 07C; other lenses and the second reader's points move it by at most 0.015, all reads off the worst way at once by 0.016.
  - left dome on the centre ramp: (0.406, 0.359); other lenses and the second reader's points move it by at most 0.002, all reads off the worst way at once by 0.005.
  - left ramp switch wire: (0.075, 0.159), 0.015 from Trigger.sw49; other lenses and the second reader's points move it by at most 0.017, all reads off the worst way at once by 0.02.
  - right dome at the middle: (0.954, 0.387), 0.016 from drawing callout 08C; other lenses and the second reader's points move it by at most 0.017, all reads off the worst way at once by 0.02.
  - right dome on the centre ramp: (0.598, 0.347); other lenses and the second reader's points move it by at most 0.002, all reads off the worst way at once by 0.005.
  - right ramp switch wire: (0.913, 0.165), 0.012 from Trigger.sw50; other lenses and the second reader's points move it by at most 0.016, all reads off the worst way at once by 0.018.
  - spinner: (0.821, 0.219), 0.01 from Spinner.sw48; other lenses and the second reader's points move it by at most 0.014, all reads off the worst way at once by 0.028.
  - top left dome: (0.157, 0.256); other lenses and the second reader's points move it by at most 0.005, all reads off the worst way at once by 0.009.
  - The focal lengths tried, in lengths of each photograph's long side: `view 1` 0.746 to 0.775; `view 10` 0.762 to 0.787; `view 11` 0.759 to 0.783; `view 12` 0.696 to 0.725; `view 13` 0.668 to 0.755; `view 14` 0.738 to 0.916; `view 2` 0.637 to 0.701; `view 3` 0.65 to 0.686; `view 4` 0.745 to 0.776; `view 5` 0.787 to 0.816; `view 6` 0.734 to 0.753; `view 7` 0.67 to 0.73; `view 8` 0.752 to 0.792; `view 9` 0.813 to 0.858. A range ends where the residual of the controls has grown by 10 %.
- Cameras on the upper playfield: 5 parts on 6 photographs.
  - window 1 of the card row: (0.319, 0.115), 0.002 from Light.l28; other lenses and the second reader's points move it by at most 0.002, all reads off the worst way at once by 0.003.
  - window 2 of the card row: (0.411, 0.114), 0.0 from Light.l29; other lenses and the second reader's points move it by at most 0.001, all reads off the worst way at once by 0.002.
  - window 3 of the card row: (0.502, 0.113), 0.001 from Light.l30; other lenses and the second reader's points move it by at most 0.001, all reads off the worst way at once by 0.001.
  - window 4 of the card row: (0.594, 0.113), 0.0 from Light.l31; other lenses and the second reader's points move it by at most 0.001, all reads off the worst way at once by 0.001.
  - window 5 of the card row: (0.687, 0.113), 0.003 from Light.l32; other lenses and the second reader's points move it by at most 0.004, all reads off the worst way at once by 0.007.
  - The focal lengths tried, in lengths of each photograph's long side: `plate view 1` 1.052 to 1.141; `plate view 2` 0.801 to 0.836; `plate view 3` 0.886 to 1.314; `plate view 4` 1.252 to 1.326; `plate view 5` 0.706 to 0.763; `plate view 6` 1.452 to 1.554. A range ends where the residual of the controls has grown by 10 %.
- Parts outside the controls of those cameras, each held by its callout: first tube from the left (0.279374, 0.018739), fourth tube from the left (0.718559, 0.019572), second tube from the left (0.34649, 0.007289), third tube from the left (0.651296, 0.006363).

## Placed devices

| Device | Binding | Placements |
| --- | --- | --- |
| `switch.matrix-10` | pinmame.input.switch 10 | (0.55, 0.948) validated |
| `switch.matrix-11` | pinmame.input.switch 11 | (0.862825, 0.864056) validated |
| `switch.matrix-12` | pinmame.input.switch 12 | (0.8, 0.881) validated |
| `switch.matrix-13` | pinmame.input.switch 13 | (0.743, 0.897) validated |
| `switch.matrix-14` | pinmame.input.switch 14 | (0.940649, 0.890287) validated |
| `switch.matrix-15` | pinmame.input.switch 15 | (0.471, 0.465) validated |
| `switch.matrix-16` | pinmame.input.switch 16 | (0.46, 0.419) validated |
| `switch.matrix-17` | pinmame.input.switch 17 | (0.387761, 0.173695) validated |
| `switch.matrix-18` | pinmame.input.switch 18 | (0.492192, 0.173529) validated |
| `switch.matrix-19` | pinmame.input.switch 19 | (0.597307, 0.174026) validated |
| `switch.matrix-20` | pinmame.input.switch 20 | (0.055269, 0.728158) validated |
| `switch.matrix-21` | pinmame.input.switch 21 | (0.130314, 0.727789) validated |
| `switch.matrix-22` | pinmame.input.switch 22 | (0.774002, 0.728196) validated |
| `switch.matrix-23` | pinmame.input.switch 23 | (0.848561, 0.72875) validated |
| `switch.matrix-24` | pinmame.input.switch 24 | (0.266427, 0.145253) validated |
| `switch.matrix-25` | pinmame.input.switch 25 | (0.096575, 0.449933) validated |
| `switch.matrix-26` | pinmame.input.switch 26 | (0.093512, 0.478842) validated |
| `switch.matrix-27` | pinmame.input.switch 27 | (0.089757, 0.506532) validated |
| `switch.matrix-28` | pinmame.input.switch 28 | (0.318848, 0.156459) validated |
| `switch.matrix-29` | pinmame.input.switch 29 | (0.411567, 0.156459) validated |
| `switch.matrix-30` | pinmame.input.switch 30 | (0.502327, 0.156459) validated |
| `switch.matrix-31` | pinmame.input.switch 31 | (0.59275, 0.156459) validated |
| `switch.matrix-32` | pinmame.input.switch 32 | (0.684147, 0.156459) validated |
| `switch.matrix-36` | pinmame.input.switch 36 | (0.8735, 0.449767) validated |
| `switch.matrix-37` | pinmame.input.switch 37 | (0.883243, 0.477175) validated |
| `switch.matrix-38` | pinmame.input.switch 38 | (0.893898, 0.505659) validated |
| `switch.matrix-41` | pinmame.input.switch 41 | (0.221766, 0.243463) validated |
| `switch.matrix-42` | pinmame.input.switch 42 | (0.211731, 0.272003) validated |
| `switch.matrix-43` | pinmame.input.switch 43 | (0.201778, 0.29941) validated |
| `switch.matrix-44` | pinmame.input.switch 44 | (0.079046, 0.281024) validated |
| `switch.matrix-45` | pinmame.input.switch 45 | (0.036772, 0.607656) validated |
| `switch.matrix-46` | pinmame.input.switch 46 | (0.069434, 0.58394) validated |
| `switch.matrix-47` | pinmame.input.switch 47 | (0.797807, 0.139032) validated |
| `switch.matrix-48` | pinmame.input.switch 48 | (0.812074, 0.220879) validated |
| `switch.matrix-49` | pinmame.input.switch 49 | (0.08891, 0.152154) validated |
| `switch.matrix-50` | pinmame.input.switch 50 | (0.912674, 0.152473) validated |
| `switch.matrix-52` | pinmame.input.switch 52 | (0.498897, 0.385172) validated |
| `switch.matrix-53` | pinmame.input.switch 53 | (0.687702, 0.20915) validated |
| `switch.matrix-56` | pinmame.input.switch 56 | (0.870493, 0.573604) validated |
| `switch.matrix-60` | pinmame.input.switch 60 | (0.393633, 0.265779) validated |
| `switch.matrix-61` | pinmame.input.switch 61 | (0.604461, 0.265852) validated |
| `switch.matrix-62` | pinmame.input.switch 62 | (0.496735, 0.348316) validated |
| `switch.matrix-63` | pinmame.input.switch 63 | (0.222148, 0.724094) validated |
| `switch.matrix-64` | pinmame.input.switch 64 | (0.679575, 0.724102) validated |
| `device.outhole-kicker` | pinmame.output.solenoid 1 | (0.55, 0.948) validated |
| `device.ball-release` | pinmame.output.solenoid 2 | (0.862825, 0.864056) validated |
| `device.bottom-left-3-bank-reset` | pinmame.output.solenoid 3 | (0.093512, 0.478842) validated |
| `device.bottom-right-3-bank-reset` | pinmame.output.solenoid 4 | (0.883243, 0.477175) validated |
| `device.top-left-kicker` | pinmame.output.solenoid 5 | (0.079046, 0.281024) validated |
| `device.top-left-3-bank-reset` | pinmame.output.solenoid 6 | (0.211731, 0.272003) validated |
| `device.bottom-left-locking-kicker` | pinmame.output.solenoid 7 | (0.036772, 0.607656) validated |
| `device.center-ramp-and-jackpot-flashers` | pinmame.output.solenoid 9 | (0.406, 0.359) validated; (0.598, 0.347) validated |
| `device.playfield-and-insert-g-i-relays` | pinmame.output.solenoid 10 | (0.231, 0.09) validated; (0.1, 0.144) validated; (0.332, 0.175) validated; (0.437, 0.174) validated; (0.542, 0.174) validated; (0.647, 0.174) validated; (0.725, 0.15) validated; (0.688, 0.152) validated; (0.863, 0.136) validated; (0.874, 0.169) validated; (0.934, 0.236) validated; (0.848, 0.322) validated; (0.947, 0.349) validated; (0.053, 0.387) validated; (0.141, 0.232) validated; (0.135, 0.274) validated; (0.922, 0.438) validated; (0.938, 0.473) validated; (0.045, 0.47) validated; (0.888, 0.596) validated; (0.851, 0.617) validated; (0.18, 0.696) validated; (0.209, 0.759) validated; (0.722, 0.695) validated; (0.692, 0.757) validated; (0.149, 0.799) validated; (0.752, 0.798) validated; (0.393633, 0.265779) validated; (0.604461, 0.265852) validated; (0.496735, 0.348316) validated |
| `device.center-ramp-motor` | pinmame.output.solenoid 15 | (0.498, 0.464) validated |
| `device.top-right-eject` | pinmame.output.solenoid 16 | (0.797807, 0.139032) validated |
| `device.left-jet-bumper` | pinmame.output.solenoid 17 | (0.393633, 0.265779) validated |
| `device.left-kicker-sling` | pinmame.output.solenoid 18 | (0.222148, 0.724094) validated |
| `device.right-jet-bumper` | pinmame.output.solenoid 19 | (0.604461, 0.265852) validated |
| `device.right-kicker-sling` | pinmame.output.solenoid 20 | (0.679575, 0.724102) validated |
| `device.lower-jet-bumper` | pinmame.output.solenoid 21 | (0.496735, 0.348316) validated |
| `device.ramp-lifter-flashers` | pinmame.output.solenoid 22 | (0.451, 0.417) validated; (0.525748, 0.407941) validated |
| `device.left-upper-playfield-and-jo-flashers` | pinmame.output.solenoid 25 | (0.279374, 0.018739) validated |
| `device.upper-playfield-and-ke-flashers` | pinmame.output.solenoid 26 | (0.34649, 0.007289) validated |
| `device.upper-playfield-and-rz-flashers` | pinmame.output.solenoid 27 | (0.651296, 0.006363) validated |
| `device.right-upper-playfield-and-exclamation-flashers` | pinmame.output.solenoid 28 | (0.718559, 0.019572) validated |
| `device.top-left-drop-target-and-top-jokers-flashers` | pinmame.output.solenoid 30 | (0.157, 0.256) validated |
| `device.bottom-left-drop-target-and-middle-jokers-flashers` | pinmame.output.solenoid 31 | (0.049, 0.411) validated |
| `device.bottom-right-drop-target-and-lower-jokers-flashers` | pinmame.output.solenoid 32 | (0.954, 0.387) validated |
| `lamp.matrix-1` | pinmame.output.lamp 1 | (0.334998, 0.661738) validated |
| `lamp.matrix-2` | pinmame.output.lamp 2 | (0.413285, 0.658877) validated |
| `lamp.matrix-3` | pinmame.output.lamp 3 | (0.491154, 0.659188) validated |
| `lamp.matrix-4` | pinmame.output.lamp 4 | (0.568672, 0.657726) validated |
| `lamp.matrix-5` | pinmame.output.lamp 5 | (0.452524, 0.641587) validated |
| `lamp.matrix-6` | pinmame.output.lamp 6 | (0.37333, 0.64168) validated |
| `lamp.matrix-7` | pinmame.output.lamp 7 | (0.530865, 0.64022) validated |
| `lamp.matrix-8` | pinmame.output.lamp 8 | (0.414292, 0.624174) validated |
| `lamp.matrix-9` | pinmame.output.lamp 9 | (0.492375, 0.62351) validated |
| `lamp.matrix-10` | pinmame.output.lamp 10 | (0.452582, 0.606415) validated |
| `lamp.matrix-11` | pinmame.output.lamp 11 | (0.451295, 0.71163) validated |
| `lamp.matrix-12` | pinmame.output.lamp 12 | (0.412565, 0.693658) validated |
| `lamp.matrix-13` | pinmame.output.lamp 13 | (0.491176, 0.693838) validated |
| `lamp.matrix-14` | pinmame.output.lamp 14 | (0.373902, 0.675984) validated |
| `lamp.matrix-15` | pinmame.output.lamp 15 | (0.452192, 0.676243) validated |
| `lamp.matrix-16` | pinmame.output.lamp 16 | (0.529667, 0.675778) validated |
| `lamp.matrix-17` | pinmame.output.lamp 17 | (0.386339, 0.135017) validated |
| `lamp.matrix-18` | pinmame.output.lamp 18 | (0.490452, 0.135071) validated |
| `lamp.matrix-19` | pinmame.output.lamp 19 | (0.595409, 0.135259) validated |
| `lamp.matrix-20` | pinmame.output.lamp 20 | (0.054106, 0.676118) validated |
| `lamp.matrix-21` | pinmame.output.lamp 21 | (0.129375, 0.676149) validated |
| `lamp.matrix-22` | pinmame.output.lamp 22 | (0.774056, 0.674668) validated |
| `lamp.matrix-23` | pinmame.output.lamp 23 | (0.848754, 0.674579) validated |
| `lamp.matrix-24` | pinmame.output.lamp 24 | (0.28372, 0.214395) validated |
| `lamp.matrix-25` | pinmame.output.lamp 25 | (0.15673, 0.477708) validated |
| `lamp.matrix-26` | pinmame.output.lamp 26 | (0.817717, 0.479004) validated |
| `lamp.matrix-27` | pinmame.output.lamp 27 | (0.27554, 0.273736) validated |
| `lamp.matrix-28` | pinmame.output.lamp 28 | (0.318582, 0.113569) validated |
| `lamp.matrix-29` | pinmame.output.lamp 29 | (0.410647, 0.113356) validated |
| `lamp.matrix-30` | pinmame.output.lamp 30 | (0.50233, 0.113532) validated |
| `lamp.matrix-31` | pinmame.output.lamp 31 | (0.593921, 0.11352) validated |
| `lamp.matrix-32` | pinmame.output.lamp 32 | (0.684781, 0.113446) validated |
| `lamp.matrix-33` | pinmame.output.lamp 33 | (0.818525, 0.209479) validated |
| `lamp.matrix-34` | pinmame.output.lamp 34 | (0.785585, 0.254406) validated |
| `lamp.matrix-35` | pinmame.output.lamp 35 | (0.736701, 0.309247) validated |
| `lamp.matrix-36` | pinmame.output.lamp 36 | (0.316965, 0.796832) validated |
| `lamp.matrix-37` | pinmame.output.lamp 37 | (0.369841, 0.765704) validated |
| `lamp.matrix-38` | pinmame.output.lamp 38 | (0.452459, 0.752934) validated |
| `lamp.matrix-39` | pinmame.output.lamp 39 | (0.534233, 0.764776) validated |
| `lamp.matrix-40` | pinmame.output.lamp 40 | (0.586378, 0.796884) validated |
| `lamp.matrix-41` | pinmame.output.lamp 41 | (0.393963, 0.481212) validated |
| `lamp.matrix-42` | pinmame.output.lamp 42 | (0.601927, 0.480263) validated |
| `lamp.matrix-43` | pinmame.output.lamp 43 | (0.396631, 0.51574) validated |
| `lamp.matrix-44` | pinmame.output.lamp 44 | (0.599259, 0.514399) validated |
| `lamp.matrix-45` | pinmame.output.lamp 45 | (0.111125, 0.3534) validated |
| `lamp.matrix-46` | pinmame.output.lamp 46 | (0.870141, 0.342511) validated |
| `lamp.matrix-47` | pinmame.output.lamp 47 | (0.371864, 0.35157) validated |
| `lamp.matrix-48` | pinmame.output.lamp 48 | (0.620733, 0.351703) validated |
| `lamp.matrix-49` | pinmame.output.lamp 49 | (0.474, 0.561) validated; (0.525, 0.57) validated |
| `lamp.matrix-50` | pinmame.output.lamp 50 | (0.449322, 0.858506) validated |
| `lamp.matrix-51` | pinmame.output.lamp 51 | (0.272893, 0.158235) validated |
| `lamp.matrix-52` | pinmame.output.lamp 52 | (0.367405, 0.158235) validated |
| `lamp.matrix-53` | pinmame.output.lamp 53 | (0.456484, 0.158235) validated |
| `lamp.matrix-54` | pinmame.output.lamp 54 | (0.548477, 0.158235) validated |
| `lamp.matrix-55` | pinmame.output.lamp 55 | (0.640389, 0.158235) validated |
| `lamp.matrix-56` | pinmame.output.lamp 56 | (0.731514, 0.158235) validated |

## Excluded table objects

- Flashers Flasherflash1-Flasherflash5: glow images 0.05-0.07 away from the domes that the photographs locate
- Kickers sw12 and sw13: places where the table keeps waiting balls, 0.06-0.08 from the trough switches seen on the undersides
- The G.I. light at (0.039, 0.543): its hole is empty on three photographed undersides
- Lights and bulb meshes of the table's G.I. and insert layers that only carry glow or light maps
