# Transporter the Rescue spatial audit

Status: partial; the remaining coverage gap is spatial placement.

Bounds: [0, 0, 952.965, 1976.52]. Table coordinates: x / 952.965, y / 1976.52, rounded to six decimals; measured points: three decimals.
Extraction manifest SHA-256: `adbdad05e280be0e58c2364cf9d0992b20624da4ad280ce1ee5001e839818165`.

Recorded placements: 135, 123 of them validated and 12 observed. The G.I. placements began as the table's G.I. bulbs; photographs show a real socket at each of them, but do not prove that no other socket exists.

## Factory drawing check

Seed `tools/seeds/bally/transporter-the-rescue-1989-callouts.json`, SHA-256 `7a6de9071e4bebad01fe132b4bf645f04df10d11766413b9abed371e6b35bbbd`. 78 of 78 checked placements agree with their own callout.


Left out of the check on purpose:

- device.auto-fire-kickback.effect.1: the leader of 14 ends beside the slot of the outer lane, and the drawing does not show the kicker there.
- device.ball-lock-flasher.emitter.1: the leader of 05C ends in open space, and the lamp hangs on a bracket that differs from machine to machine.
- device.ball-popper-flasher.emitter.1: the leader of 07C ends on the bracket at the right wall; photographs of two boards locate the bulb.
- device.left-ball-lock.effect.1: the leader of 05A ends among overlapping outlines.
- device.outhole-drain-kick.effect.1: the leader of 01A ends in empty space at the front edge.
- device.popper-saucer-kick.effect.1: the leader of 06A ends in the open circle in front of the popper.
- device.right-ball-lock.effect.1: the leader of 08A ends in open space.
- device.top-left-flasher.emitter.1: the leader of 03C ends on an arch rail; photographs locate the domes.
- device.top-left-flasher.emitter.2: see device.top-left-flasher.emitter.1.
- device.turn-1-flasher.emitter.1: the end of the leader of 11 merges with other lines.
- device.turn-2-flasher.emitter.1: the number 15 has no leader.
- lamp.lamp-13.emitter.2: the drawing prints the number once, for two bulbs.
- lamp.lamp-14.emitter.2: the drawing prints the number once, for two bulbs.
- lamp.lamp-28.emitter.1: the number 28 stands without a leader above a window of another lamp.
- lamp.lamp-40.emitter.1: the number 40 stands without a leader between two windows.
- lamp.lamp-40.emitter.2: see lamp.lamp-40.emitter.1.
- switch.drain.sensor.1: the number 10 stands below the front edge without a leader; photographs locate the lever.
- switch.saucer-popper.sensor.1: the number 15 stands in the open circle in front of the popper; two bare boards and the wired undersides put the hole and its switch further to the rear.
- switch.transporter-loop.sensor.1: the leader of 31 is broken and its end is uncertain.
- switch.trough-3.sensor.1: the number 13 stands inside the trough opening without a leader and marks no part.

## Photographs

Seed `tools/seeds/bally/transporter-the-rescue-1989-photo-register.json`, SHA-256 `7135ca57df4c2bbdf97605b4a446a2769699277ce80774217a9bf08502645d83`. `scan` is the table's picture of the playfield and `plate-scan` its picture of the upper right level; each photograph is registered to one of them by a homography.

| Image | Controls | Largest residual |
| --- | --- | --- |
| board-1-top | 81 | 0.0048 |
| board-2-top | 89 | 0.009 |
| board-3-lock-plate | 16 | 0.0118 |
| board-3-underside-front | 18 | 0.0072 |
| board-3-underside-middle | 21 | 0.0098 |
| board-3-underside-rear | 15 | 0.0083 |
| board-4-lock-plate | 11 | 0.0088 |
| board-4-underside | 44 | 0.0089 |
| board-5-underside | 38 | 0.0094 |
| board-6-underside | 41 | 0.0096 |
| board-7-underside-front | 15 | 0.0091 |
| board-8-lock-plate | 6 | 0.0082 |
| board-9-lock-plate | 8 | 0.0096 |
| plate-scan | 0 | frame |
| scan | 0 | frame |

| Placement | Measured | Published off by | Checks (offset) | Enclosed |
| --- | --- | --- | --- | --- |
| device.ball-popper-flasher.emitter.1 | 0.785, 0.467 | 0.0 | board-5-underside 0.0072, board-3-underside-rear 0.0082, board-3-underside-middle 0.0035 | no |
| device.ball-release-trough-kick.effect.1 | 0.868, 0.852 | 0.0 | board-5-underside 0.0031 | yes |
| device.gate-open.effect.1 | 0.889, 0.431 | 0.0 | board-5-underside 0.0017, board-4-underside 0.0163, board-3-underside-rear 0.0096, board-3-underside-middle 0.0131 | no |
| device.gi-relay.emitter.1 | 0.694, 0.742 | 0.0 | board-1-top 0.0021, board-2-top 0.001, board-5-underside 0.0069, board-6-underside 0.0036, board-7-underside-front 0.0042 | yes |
| device.gi-relay.emitter.10 | 0.866, 0.171 | 0.0 | board-8-lock-plate 0.0047, board-9-lock-plate 0.0115 | yes |
| device.gi-relay.emitter.11 | 0.745, 0.191 | 0.0 | board-9-lock-plate 0.0089 | yes |
| device.gi-relay.emitter.12 | 0.788, 0.035 | 0.0 | board-4-lock-plate 0.0024 | yes |
| device.gi-relay.emitter.16 | 0.172, 0.271 | 0.0 | board-1-top 0.0008, board-2-top 0.0015, board-4-underside 0.001 | yes |
| device.gi-relay.emitter.17 | 0.216, 0.803 | 0.0 | board-1-top 0.0008, board-2-top 0.0009, board-5-underside 0.004, board-6-underside 0.0026 | yes |
| device.gi-relay.emitter.18 | 0.153, 0.781 | 0.0 | board-1-top 0.0019, board-2-top 0.0014, board-5-underside 0.0019, board-6-underside 0.0023 | yes |
| device.gi-relay.emitter.19 | 0.688, 0.805 | 0.0 | board-1-top 0.0018, board-2-top 0.001, board-6-underside 0.0036 | yes |
| device.gi-relay.emitter.2 | 0.215, 0.742 | 0.0 | board-1-top 0.0001, board-2-top 0.0018, board-4-underside 0.0029, board-5-underside 0.0102, board-6-underside 0.0072 | yes |
| device.gi-relay.emitter.20 | 0.753, 0.783 | 0.0 | board-1-top 0.0012, board-2-top 0.0014, board-3-underside-front 0.0013, board-5-underside 0.0061, board-6-underside 0.005, board-7-underside-front 0.008 | yes |
| device.gi-relay.emitter.21 | 0.835, 0.603 | 0.0 | board-1-top 0.0002, board-2-top 0.0014, board-6-underside 0.0018 | yes |
| device.gi-relay.emitter.22 | 0.072, 0.452 | 0.0 | board-1-top 0.0013, board-2-top 0.0013, board-4-underside 0.0016 | yes |
| device.gi-relay.emitter.23 | 0.047, 0.315 | 0.0 | board-1-top 0.0008, board-2-top 0.001, board-4-underside 0.0024 | no |
| device.gi-relay.emitter.24 | 0.061, 0.481 | 0.0 | board-1-top 0.0013, board-2-top 0.001, board-4-underside 0.0013 | yes |
| device.gi-relay.emitter.25 | 0.046, 0.565 | 0.0 | board-1-top 0.0016, board-2-top 0.0013, board-3-underside-front 0.0071, board-4-underside 0.002, board-5-underside 0.0036, board-6-underside 0.0032 | no |
| device.gi-relay.emitter.26 | 0.601, 0.309 | 0.0 | board-1-top 0.001, board-2-top 0.0011, board-4-underside 0.0039 | yes |
| device.gi-relay.emitter.27 | 0.551, 0.295 | 0.0 | board-1-top 0.0012, board-2-top 0.0008, board-4-underside 0.0026 | yes |
| device.gi-relay.emitter.28 | 0.54, 0.197 | 0.0 | board-1-top 0.0005, board-2-top 0.0005 | yes |
| device.gi-relay.emitter.29 | 0.54, 0.146 | 0.0 | board-1-top 0.0002, board-2-top 0.0005, board-4-underside 0.0036, board-5-underside 0.0032 | yes |
| device.gi-relay.emitter.30 | 0.165, 0.112 | 0.0 | board-1-top 0.0003, board-2-top 0.001, board-4-underside 0.0019 | yes |
| device.gi-relay.emitter.31 | 0.374, 0.121 | 0.0 | board-1-top 0.0004, board-2-top 0.0007, board-4-underside 0.0014 | yes |
| device.gi-relay.emitter.32 | 0.479, 0.113 | 0.0 | board-1-top 0.0008, board-2-top 0.0001, board-4-underside 0.0027 | yes |
| device.gi-relay.emitter.33 | 0.27, 0.121 | 0.0 | board-1-top 0.0001, board-2-top 0.0004, board-4-underside 0.001 | yes |
| device.gi-relay.emitter.6 | 0.956, 0.038 | 0.0 | board-4-lock-plate 0.0015 | yes |
| device.gi-relay.emitter.7 | 0.865, 0.116 | 0.0 | board-8-lock-plate 0.0025, board-9-lock-plate 0.0098 | yes |
| device.gi-relay.emitter.8 | 0.693, 0.107 | 0.0 | board-8-lock-plate 0.0035, board-9-lock-plate 0.0064 | yes |
| device.gi-relay.emitter.9 | 0.618, 0.035 | 0.0 | board-4-lock-plate 0.0046 | yes |
| device.jet-flasher.emitter.1 | 0.078, 0.171 | 0.0 | board-1-top 0.0024, board-2-top 0.0022, board-3-underside-rear 0.0055, board-4-underside 0.0027 | yes |
| device.jet-flasher.emitter.2 | 0.582, 0.171 | 0.0 | board-1-top 0.0011, board-2-top 0.0006, board-3-underside-rear 0.0013, board-4-underside 0.0002, board-5-underside 0.0067 | no |
| device.left-drop-target-bank-reset.effect.1 | 0.11, 0.471 | 0.0 | board-1-top 0.0011, board-2-top 0.0027 | yes |
| device.outhole-drain-kick.effect.1 | 0.552, 0.947 | 0.0 | board-5-underside 0.0043, board-3-underside-front 0.0147 | no |
| device.playfield-2x-flasher.emitter.1 | 0.359, 0.787 | 0.0 | board-7-underside-front 0.0094 | yes |
| device.playfield-3x-flasher.emitter.1 | 0.551, 0.789 | 0.0 | board-6-underside 0.0073, board-7-underside-front 0.0058 | yes |
| device.popper-saucer-kick.effect.1 | 0.837, 0.357 | 0.0 | board-1-top 0.0017, board-2-top 0.0032 | no |
| device.right-drop-target-bank-reset.effect.1 | 0.537, 0.321 | 0.0 | board-1-top 0.0004, board-2-top 0.0005 | yes |
| device.single-standup-flasher.emitter.1 | 0.313, 0.394 | 0.0 | board-5-underside 0.0123, board-3-underside-middle 0.0043 | yes |
| device.solenoid-18.effect.1 | 0.21, 0.704 | 0.0 | board-1-top 0.0123, board-2-top 0.0018 | yes |
| device.solenoid-20.effect.1 | 0.699, 0.704 | 0.0 | board-1-top 0.0121, board-2-top 0.0004 | yes |
| lamp.lamp-1.emitter.1 | 0.454, 0.629 | 0.0 | board-1-top 0.0009, board-2-top 0.0014, board-4-underside 0.0035, board-5-underside 0.0003, board-6-underside 0.0041 | yes |
| lamp.lamp-10.emitter.1 | 0.419, 0.734 | 0.0 | board-1-top 0.0011, board-2-top 0.0011, board-5-underside 0.0034, board-6-underside 0.0056 | yes |
| lamp.lamp-11.emitter.1 | 0.495, 0.733 | 0.0 | board-1-top 0.0043, board-2-top 0.0039, board-3-underside-middle 0.0066, board-3-underside-front 0.0037, board-4-underside 0.0081, board-5-underside 0.0037, board-6-underside 0.0072, board-7-underside-front 0.0034 | yes |
| lamp.lamp-12.emitter.1 | 0.56, 0.722 | 0.0 | board-1-top 0.0047, board-2-top 0.0034, board-4-underside 0.0038, board-5-underside 0.004, board-6-underside 0.0085, board-7-underside-front 0.0012 | yes |
| lamp.lamp-13.emitter.1 | 0.319, 0.772 | 0.0 | board-5-underside 0.0053, board-4-underside 0.0061 | yes |
| lamp.lamp-14.emitter.1 | 0.591, 0.77 | 0.0 | board-5-underside 0.0067, board-4-underside 0.0055, board-7-underside-front 0.0028 | yes |
| lamp.lamp-14.emitter.2 | 0.518, 0.778 | 0.0 | board-5-underside 0.0103, board-3-underside-front 0.0088, board-4-underside 0.0089, board-7-underside-front 0.0082 | yes |
| lamp.lamp-15.emitter.1 | 0.201, 0.425 | 0.0 | board-1-top 0.0017, board-2-top 0.0027, board-5-underside 0.0096, board-6-underside 0.0119 | yes |
| lamp.lamp-16.emitter.1 | 0.236, 0.469 | 0.0 | board-1-top 0.0025, board-2-top 0.0024, board-3-underside-rear 0.0069, board-3-underside-middle 0.0097, board-5-underside 0.0108, board-6-underside 0.0113 | yes |
| lamp.lamp-17.emitter.1 | 0.647, 0.431 | 0.0 | board-1-top 0.0005, board-2-top 0.002, board-3-underside-rear 0.0077, board-3-underside-middle 0.0089, board-4-underside 0.0079, board-5-underside 0.0132 | yes |
| lamp.lamp-19.emitter.1 | 0.196, 0.559 | 0.0 | board-1-top 0.0031, board-2-top 0.0008, board-3-underside-middle 0.0093, board-3-underside-front 0.0098, board-5-underside 0.0105, board-6-underside 0.0095, board-7-underside-front 0.0127 | yes |
| lamp.lamp-2.emitter.1 | 0.695, 0.069 | 0.0 | board-3-lock-plate 0.0024, board-4-lock-plate 0.0043 | yes |
| lamp.lamp-20.emitter.1 | 0.205, 0.531 | 0.0 | board-1-top 0.0032, board-2-top 0.0011, board-3-underside-middle 0.0084, board-4-underside 0.012, board-5-underside 0.0056, board-6-underside 0.0092, board-7-underside-front 0.0086 | yes |
| lamp.lamp-21.emitter.1 | 0.211, 0.503 | 0.0 | board-1-top 0.0008, board-2-top 0.0026, board-3-underside-middle 0.0108, board-5-underside 0.0082, board-6-underside 0.0098 | yes |
| lamp.lamp-22.emitter.1 | 0.471, 0.367 | 0.0 | board-1-top 0.0023, board-2-top 0.0062, board-4-underside 0.0091, board-5-underside 0.0065, board-6-underside 0.0106 | yes |
| lamp.lamp-23.emitter.1 | 0.513, 0.389 | 0.0 | board-1-top 0.0019, board-2-top 0.0041, board-3-underside-rear 0.0153, board-4-underside 0.0062, board-5-underside 0.0043, board-6-underside 0.0044 | yes |
| lamp.lamp-24.emitter.1 | 0.555, 0.412 | 0.0 | board-1-top 0.0044, board-2-top 0.0047, board-3-underside-rear 0.011, board-3-underside-middle 0.0068, board-4-underside 0.0075, board-5-underside 0.004, board-6-underside 0.0031 | yes |
| lamp.lamp-25.emitter.1 | 0.217, 0.062 | 0.0 | board-1-top 0.0009, board-2-top 0.003, board-4-underside 0.0021 | yes |
| lamp.lamp-26.emitter.1 | 0.322, 0.062 | 0.0 | board-1-top 0.0011, board-2-top 0.0017, board-3-underside-rear 0.0049 | yes |
| lamp.lamp-27.emitter.1 | 0.427, 0.062 | 0.0 | board-1-top 0.0012, board-2-top 0.0014, board-3-underside-rear 0.0016, board-4-underside 0.0042 | no |
| lamp.lamp-29.emitter.1 | 0.338, 0.214 | 0.0 | board-1-top 0.0037, board-2-top 0.0039, board-3-underside-rear 0.0089, board-5-underside 0.0091 | yes |
| lamp.lamp-3.emitter.1 | 0.874, 0.069 | 0.0 | board-4-lock-plate 0.0051 | yes |
| lamp.lamp-30.emitter.1 | 0.062, 0.729 | 0.0 | board-1-top 0.0052, board-2-top 0.0051, board-3-underside-middle 0.0086, board-3-underside-front 0.0034, board-4-underside 0.0066, board-5-underside 0.0017, board-6-underside 0.0055 | yes |
| lamp.lamp-31.emitter.1 | 0.063, 0.676 | 0.0 | board-1-top 0.0018, board-2-top 0.0013, board-3-underside-middle 0.0058, board-3-underside-front 0.0062, board-4-underside 0.0042, board-5-underside 0.0005, board-6-underside 0.0046 | yes |
| lamp.lamp-32.emitter.1 | 0.844, 0.761 | 0.0 | board-1-top 0.0005, board-2-top 0.0029, board-3-underside-front 0.0039, board-4-underside 0.0058, board-5-underside 0.0178, board-6-underside 0.0105, board-7-underside-front 0.008 | yes |
| lamp.lamp-33.emitter.1 | 0.137, 0.648 | 0.0 | board-1-top 0.001, board-2-top 0.0027, board-3-underside-middle 0.009, board-3-underside-front 0.0077, board-5-underside 0.0088, board-6-underside 0.0055 | yes |
| lamp.lamp-34.emitter.1 | 0.774, 0.647 | 0.0 | board-1-top 0.0018, board-2-top 0.0017, board-5-underside 0.0122, board-6-underside 0.0074 | yes |
| lamp.lamp-35.emitter.1 | 0.682, 0.566 | 0.0 | board-2-top 0.0092, board-4-underside 0.0096, board-5-underside 0.0122, board-6-underside 0.0114 | yes |
| lamp.lamp-37.emitter.1 | 0.405, 0.553 | 0.0 | board-2-top 0.0016, board-3-underside-middle 0.0063, board-4-underside 0.0052, board-5-underside 0.0029, board-6-underside 0.0005, board-7-underside-front 0.0086 | yes |
| lamp.lamp-38.emitter.1 | 0.381, 0.507 | 0.0 | board-2-top 0.0032, board-3-underside-middle 0.0024, board-5-underside 0.0073, board-6-underside 0.0045, board-7-underside-front 0.0117 | yes |
| lamp.lamp-39.emitter.1 | 0.357, 0.461 | 0.0 | board-2-top 0.002, board-3-underside-rear 0.0081, board-3-underside-middle 0.0063, board-4-underside 0.004, board-5-underside 0.0087, board-6-underside 0.0064 | yes |
| lamp.lamp-4.emitter.1 | 0.324, 0.614 | 0.0 | board-1-top 0.0003, board-2-top 0.0004, board-5-underside 0.0012, board-6-underside 0.0031 | yes |
| lamp.lamp-5.emitter.1 | 0.385, 0.598 | 0.0 | board-1-top 0.0022, board-2-top 0.0012, board-3-underside-middle 0.0022, board-3-underside-front 0.0036, board-4-underside 0.0042, board-5-underside 0.0006, board-6-underside 0.0046, board-7-underside-front 0.0055 | yes |
| lamp.lamp-6.emitter.1 | 0.455, 0.592 | 0.0 | board-1-top 0.0013, board-2-top 0.0008, board-4-underside 0.001, board-5-underside 0.002, board-6-underside 0.0039, board-7-underside-front 0.001 | yes |
| lamp.lamp-7.emitter.1 | 0.523, 0.599 | 0.0 | board-1-top 0.0017, board-2-top 0.001, board-3-underside-middle 0.0048, board-3-underside-front 0.0024, board-5-underside 0.0031, board-6-underside 0.0047, board-7-underside-front 0.0043 | yes |
| lamp.lamp-8.emitter.1 | 0.586, 0.613 | 0.0 | board-1-top 0.001, board-2-top 0.0006, board-3-underside-middle 0.0067, board-3-underside-front 0.0018, board-4-underside 0.0028, board-5-underside 0.0061, board-6-underside 0.0041, board-7-underside-front 0.0058 | yes |
| lamp.lamp-9.emitter.1 | 0.353, 0.725 | 0.0 | board-1-top 0.0006, board-2-top 0.0005, board-3-underside-middle 0.0041, board-3-underside-front 0.0023, board-4-underside 0.0029, board-5-underside 0.0074, board-6-underside 0.0065 | yes |
| switch.drain.sensor.1 | 0.552, 0.947 | 0.0 | board-5-underside 0.0043, board-3-underside-front 0.0147 | no |
| switch.lane-rollover.34.sensor.1 | 0.831, 0.206 | 0.0 | board-3-lock-plate 0.0046 | yes |
| switch.lane-rollover.37.sensor.1 | 0.136, 0.714 | 0.0 | board-1-top 0.0009, board-2-top 0.0007, board-3-underside-middle 0.0135, board-3-underside-front 0.0036, board-4-underside 0.0047, board-5-underside 0.0035, board-6-underside 0.0028 | yes |
| switch.lane-rollover.39.sensor.1 | 0.775, 0.712 | 0.0 | board-1-top 0.0006, board-2-top 0.0015, board-3-underside-middle 0.0038, board-3-underside-front 0.0029, board-4-underside 0.0044, board-5-underside 0.0027, board-6-underside 0.0029 | yes |
| switch.lane-rollover.40.sensor.1 | 0.846, 0.711 | 0.0 | board-1-top 0.0011, board-2-top 0.0001, board-3-underside-middle 0.0015, board-3-underside-front 0.0037, board-4-underside 0.0004, board-5-underside 0.0039, board-6-underside 0.0036 | yes |
| switch.lane-rollover.59.sensor.1 | 0.064, 0.783 | 0.0 | board-1-top 0.0022, board-2-top 0.0017, board-3-underside-front 0.0041, board-4-underside 0.0026, board-5-underside 0.0061, board-6-underside 0.0076 | no |
| switch.lane-rollover.sensor.1 | 0.661, 0.174 | 0.0 | board-3-lock-plate 0.0025, board-4-lock-plate 0.0027 | yes |
| switch.left-slingshot.sensor.1 | 0.2, 0.678 | 0.0 | board-1-top 0.0009, board-2-top 0.0015 | yes |
| switch.left-slingshot.sensor.2 | 0.233, 0.73 | 0.0 | board-1-top 0.0009, board-2-top 0.0014 | yes |
| switch.right-slingshot.sensor.1 | 0.708, 0.678 | 0.0 | board-1-top 0.0008, board-2-top 0.0025 | yes |
| switch.right-slingshot.sensor.2 | 0.675, 0.729 | 0.0 | board-1-top 0.0021, board-2-top 0.0004 | yes |
| switch.rollover-lane-1.sensor.1 | 0.218, 0.113 | 0.0 | board-1-top 0.0006, board-2-top 0.0006, board-3-underside-rear 0.0, board-4-underside 0.0007 | yes |
| switch.rollover-lane-2.sensor.1 | 0.323, 0.123 | 0.0 | board-1-top 0.0008, board-2-top 0.001, board-3-underside-rear 0.0022, board-4-underside 0.0011 | yes |
| switch.rollover-lane-3.sensor.1 | 0.427, 0.114 | 0.0 | board-1-top 0.0014, board-2-top 0.0021, board-3-underside-rear 0.004, board-4-underside 0.0008 | yes |
| switch.saucer-popper.sensor.1 | 0.837, 0.357 | 0.0 | board-1-top 0.0017, board-2-top 0.0032 | no |
| switch.standup-target.30.sensor.1 | 0.487, 0.18 | 0.0 | board-1-top 0.0017, board-2-top 0.0012, board-4-underside 0.0065 | yes |
| switch.trough-1-ball-release.sensor.1 | 0.868, 0.852 | 0.0 | board-5-underside 0.0031 | yes |
| switch.trough-2.sensor.1 | 0.824, 0.861 | 0.0 | board-5-underside 0.0053 | yes |
| switch.wire-gate-lane.sensor.1 | 0.936, 0.876 | 0.0 | board-2-top 0.0024 | yes |

A position marked `no` lies outside the controls of the photographs that show it. Two photographs of different boards carry each:

- device.ball-popper-flasher.emitter.1: two boards agree within 0.0035; board-6-underside: 0 beyond its controls, largest leave-one-out error 0.0119; board-3-underside-middle: 0.0421 beyond its controls, 2 controls held out over 0.1635, worst error 0.0023.
- device.gate-open.effect.1: two boards agree within 0.0163; board-6-underside: 0.1031 beyond its controls, 10 controls held out over 0.2133, worst error 0.0105; board-4-underside: 0.162 beyond its controls, 14 controls held out over 0.3326, worst error 0.0141.
- device.gi-relay.emitter.23: two boards agree within 0.0018; board-1-top: 0.0064 beyond its controls, 2 controls held out over 0.1198, worst error 0.0017; board-4-underside: 0.0064 beyond its controls, 2 controls held out over 0.1198, worst error 0.0023.
- device.gi-relay.emitter.25: two boards agree within 0.0022; board-1-top: 0.0097 beyond its controls, 2 controls held out over 0.0462, worst error 0.0021; board-4-underside: 0.0097 beyond its controls, 2 controls held out over 0.0515, worst error 0.0026.
- device.jet-flasher.emitter.2: two boards agree within 0.0005; board-1-top: 0.0025 beyond its controls, 2 controls held out over 0.0526, worst error 0.0018; board-2-top: 0.0025 beyond its controls, 2 controls held out over 0.0526, worst error 0.0033.
- device.outhole-drain-kick.effect.1: two boards agree within 0.0043; board-6-underside: 0.0521 beyond its controls, 7 controls held out over 0.1715, worst error 0.0133; board-5-underside: 0.0521 beyond its controls, 7 controls held out over 0.1843, worst error 0.0147.
- device.popper-saucer-kick.effect.1: two boards agree within 0.0015; board-1-top: 0.0498 beyond its controls, 13 controls held out over 0.1061, worst error 0.004; board-2-top: 0.0498 beyond its controls, 13 controls held out over 0.1061, worst error 0.0048.
- lamp.lamp-27.emitter.1: two boards agree within 0.0012; board-1-top: 0.0321 beyond its controls, 8 controls held out over 0.1246, worst error 0.0014; board-2-top: 0.0321 beyond its controls, 8 controls held out over 0.1246, worst error 0.0034.
- switch.drain.sensor.1: two boards agree within 0.0043; board-6-underside: 0.0521 beyond its controls, 7 controls held out over 0.1715, worst error 0.0133; board-5-underside: 0.0521 beyond its controls, 7 controls held out over 0.1843, worst error 0.0147.
- switch.lane-rollover.59.sensor.1: two boards agree within 0.0055; board-2-top: 0.0474 beyond its controls, 6 controls held out over 0.1014, worst error 0.0047; board-5-underside: 0.0462 beyond its controls, 5 controls held out over 0.1014, worst error 0.006.
- switch.saucer-popper.sensor.1: two boards agree within 0.0015; board-1-top: 0.0498 beyond its controls, 13 controls held out over 0.1061, worst error 0.004; board-2-top: 0.0498 beyond its controls, 13 controls held out over 0.1061, worst error 0.0048.

Tried as checks and left out because they miss by more than 0.02: switch.lane-rollover.59.sensor.1 on board-7-underside-front (0.0582); lamp.lamp-13.emitter.1 on board-7-underside-front (0.0309). The front photograph of board-7 has few controls on its left side; where it serves there, it is read against a socket beside the part.

Lamps that stand at different places on different machines:

- device.ball-lock-flasher.emitter.1: board-3-lock-plate (0.723, 0.284), board-8-lock-plate (0.748, 0.28), board-9-lock-plate (0.765, 0.287); up to 0.043 apart.
- lamp.lamp-40.emitter.1: board-3-underside-rear (0.352, 0.415), board-4-underside (0.374, 0.417), board-5-underside (0.33, 0.401); up to 0.046 apart.
- lamp.lamp-40.emitter.2: board-3-underside-rear (0.312, 0.429), board-4-underside (0.318, 0.406), board-5-underside (0.312, 0.408); up to 0.024 apart.

## Parts above the board from cameras

Seed `tools/seeds/bally/transporter-the-rescue-1989-photo-cameras.json`, SHA-256 `15850363d42e5f02281b8514deadeaeafc209479b59f131c6046baaa238d5613`. Reads moved by the distance between the two readers' reads, at least one pixel, all at once in the worst directions, with every photograph's lens as short and as long as its own controls allow, with and without distortion, in every combination; mixed takes every mixture of the two readings instead. A part has to stay within 0.07, a dome on the back panel within 0.02 along the panel. The focal lengths tried, in lengths of each photograph's long side: `board-4-top` 0.5 to 1.11; `board-4-top-side` 0.873 to 0.931; `board-6-top` 0.5 to 1.48; `board-6-top-rear` 0.5 to 1.235; `board-8-top` 0.707 to 0.801; `board-8-top-rear` 0.71 to 0.777; `board-9-top` 1.109 to 1.204. A range ends where the residual of the controls has grown by 10 %, but for the short end of `board-4-top` and the short end of `board-6-top` and the short end of `board-6-top-rear`: there the controls allow every ordinary lens on that side and the range ends at 0.5 or 3.0.

| Part | Place | Height | Largest miss in pixels | Published off by | Read error in pixels | Worst move | Mixed reads | Worst move along the panel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| corner bulb | 0.847, 0.591 | 105 | 5.7 | 0.0 | 3.0 | 0.007 | 0.005 | - |
| dish bulb clip | 0.296, 0.328 | 245 | 5.0 | 0.0 | 1.0 | 0.015 | 0.015 | - |
| hatch front bulb | 0.77, 0.481 | 119 | 1.5 | 0.0 | 3.6 | 0.008 | 0.005 | - |
| hatch rear bulb | 0.771, 0.44 | 123 | 1.6 | 0.0 | 1.1 | 0.005 | 0.004 | - |
| left red dome | 0.215, 0.0 | 68 | 1.9 | 0.0 | 1.0 | 0.021 | 0.021 | 0.008 |
| left red dome on another machine | 0.22, 0.0 | 86 | 2.2 | check only | 7.0 | 0.018 | 0.014 | 0.018 |
| ramp cup base | 0.266, 0.412 | 208 | 4.5 | 0.0 | 1.0 | 0.015 | 0.014 | - |
| right red dome | 0.419, 0.0 | 90 | 1.2 | 0.0 | 1.4 | 0.022 | 0.016 | 0.002 |
| right red dome on two other machines | 0.42, 0.0 | 98 | 2.3 | check only | 4.1 | 0.047 | 0.042 | 0.012 |

Heights are in table units above the playfield. The bulb of the Turn 3 flasher sits in a clip that is screwed to the rim of the clear dish; its place and the cup under the ramp come from two photographs of one machine.

Placements that rest on the table and the factory drawing, without a photograph: switch.left-drop-target-1.sensor.1, switch.left-drop-target-2.sensor.1, switch.left-drop-target-3.sensor.1, switch.pop-bumper-1-top.sensor.1, switch.pop-bumper-2-middle.sensor.1, switch.pop-bumper-3-bottom.sensor.1, switch.ramp-lane-entry.sensor.1, switch.right-drop-target-1.sensor.1, switch.right-drop-target-2.sensor.1, switch.right-drop-target-3.sensor.1, switch.spinner.sensor.1, switch.standup-target.sensor.1.

Placed with another device of the same assembly: device.gi-relay.emitter.3 with switch.pop-bumper-3-bottom.sensor.1; device.gi-relay.emitter.4 with switch.pop-bumper-1-top.sensor.1; device.gi-relay.emitter.5 with switch.pop-bumper-2-middle.sensor.1; device.solenoid-17.effect.1 with switch.pop-bumper-1-top.sensor.1; device.solenoid-19.effect.1 with switch.pop-bumper-2-middle.sensor.1; device.solenoid-21.effect.1 with switch.pop-bumper-3-bottom.sensor.1; device.left-ball-lock.effect.1 with switch.lane-rollover.sensor.1; device.right-ball-lock.effect.1 with switch.lane-rollover.34.sensor.1.

## Open positions

- device.auto-fire-kickback.effect.1: the leader of its callout ends beside the slot of the outer lane, the drawing does not show the kicker there, and no photograph shows it; the position is the table's.
- device.ball-lock-flasher.emitter.1: the lamp hangs on a bent bracket, and the photographs of three machines show its bulb at different places.
- device.gi-relay.emitter.13: one photograph shows its bulb, from the side only; the position is the table's.
- device.top-left-flasher.emitter.2: two photographs of one machine and one photograph each of two others agree on it, but no second machine shows it on two photographs of its own.
- device.turn-1-flasher.emitter.1: the dome stands on the clear dish just outside the controls of the photographs that show it, and the end of its leader on the drawing is uncertain; the position is the table's.
- device.turn-2-flasher.emitter.1: the dome stands on the clear dish just outside the controls of the photographs that show it, and its number on the drawing has no leader; the position is the table's.
- lamp.lamp-13.emitter.2: only one photograph shows this socket free of its wires.
- lamp.lamp-28.emitter.1: the lamp stands behind the target under the board, and no two photographs show its bulb; the position is the table's.
- lamp.lamp-40.emitter.1: the lamp hangs on a bent bracket, and the photographs of three machines show its bulb at different places.
- lamp.lamp-40.emitter.2: the lamp hangs on a bent bracket, and the photographs of three machines show its bulb at different places.
- switch.transporter-loop.sensor.1: the switch sits on the raised path, one photograph shows it, and the leader of its callout is broken; the position is the table's.
- switch.trough-3.sensor.1: the photographs show the balls of the first two places of the trough only; the position is the table's.
