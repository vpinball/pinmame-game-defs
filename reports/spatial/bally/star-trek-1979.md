# Star Trek (Bally 1979) spatial audit

Coverage is **author ready**. Promoted: a photograph measures or confirms every placement inside its controls, except 12 that photographs of two boards extrapolate, and no used playfield device is unplaced.

The definition holds 120 validated placements and 90 controlled not-applicable records.

## Frame and method

The frame is the retained table: 952 × 1977 units, SHA-256 `b47d2fe5620581c36182a352b28229c5084db8b8a12c80daa23f7b72f9ba1753`, extraction manifest `1ba9d4671fb95926ca5cdc9c414758cd4c0437a593f63577ba8e4f5d570d4e95` over 840 files. Table objects: x=raw_x/952, y=raw_y/1977, rounded to six decimal places. Register positions: photographs fitted by homography to the table's playfield picture, rounded to three decimal places. 0 is left/rear, 1 is right/apron.
[Pictures, reads and fits](../../../evidence/excerpts/bally.star-trek.1979/photo-register.md)

| Picture | Source | Controls | Largest residual | Largest leave-one-out miss |
| --- | --- | ---: | ---: | ---: |
| assembled-top | `photo.star-trek.assembled-top` | 41 | 0.0042 | 0.0043 |
| bare-board-face | `photo.star-trek.bare-board-face` | 91 | 0.0052 | 0.0055 |
| bare-board-reverse | `photo.star-trek.bare-board-reverse` | 95 | 0.0051 | 0.0053 |
| bare-reproduction-board | `photo.star-trek.bare-reproduction-board` | 65 | 0.0036 | 0.004 |
| stripped-board | `photo.star-trek.stripped-board` | 96 | 0.0046 | 0.0048 |
| stripped-machine | `photo.star-trek.stripped-machine` | 35 | 0.0045 | 0.0053 |
| two-bare-boards | `photo.star-trek.two-bare-boards` | 59 | 0.005 | 0.0053 |
| wired-underside-a | `photo.star-trek.wired-underside-a` | 34 | 0.0042 | 0.0056 |
| wired-underside-b | `photo.star-trek.wired-underside-b` | 37 | 0.005 | 0.0056 |

The table objects used lie at most 0.012 from the measured parts. Every check stays within 0.0125.

These placements lie outside the controls of their photographs. The photographs of two boards agree on each:

- `switch.collect-bonus-lane.sensor-1`: 0.0037 apart; bare-board-reverse: 0.0136 beyond its controls, 2 controls held out over 0.0803, worst error 0.0027; bare-reproduction-board: 0.0426 beyond its controls, 2 controls held out over 0.1533, worst error 0.0028.
- `switch.tilt.sensor-1`: 0.0057 apart; wired-underside-a: 0.0774 beyond its controls, 8 controls held out over 0.2279, worst error 0.0081; wired-underside-b: 0.0747 beyond its controls, 6 controls held out over 0.188, worst error 0.0055.
- `switch.outhole.sensor-1`: 0.0039 apart; stripped-board: 0.0405 beyond its controls, 7 controls held out over 0.0823, worst error 0.0036; bare-board-face: 0.0441 beyond its controls, 6 controls held out over 0.1312, worst error 0.0054.
- `lamp.left-middle-outside-lane.emitter-1`: 0.0046 apart; bare-board-reverse: 0.0112 beyond its controls, 4 controls held out over 0.0741, worst error 0.004; stripped-board: 0.0074 beyond its controls, 4 controls held out over 0.1303, worst error 0.0033.
- `lamp.credit-indicator.emitter-1`: 0.0022 apart; bare-board-face: 0.0447 beyond its controls, 2 controls held out over 0.0939, worst error 0.0053; stripped-board: 0.0447 beyond its controls, 8 controls held out over 0.1097, worst error 0.0039.
- `device.outhole-kicker.effect-1`: 0.0039 apart; stripped-board: 0.0405 beyond its controls, 7 controls held out over 0.0823, worst error 0.0036; bare-board-face: 0.0441 beyond its controls, 6 controls held out over 0.1312, worst error 0.0054.
- `gi.general-illumination.emitter-1`: 0.0023 apart; bare-board-face: 0.0766 beyond its controls, 14 controls held out over 0.1628, worst error 0.0028; wired-underside-b: 0.0787 beyond its controls, 5 controls held out over 0.1936, worst error 0.0055.
- `gi.general-illumination.emitter-2`: 0.0026 apart; stripped-board: 0.0295 beyond its controls, 2 controls held out over 0.106, worst error 0.0035; bare-board-face: 0.0309 beyond its controls, 2 controls held out over 0.0741, worst error 0.0038.
- `gi.general-illumination.emitter-5`: 0.0018 apart; stripped-board: 0.0506 beyond its controls, 7 controls held out over 0.1066, worst error 0.0051; bare-board-face: 0.0523 beyond its controls, 9 controls held out over 0.1303, worst error 0.0055.
- `gi.general-illumination.emitter-6`: 0.0013 apart; stripped-board: 0.0754 beyond its controls, 11 controls held out over 0.1634, worst error 0.0053; wired-underside-a: 0.1568 beyond its controls, 11 controls held out over 0.3375, worst error 0.007.
- `gi.general-illumination.emitter-16`: 0.0006 apart; bare-board-face: 0.0014 beyond its controls, 2 controls held out over 0.013, worst error 0.0017; bare-reproduction-board: 0.0016 beyond its controls, 2 controls held out over 0.0114, worst error 0.0035.
- `gi.general-illumination.emitter-23`: 0.0058 apart; wired-underside-a: 0 beyond its controls, largest leave-one-out error 0.0056; wired-underside-b: 0.001 beyond its controls, 2 controls held out over 0.0744, worst error 0.005.

## General illumination

26 bulbs: 20 sockets at holes of the panel, one in the slot of the top left target, one beside each of the two star buttons and one in each thumper bumper. [Count and wiring](../../../evidence/excerpts/bally.star-trek.1979/general-illumination.md)

## Projection disclosures

- Coil 14 hangs hidden under the drop targets. It is placed on the middle of the bank's opening, the part it lifts.
- Coil 7 is placed on the outhole and coil 8 on the saucer, which are also the places of the switches 8 and 32. The slingshot coils are placed on the openings of their kicking arms.
- The thumper-bumper switches, coils and bulbs stand on their bumper's centre. The flipper coils are placed on the flipper pivots.
- A feature lamp is placed on the centre of its insert, and lamp 59 on its hole under the apron.
- The bulbs of the two star buttons are placed on their sockets beside the buttons.
- The panel tilt is placed on its bracket under the wood. The table does not model it.
- Table objects kept their own coordinates where the photographs confirm them. The rebound and slingshot contacts, the top left target, the outhole, the slingshot and bank openings, lamp 59, the tilt, the two bulbs at the rear rail and those beside the buttons are placed where they were measured.
