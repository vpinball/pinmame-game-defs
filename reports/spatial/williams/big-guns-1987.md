# Big Guns (Williams, 1987) spatial evidence

**Decision: partial.** Missing: spatial_placement.

x=0 left, x=1 right; y=0 rear/backglass, y=1 apron; normalized VPX/player view.

Spatial seed `tools/seeds/williams/big-guns-1987-spatial.json` SHA-256 `6862ff658ab5aafbe6c9863367c5c715f560c3705a97fe8f848aff0eede27b77`.

The photo register finds each hole, slot, insert and socket on the table's flat picture of the playfield and on photographs of a bare board and of undersides. The callout check fits the manual's location drawings to the playfield and compares the end of each numbered leader. Where a table object lies within 0.02 of the measurement its exact coordinate is recorded, otherwise the measurement. The excerpt `placement-method.md` describes the pictures; the JSON report lists every offset.

- Photo register: 80 positions on 4 pictures, limit 0.035.
- Callout check: 88 placements against 3 drawings, limit 0.07; excluded callouts:
  - lamps 41-48: one brace stands for the eight squares
  - switches 20: its leader disappears between the lines of the rails at the rear, so the end that was read is not its end
  - switches 58: its leader disappears between the lines of the rails at the rear, so the end that was read is not its end; the leader can be followed towards the Force Field target
- Callouts beyond the limit, which settle nothing: `switch.matrix-39.sensor`.

## Placed devices

| Device | Binding | Placements |
| --- | --- | --- |
| `switch.matrix-10` | pinmame.input.switch 10 | (0.44958, 0.972898) validated |
| `switch.matrix-11` | pinmame.input.switch 11 | (0.874475, 0.859676) validated |
| `switch.matrix-12` | pinmame.input.switch 12 | (0.808, 0.878) observed |
| `switch.matrix-13` | pinmame.input.switch 13 | (0.759, 0.899) observed |
| `switch.matrix-15` | pinmame.input.switch 15 | (0.454034, 0.874973) validated |
| `switch.matrix-17` | pinmame.input.switch 17 | (0.33062, 0.089666) validated |
| `switch.matrix-18` | pinmame.input.switch 18 | (0.285977, 0.105876) validated |
| `switch.matrix-19` | pinmame.input.switch 19 | (0.237658, 0.123607) validated |
| `switch.matrix-20` | pinmame.input.switch 20 | (0.574317, 0.087893) observed |
| `switch.matrix-21` | pinmame.input.switch 21 | (0.621061, 0.105623) validated |
| `switch.matrix-22` | pinmame.input.switch 22 | (0.666754, 0.121581) validated |
| `switch.matrix-23` | pinmame.input.switch 23 | (0.123424, 0.712513) validated |
| `switch.matrix-24` | pinmame.input.switch 24 | (0.790966, 0.704914) validated |
| `switch.matrix-25` | pinmame.input.switch 25 | (0.086266, 0.526532) validated |
| `switch.matrix-26` | pinmame.input.switch 26 | (0.095982, 0.500823) validated |
| `switch.matrix-27` | pinmame.input.switch 27 | (0.25046, 0.419168) validated |
| `switch.matrix-28` | pinmame.input.switch 28 | (0.284861, 0.393839) validated |
| `switch.matrix-29` | pinmame.input.switch 29 | (0.316636, 0.370536) validated |
| `switch.matrix-30` | pinmame.input.switch 30 | (0.592962, 0.371011) validated |
| `switch.matrix-31` | pinmame.input.switch 31 | (0.626773, 0.394852) validated |
| `switch.matrix-32` | pinmame.input.switch 32 | (0.660649, 0.418471) validated |
| `switch.matrix-33` | pinmame.input.switch 33 | (0.83771, 0.506839) validated |
| `switch.matrix-34` | pinmame.input.switch 34 | (0.84782, 0.531598) validated |
| `switch.matrix-35` | pinmame.input.switch 35 | (0.067752, 0.303445) validated |
| `switch.matrix-36` | pinmame.input.switch 36 | (0.893382, 0.316616) validated |
| `switch.matrix-37` | pinmame.input.switch 37 | (0.190651, 0.375887) validated |
| `switch.matrix-38` | pinmame.input.switch 38 | (0.722164, 0.374113) validated |
| `switch.matrix-39` | pinmame.input.switch 39 | (0.180738, 0.07336) validated |
| `switch.matrix-40` | pinmame.input.switch 40 | (0.737723, 0.075386) validated |
| `switch.matrix-54` | pinmame.input.switch 54 | (0.950105, 0.878166) validated |
| `switch.matrix-55` | pinmame.input.switch 55 | (0.098739, 0.086373) validated |
| `switch.matrix-56` | pinmame.input.switch 56 | (0.826155, 0.109169) validated |
| `switch.matrix-57` | pinmame.input.switch 57 | (0.526261, 0.040274) validated |
| `switch.matrix-58` | pinmame.input.switch 58 | (0.497308, 0.077856) validated |
| `switch.matrix-59` | pinmame.input.switch 59 | (0.810399, 0.092452) observed |
| `switch.matrix-60` | pinmame.input.switch 60 | (0.04937, 0.78926) validated |
| `switch.matrix-61` | pinmame.input.switch 61 | (0.865546, 0.696555) validated |
| `switch.matrix-63` | pinmame.input.switch 63 | (0.228, 0.729) validated |
| `switch.matrix-64` | pinmame.input.switch 64 | (0.679, 0.728) validated |
| `device.outhole-kicker` | pinmame.output.solenoid 1 | (0.44958, 0.972898) validated |
| `device.ball-shooter-lane-feeder` | pinmame.output.solenoid 2 | (0.874475, 0.859676) validated |
| `device.ball-popper` | pinmame.output.solenoid 3 | (0.526261, 0.040274) validated |
| `device.left-eject` | pinmame.output.solenoid 4 | (0.067752, 0.303445) validated |
| `device.right-eject` | pinmame.output.solenoid 5 | (0.893382, 0.316616) validated |
| `device.left-cannon` | pinmame.output.solenoid 6 | (0.190651, 0.375887) validated |
| `device.right-cannon` | pinmame.output.solenoid 7 | (0.722164, 0.374113) validated |
| `device.left-playfield-g-i-relay` | pinmame.output.solenoid 9 | (0.047, 0.083) validated; (0.045, 0.436) validated; (0.171, 0.714) validated; (0.213, 0.744) validated |
| `device.right-playfield-g-i-relay` | pinmame.output.solenoid 10 | (0.891, 0.039) validated; (0.948, 0.117) validated; (0.949, 0.214) validated; (0.875, 0.439) validated; (0.737, 0.712) validated; (0.696, 0.744) validated |
| `device.right-drop-target-reset` | pinmame.output.solenoid 13 | (0.621061, 0.105623) validated |
| `device.force-field-flipper-post` | pinmame.output.solenoid 14 | (0.454034, 0.874973) validated |
| `device.invincible-lamp` | pinmame.output.solenoid 15 | (0.457458, 0.796353) validated |
| `device.left-outlane-kickback` | pinmame.output.solenoid 18 | (0.041492, 0.894883) validated |
| `device.right-gate` | pinmame.output.solenoid 19 | (0.824317, 0.75209) validated |
| `device.left-drop-target-reset` | pinmame.output.solenoid 20 | (0.285977, 0.105876) validated |
| `device.left-kicker` | pinmame.output.solenoid 21 | (0.217428, 0.707577) validated |
| `device.right-kicker` | pinmame.output.solenoid 22 | (0.690469, 0.705772) validated |
| `device.lower-left-and-queen-flashers` | pinmame.output.solenoid 26 | (0.257878, 0.622974) validated |
| `device.lower-right-and-man-flashers` | pinmame.output.solenoid 27 | (0.654674, 0.625887) validated |
| `device.left-cannon-and-left-flashers` | pinmame.output.solenoid 29 | (0.188025, 0.356636) observed |
| `device.right-cannon-and-right-flashers` | pinmame.output.solenoid 30 | (0.721639, 0.331307) observed |
| `device.left-troll-and-big-flashers` | pinmame.output.solenoid 31 | (0.217, 0.096) validated |
| `device.right-troll-and-guns-flashers` | pinmame.output.solenoid 32 | (0.703, 0.1) validated |
| `lamp.matrix-6` | pinmame.output.lamp 6 | (0.45562, 0.875253) validated; (0.454044, 0.876013) observed |
| `lamp.matrix-7` | pinmame.output.lamp 7 | (0.334034, 0.727964) validated |
| `lamp.matrix-8` | pinmame.output.lamp 8 | (0.411765, 0.065856) validated |
| `lamp.matrix-10` | pinmame.output.lamp 10 | (0.358981, 0.622847) validated |
| `lamp.matrix-11` | pinmame.output.lamp 11 | (0.413866, 0.632219) validated |
| `lamp.matrix-12` | pinmame.output.lamp 12 | (0.495273, 0.631459) validated |
| `lamp.matrix-13` | pinmame.output.lamp 13 | (0.551996, 0.618668) validated |
| `lamp.matrix-14` | pinmame.output.lamp 14 | (0.455882, 0.609549) validated |
| `lamp.matrix-15` | pinmame.output.lamp 15 | (0.046744, 0.723911) validated |
| `lamp.matrix-16` | pinmame.output.lamp 16 | (0.871324, 0.644377) validated |
| `lamp.matrix-17` | pinmame.output.lamp 17 | (0.383141, 0.119934) validated |
| `lamp.matrix-18` | pinmame.output.lamp 18 | (0.330882, 0.138298) validated |
| `lamp.matrix-19` | pinmame.output.lamp 19 | (0.282826, 0.154635) validated |
| `lamp.matrix-20` | pinmame.output.lamp 20 | (0.524685, 0.118414) validated |
| `lamp.matrix-21` | pinmame.output.lamp 21 | (0.573792, 0.137285) validated |
| `lamp.matrix-22` | pinmame.output.lamp 22 | (0.626576, 0.154382) validated |
| `lamp.matrix-23` | pinmame.output.lamp 23 | (0.122374, 0.659321) validated |
| `lamp.matrix-24` | pinmame.output.lamp 24 | (0.793067, 0.653749) validated |
| `lamp.matrix-25` | pinmame.output.lamp 25 | (0.145755, 0.552504) validated |
| `lamp.matrix-26` | pinmame.output.lamp 26 | (0.161854, 0.523398) validated |
| `lamp.matrix-27` | pinmame.output.lamp 27 | (0.284401, 0.45884) validated |
| `lamp.matrix-28` | pinmame.output.lamp 28 | (0.321166, 0.433004) validated |
| `lamp.matrix-29` | pinmame.output.lamp 29 | (0.357405, 0.408435) validated |
| `lamp.matrix-30` | pinmame.output.lamp 30 | (0.553309, 0.408181) validated |
| `lamp.matrix-31` | pinmame.output.lamp 31 | (0.587447, 0.433511) validated |
| `lamp.matrix-32` | pinmame.output.lamp 32 | (0.616859, 0.46112) validated |
| `lamp.matrix-33` | pinmame.output.lamp 33 | (0.772015, 0.531112) validated |
| `lamp.matrix-34` | pinmame.output.lamp 34 | (0.779701, 0.560565) validated |
| `lamp.matrix-35` | pinmame.output.lamp 35 | (0.130349, 0.442965) validated |
| `lamp.matrix-36` | pinmame.output.lamp 36 | (0.769958, 0.456054) validated |
| `lamp.matrix-37` | pinmame.output.lamp 37 | (0.190914, 0.489488) validated |
| `lamp.matrix-38` | pinmame.output.lamp 38 | (0.716124, 0.504559) validated |
| `lamp.matrix-39` | pinmame.output.lamp 39 | (0.109506, 0.81117) validated |
| `lamp.matrix-40` | pinmame.output.lamp 40 | (0.840861, 0.794073) validated |
| `lamp.matrix-41` | pinmame.output.lamp 41 | (0.452994, 0.531155) validated |
| `lamp.matrix-42` | pinmame.output.lamp 42 | (0.454044, 0.501393) validated |
| `lamp.matrix-43` | pinmame.output.lamp 43 | (0.454832, 0.469732) validated |
| `lamp.matrix-44` | pinmame.output.lamp 44 | (0.453256, 0.440476) validated |
| `lamp.matrix-45` | pinmame.output.lamp 45 | (0.454569, 0.410334) validated |
| `lamp.matrix-46` | pinmame.output.lamp 46 | (0.454569, 0.379939) validated |
| `lamp.matrix-47` | pinmame.output.lamp 47 | (0.454044, 0.350557) validated |
| `lamp.matrix-48` | pinmame.output.lamp 48 | (0.455095, 0.319402) validated |
| `lamp.matrix-54` | pinmame.output.lamp 54 | (0.580882, 0.727964) validated |
| `lamp.matrix-55` | pinmame.output.lamp 55 | (0.307248, 0.070162) validated |
| `lamp.matrix-56` | pinmame.output.lamp 56 | (0.606618, 0.064843) validated |
| `lamp.matrix-62` | pinmame.output.lamp 62 | (0.458508, 0.104357) validated |
| `lamp.matrix-63` | pinmame.output.lamp 63 | (0.356486, 0.182751) validated; (0.356486, 0.182751) validated |
| `lamp.matrix-64` | pinmame.output.lamp 64 | (0.557511, 0.181104) validated; (0.557511, 0.181104) validated |

## Excluded table objects

- Flasher.Flasher25 and Light.solenoid25: a glow on the table's back wall, not the two bulbs of 01C
- Light.L41 to Light.L48: the table numbers the bonus ladder from the rear, so lamp n is placed at Light.L(89 - n)
- Light.Flasher26b and Light.Flasher28b: backglass effects that the table draws on the playfield
- Light.Light1 to Light.Light5, Light.Light9, Trigger.Trigger4 to Trigger.Trigger8 and Kicker.Kicker6: the King's Chamber, which the table builds into its playfield
- Lights of the collections GIL and GIR: they stand where the glow looks right, not at the sockets

## Unplaced devices

| Device | Label |
| --- | --- |
| `device.ball-popper-flashers` | Ball Popper Flashers |
