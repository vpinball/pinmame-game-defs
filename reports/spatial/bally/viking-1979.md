# Viking (Bally 1980) spatial audit

Coverage is **author ready**. Promoted: a photograph measures or confirms every placement inside its controls, and no used playfield device is unplaced.

The definition holds 132 validated placements and 77 controlled not-applicable records.

## Frame and method

The frame is the retained table: 952 × 1974 units, SHA-256 `1de5219df34c1369b6b91793bb65842c4d58c7f11ae80db673bc5eb617f5c961`, extraction manifest `63285340019b82e23ae07da102e3242ec70041fc155157563fc752d9c1541433` over 554 files. Table objects: x=raw_x/952, y=raw_y/1974, rounded to six decimal places. Register positions: photographs fitted by homography to the table's playfield picture, rounded to three decimal places. 0 is left/rear, 1 is right/apron.
[Pictures, reads and fits](../../../evidence/excerpts/bally.viking.1979/photo-register.md)

| Picture | Source | Controls | Largest residual | Largest leave-one-out miss |
| --- | --- | ---: | ---: | ---: |
| assembled | `photo.viking.assembled` | 74 | 0.0044 | 0.0047 |
| bare-board | `photo.ipdb.14415` | 137 | 0.0105 | 0.0121 |
| underside | `photo.viking.underside` | 65 | 0.0074 | 0.0076 |

The table objects used lie at most 0.0117 from the measured parts. Every check stays within 0.0125.

## General illumination

29 bulbs: 24 in the panel or on brackets below it, 4 in the thumper bumpers and 1 at the star rollover button. [Count and wiring](../../../evidence/excerpts/bally.viking.1979/general-illumination.md)

## Projection disclosures

- Output 1 lifts the four-target inline bank from below; it is placed on the mean of targets B and C, the middle of the bank.
- Output 2 lifts the right bank and is placed on the bank's middle target. Outputs 3, 4 and 5 each pull one target down and are placed on that target.
- Outputs 8 and 9 are the two kickers of the upper-left saucer and share its centre with switch 32. Output 17 shares the top saucer's centre with switch 24.
- The four thumper-bumper switches, coils and bulbs stand on their bumper's centre. The flipper coils are placed on the flipper pivots.
- A feature lamp is placed on the centre of its insert, and lamp 59 on its hole under the apron.
- The star rollover button's bulb lies beside the button's hole and shines into it; its emitter is placed on the button.
- Table objects kept their own coordinates where the photographs confirm them. The outhole, the spinner wire, the slingshot contacts and arms, the rebound switch and the general-illumination bulbs in the panel are measured on the pictures, because the table lacks or misplaces them.
- The extraction inventory records every unsupported or out-of-range raw object separately. No placement uses a primitive origin, an animation flasher or an off-table coordinate.
