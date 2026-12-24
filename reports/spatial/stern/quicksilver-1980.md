# Quicksilver (Stern, 1980) spatial audit

Coverage: **author_ready**.

Placements: 129 validated. Cabinet, back-box, option-switch, internal and unused devices carry controlled `not_applicable` records (20 cabinet_or_service, 32 dip_switch, 1 internal_nonvisual, 15 unused).

The geometry source is the retained `Quicksilver (Stern 1980) VPW 1.0.vpx`, SHA-256 `a81901b68745a1132c7fdb6fb3609a665a45b89b7bedb32348517c1a514c2b64`, playfield bounds `left=0 top=0 right=952.941 bottom=1976.471`. Its embedded script, SHA-256 `44338d1e352558783d78c33ea1d575d4792fb843a1248e5427ecbe9eb9d0648a`, gives the runtime addresses. A table object is rounded to six places; a position measured on the board picture or a photograph to three.

## Photographs

The table's playfield picture shows a bare board and was laid flat through the playfield mesh, so its pixels are table coordinates. Each photograph is fitted to it with a homography. No check may miss by more than 0.0125, and a fit leaves out every control within 0.02 of the position it checks. Controls must surround a position where it is measured and in one photograph that checks it, or two photographs of different boards must agree on it outside their controls. [Method and reads](../../../evidence/excerpts/stern.quicksilver.1980/photo-register.md)

| Page | Source | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `board-render` | `vpx-table.quicksilver-vpw-1-0` | the frame itself | - | - |
| `kit-underside` | `photo.quicksilver.scratch-build-underside` | 40 | 0.0036 | 0.0044 |
| `kruzman-underside` | `photo.quicksilver.playfield-swap-underside` | 51 | 0.0033 | 0.0046 |
| `original-top` | `photo.quicksilver.original-playfield-top` | 62 | 0.0046 | 0.0048 |

The largest offset of any check is 0.0112.

These positions lie outside the controls of their photographs. Two different boards agree on each:

- `gi.left-side-rear`: the two photographs differ by 0.0029 (original-top: 0.0208 beyond its controls, 2 controls held out over 0.0665, worst error 0.0025; kit-underside: 0.0186 beyond its controls, 2 controls held out over 0.0665, worst error 0.0022).
- `gi.rear-left-corner-outer`: the two photographs differ by 0.0001 (original-top: 0.0673 beyond its controls, 5 controls held out over 0.1404, worst error 0.0027; kit-underside: 0.0673 beyond its controls, 4 controls held out over 0.1523, worst error 0.0025).
- `gi.right-bank-front`: the two photographs differ by 0.0054 (original-top: 0.001 beyond its controls, 2 controls held out over 0.0694, worst error 0.0028; kit-underside: 0.0086 beyond its controls, 2 controls held out over 0.0739, worst error 0.0014).
- `lamp.9`: the two photographs differ by 0.0044 (original-top: 0 beyond its controls, largest leave-one-out error 0.0048; kit-underside: 0.0074 beyond its controls, 2 controls held out over 0.0441, worst error 0.0045).

## Factory drawings

46 of 48 checked placements lie within 0.07 of their own number on the manual's switch and solenoid drawings. The drawings do not confirm `device.right-flipper.effect`, `switch.kick-out-hole.sensor`; the photographs decide these.

## General illumination

| Playfield bulb | x | y |
| --- | ---: | ---: |
| `gi.left-arch-rear` | 0.087391 | 0.099726 |
| `gi.left-side-front` | 0.056712 | 0.594152 |
| `gi.left-side-middle` | 0.056583 | 0.537603 |
| `gi.left-side-rear` | 0.042089 | 0.394516 |
| `gi.left-slingshot-front` | 0.227883 | 0.753925 |
| `gi.left-slingshot-rear` | 0.189066 | 0.699675 |
| `gi.left-targets-front` | 0.161192 | 0.320097 |
| `gi.left-targets-middle` | 0.129546 | 0.216892 |
| `gi.left-targets-rear` | 0.163265 | 0.155461 |
| `gi.rear-left-corner-inner` | 0.198364 | 0.032694 |
| `gi.rear-left-corner-outer` | 0.071232 | 0.031794 |
| `gi.rear-right-corner-inner` | 0.858442 | 0.051269 |
| `gi.rear-right-corner-outer` | 0.906104 | 0.099691 |
| `gi.right-arch` | 0.862278 | 0.164803 |
| `gi.right-bank-front` | 0.885369 | 0.40631 |
| `gi.right-bank-rear` | 0.88537 | 0.366083 |
| `gi.right-side-front` | 0.852377 | 0.590487 |
| `gi.right-side-middle` | 0.868464 | 0.4936 |
| `gi.right-slingshot-front` | 0.677462 | 0.75274 |
| `gi.right-slingshot-rear` | 0.716169 | 0.678267 |
| `gi.top-right-plastic` | 0.736334 | 0.112516 |
| `gi.left-bumper` | 0.334917 | 0.245246 |
| `gi.lower-bumper` | 0.503821 | 0.36827 |
| `gi.right-bumper` | 0.562752 | 0.250641 |
| `gi.rear-star-roll-over` | 0.646085 | 0.04131 |
| `gi.right-star-roll-over` | 0.729511 | 0.143954 |

Every hole of lamp-socket or switch size on the board has its part:

- (0.071, 0.031): `gi.rear-left-corner-outer`.
- (0.198, 0.032): `gi.rear-left-corner-inner`.
- (0.087, 0.099): `gi.left-arch-rear`.
- (0.163, 0.156): `gi.left-targets-rear`.
- (0.129, 0.217): `gi.left-targets-middle`.
- (0.161, 0.32): `gi.left-targets-front`.
- (0.669, 0.095): `contact.ten-point-top`.
- (0.737, 0.112): `gi.top-right-plastic`.
- (0.858, 0.051): `gi.rear-right-corner-inner`.
- (0.907, 0.099): `gi.rear-right-corner-outer`.
- (0.864, 0.164): `gi.right-arch`.
- (0.759, 0.309): hole of the right spinner's leaf switch.
- (0.885, 0.365): `gi.right-bank-rear`.
- (0.885, 0.406): `gi.right-bank-front`.
- (0.868, 0.493): `gi.right-side-middle`.
- (0.827, 0.567): `contact.ten-point-lower-right`.
- (0.852, 0.591): `gi.right-side-front`.
- (0.042, 0.395): `gi.left-side-rear`.
- (0.103, 0.4): hole of the left spinner's leaf switch.
- (0.079, 0.515): `contact.ten-point-left`.
- (0.057, 0.538): `gi.left-side-middle`.
- (0.057, 0.594): `gi.left-side-front`.
- (0.411, 0.45): `contact.ten-point-center-rear`.
- (0.463, 0.507): `contact.ten-point-center-front`.
- (0.219, 0.689): `contact.left-slingshot-rear`.
- (0.248, 0.734): `contact.left-slingshot-front`.
- (0.689, 0.687): `contact.right-slingshot-rear`.
- (0.657, 0.732): `contact.right-slingshot-front`.
- (0.189, 0.7): `gi.left-slingshot-rear`.
- (0.229, 0.754): `gi.left-slingshot-front`.
- (0.716, 0.678): `gi.right-slingshot-rear`.
- (0.678, 0.753): `gi.right-slingshot-front`.
- (0.216, 0.13): `lamp.58`.
- (0.321, 0.131): `lamp.42`.
- (0.427, 0.13): `lamp.26`.
- (0.532, 0.13): `lamp.10`.
- (0.638, 0.13): `lamp.57`.

## Projections

- `device.left-slingshot`: The coil under the playfield is placed at the slot its arm works through.
- `device.right-slingshot`: The coil under the playfield is placed at the slot its arm works through.
- `device.center-bank-reset`: Projected onto the center four-target drop bank it resets (the mean of the retained table's own target walls sw21-sw24); the reset coil sits under the bank and has no object of its own.
- `device.right-bank-reset`: Projected onto the right three-target drop bank it resets (the mean of the retained table's own target walls sw30-sw32).
- `switch.left-flipper-end-of-stroke`, `switch.right-flipper-end-of-stroke`: Contact of the flipper assembly, placed at the flipper pivot.
- `device.left-flipper`, `device.right-flipper`: Flipper coil, placed at the pivot of the flipper it drives.
- `switch.left-slingshot`, `switch.right-slingshot`: Two parallel contacts on one address, one placement per contact at the hole its blade comes through.
- `switch.ten-point-bounce`: Five parallel contacts on one address, one placement per contact at the hole its blade comes through.
- `lamp.shoot-again`: One SCR drives a playfield insert and a back-box lamp; only the playfield bulb is placed.
- `gi.playfield`: Bulbs in the bumper bodies are placed at the bumper centres and bulbs below the star roll-over buttons at the buttons.

## Table objects left out

- gi_Saucer, a light beside the kick-out hole. One scratch build has a socket there; no original playfield seen has it.
- gi-bg and the go, hstd, ma, tilt and sa Light objects: back-box lamps with a controlled cabinet_or_service record.
- cr_<n><letter> and mb_<n><letter> and p<n>_<n><letter> Light objects, the retained table's bake and multi-ball render helpers rather than emitters.
- sw21a-sw24a, sw30a-sw32a, sw4hit, sw5hit and similar helper walls and triggers beside the objects that carry the switches.
