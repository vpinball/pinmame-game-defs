# Seawitch (Stern, 1980) spatial audit

Coverage: **author_ready**.

Placements: 131 validated. Cabinet, back-box, option-switch, internal and unused devices carry controlled `not_applicable` records (20 cabinet_or_service, 32 dip_switch, 1 internal_nonvisual, 19 unused, 3 virtual).

The geometry source is the retained `Seawitch (Stern 1980)2.0.0.vpx`, SHA-256 `cb91d8d726d8a451ba6f158e49e459812e8dca888b896e72dca69168d616e434`, playfield 956 x 1979 units, embedded script SHA-256 `a3483e9c4e00c68add7135cd0f3a0dbe216a418d17b9c4f02177da27f1239031`. Its extraction (vpxtool git:v0.33.3, 853 files, 29758977 bytes) has manifest `100d0867cede09c9f0de22de094c548585ad66c571402b8574f6f6fcb79af961`. A table object is rounded to six places; a position measured on the board picture to three.

## Photographs

The table's playfield picture is a flat picture of the whole board, so its pixels are table coordinates. Each photograph is fitted to it with a homography. No check may miss by more than 0.0125, and a fit leaves out every control within 0.02 of the position it checks. Controls must surround a position in one photograph that checks it, or photographs of two different boards must agree on it outside their controls. [Method and reads](../../../evidence/excerpts/stern.seawitch.1980/photo-register.md)

| Page | Source | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `board-picture` | `vpx-table.seawitch.archive-2-0-0` | the frame itself | - | - |
| `original-top` | `photo.seawitch.original-top` | 114 | 0.008 | 0.0085 |
| `stripped-underside` | `photo.seawitch.stripped-underside` | 98 | 0.0088 | 0.0096 |
| `wired-underside` | `photo.seawitch.52422` | 65 | 0.0105 | 0.0119 |

The largest offset of any check is 0.0109.

These positions lie outside the controls of their photographs. Two different boards agree on each:

- `gi.socket-01`: the two photographs differ by 0.0041 (original-top: 0.0924 beyond its controls, 18 controls held out over 0.186, worst error 0.0124; wired-underside: 0.0901 beyond its controls, 12 controls held out over 0.186, worst error 0.0105).
- `gi.socket-12`: the two photographs differ by 0.0024 (original-top: 0.0032 beyond its controls, 2 controls held out over 0.0901, worst error 0.0042; wired-underside: 0.0008 beyond its controls, 2 controls held out over 0.0901, worst error 0.0016).
- `gi.socket-14`: the two photographs differ by 0.0025 (original-top: 0.0088 beyond its controls, 2 controls held out over 0.0207, worst error 0.0048; wired-underside: 0.007 beyond its controls, 2 controls held out over 0.0229, worst error 0.0023).
- `insert.special-left`: the two photographs differ by 0.0086 (original-top: 0.0147 beyond its controls, 2 controls held out over 0.1773, worst error 0.0057; wired-underside: 0.0147 beyond its controls, 2 controls held out over 0.1773, worst error 0.0073).
- `insert.special-right`: the two photographs differ by 0.0025 (original-top: 0.0238 beyond its controls, 2 controls held out over 0.0574, worst error 0.0077; wired-underside: 0.0214 beyond its controls, 2 controls held out over 0.0578, worst error 0.0117).

## Factory drawings

37 of 41 checked placements lie within 0.07 of their own number on the manual's switch and solenoid drawings. The drawings do not confirm `coil.center-bank-target-reset.effect.1`, `coil.left-bank-target-reset.effect.1`, `switch.left-slingshot.sensor.1`, `switch.out-hole.sensor.1`; the photographs decide these.

The eleven drop targets rest on their table objects and this check. The photographs carry each bank as a whole: the mean of its targets lies on the slot in the board.

| Drop target | Offset under the control fit | Offset under the callout fit |
| --- | ---: | ---: |
| `switch.center-bank-target-1.sensor.1` | 0.0216 | 0.0225 |
| `switch.center-bank-target-2.sensor.1` | 0.0154 | 0.0133 |
| `switch.center-bank-target-3.sensor.1` | 0.0141 | 0.0096 |
| `switch.center-bank-target-4.sensor.1` | 0.0185 | 0.0104 |
| `switch.left-bank-target-1.sensor.1` | 0.0354 | 0.0284 |
| `switch.left-bank-target-2.sensor.1` | 0.0392 | 0.0312 |
| `switch.left-bank-target-3.sensor.1` | 0.0364 | 0.026 |
| `switch.top-right-bank-target-1.sensor.1` | 0.0299 | 0.0103 |
| `switch.top-right-bank-target-2.sensor.1` | 0.0294 | 0.0143 |
| `switch.top-right-bank-target-3.sensor.1` | 0.0298 | 0.0157 |
| `switch.top-right-bank-target-4.sensor.1` | 0.0309 | 0.0186 |

## General illumination

The register's `gi.socket-*` positions are the bulbs of the playfield string in drilled holes, in the order of the device's placements. Every hole of lamp-socket size on the board has its part:

- (0.767, 0.408): `contact.spinner`.
- (0.08, 0.037): `gi.socket-01`.
- (0.25, 0.036): `gi.socket-02`.
- (0.642, 0.026): `gi.socket-03`.
- (0.784, 0.061): `gi.socket-04`.
- (0.898, 0.072): `gi.socket-05`.
- (0.14, 0.104): `gi.socket-06`.
- (0.374, 0.098): `gi.socket-07`.
- (0.588, 0.098): `gi.socket-08`.
- (0.736, 0.112): `gi.socket-09`.
- (0.923, 0.135): `gi.socket-10`.
- (0.848, 0.172): `gi.socket-11`.
- (0.062, 0.179): `gi.socket-12`.
- (0.165, 0.252): `gi.socket-13`.
- (0.045, 0.292): `gi.socket-14`.
- (0.838, 0.293): `gi.socket-15`.
- (0.046, 0.368): `gi.socket-16`.
- (0.526, 0.37): `gi.socket-17`.
- (0.075, 0.452): `gi.socket-18`.
- (0.824, 0.485): `gi.socket-19`.
- (0.061, 0.499): `gi.socket-20`.
- (0.068, 0.55): `gi.socket-21`.
- (0.117, 0.585): `gi.socket-22`.
- (0.84, 0.593): `gi.socket-23`.
- (0.194, 0.67): `gi.socket-24`.
- (0.241, 0.75): `gi.socket-25`.
- (0.72, 0.671): `gi.socket-26`.
- (0.678, 0.749): `gi.socket-27`.
- (0.276, 0.833): `shaft.left-lower`.
- (0.139, 0.402): `shaft.left-upper`.
- (0.632, 0.836): `shaft.right-lower`.
- (0.784, 0.528): `shaft.right-upper`.
- (0.93, 0.026): large opening in the rear right corner; no lamp at it on either underside.
- (0.117, 0.934): large opening under the apron at the left.
- (0.527, 0.993): hole under the apron, empty on the wired underside.
- (0.788, 0.963): hole under the apron with a yellow and a black wire through it, for the apron's own lights.

## Lamps the table binds differently

- Lamp 8: the table drives the light at this insert from lamp 56.
- Lamp 24: the table drives the light at this insert from lamp 40.
- Lamp 40: the table drives the light at this insert from lamp 24.
- Lamp 56: the table drives the light at this insert from lamp 8.

## Projections

- `switch.spinning-target`: The hole beside the spinner through which the leaf switch below the board reaches the target's wire.
- `switch.out-hole`, `coil.out-hole-kicker`: The centre of the opening under the apron that the kicker arm and the switch wire share.
- `coil.center-bank-target-reset`, `coil.left-bank-target-reset`, `coil.top-right-bank-target-reset`: The centre of the bank's slot, where the reset bar lifts the targets.
- `coil.left-slingshot`, `coil.right-slingshot`: The slot of the kicker arm.
- `coil.left-flippers`, `coil.right-flippers`, `switch.left-flipper-winding-bypass-contacts`, `switch.right-flipper-winding-bypass-contacts`: The holes of the flipper shafts (1 lower, 2 upper).
- `gi.general-illumination`: Bulbs in the bumper caps are placed at the bumper centres, and the bulb at the runway star button at the button's opening.
- `lamp.blue-roll-over-switch-lite-top`: The bulb hangs at the edge of the top star button's opening and is placed at the opening.

## Table objects left out

- Drain: the table's ball-collection kicker, on the left end of the out-hole opening.
- ballrelease: the shooter-lane kicker the script serves the ball from, a virtual destination rather than the out-hole kicker.
- LeftSlingShot, RightSlingShot: one wall per slingshot, where the machine has two contacts and a kicker arm.
- sw5: the turning target, not the leaf switch below the board.
- SLS, SLS2: triggers of the passive runway gate, which has no controller binding.
- the members of the GI collection: render and glow helpers; the bulbs of the real string come from photographs.
