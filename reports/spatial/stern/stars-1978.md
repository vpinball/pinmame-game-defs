# Stars (Stern, 1978) spatial audit

Coverage: **author_ready**.

Placements: 104 validated. Cabinet, back-box, option-switch and unused devices carry controlled `not_applicable` records (31 cabinet_or_service, 32 dip_switch, 1 internal_nonvisual, 38 unused, 9 virtual).

The geometry source is the retained bord 1.0.2 table, SHA-256 `4a6362487f2628e5d1685e2f51a05fb21f003a12be4f7ff4a727c825bbb0f6a3`. Its extraction (vpxtool git:v0.33.3, 1043 files, 93035986 bytes) has manifest `c08f5083747f28b1c073840a7acae441d431e2e89482e5ef9db34434b6d2b08b`. A table object is rounded to six places; a position measured on the board picture to three.

## Photographs

The table's playfield picture is a flat picture of the whole board, so its pixels are table coordinates. Each photograph is fitted to it with a homography. No check may miss by more than 0.0125, and a fit leaves out every control within 0.02 of the position it checks. Controls must surround a position in one photograph that checks it, or photographs of two different boards must agree on it outside their controls. [Method and reads](../../../evidence/excerpts/stern.stars.1978/photo-register.md)

| Page | Source | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `board-picture` | `vpx-table.stars.bord-1.0.2` | the frame itself | - | - |
| `grey-underside` | `photo.stars.grey-underside` | 57 | 0.0042 | 0.0044 |
| `nos-top` | `photo.stars.nos-top` | 37 | 0.0043 | 0.0066 |
| `nos-underside` | `photo.stars.nos-underside` | 59 | 0.0056 | 0.007 |
| `second-wired-underside` | `photo.stars.second-wired-underside` | 30 | 0.0056 | 0.0062 |
| `wired-underside` | `photo.stars.wired-underside` | 30 | 0.0076 | 0.0094 |

The largest offset of any check is 0.0098.

These positions lie outside the controls of their photographs. The unused playfield and the stripped one agree on each:

- `gi.socket-10`: the two photographs differ by 0.002 (nos-top: 0.0038 beyond its controls, 2 controls held out over 0.0194, worst error 0.0032; grey-underside: 0.0038 beyond its controls, 2 controls held out over 0.0194, worst error 0.0023).
- `gi.socket-11`: the two photographs differ by 0.0005 (nos-top: 0.0123 beyond its controls, 2 controls held out over 0.1988, worst error 0.0054; grey-underside: 0.0125 beyond its controls, 2 controls held out over 0.1988, worst error 0.0032).
- `gi.socket-16`: the two photographs differ by 0.0021 (nos-top: 0.1688 beyond its controls, 15 controls held out over 0.3933, worst error 0.0081; grey-underside: 0.1677 beyond its controls, 20 controls held out over 0.3421, worst error 0.0046).
- `gi.socket-19`: the two photographs differ by 0.0023 (nos-underside: 0.1909 beyond its controls, 22 controls held out over 0.3874, worst error 0.0046; grey-underside: 0.1908 beyond its controls, 22 controls held out over 0.3874, worst error 0.0051).

## Factory drawings

30 of 40 checked placements lie within 0.07 of their own number on the manual's switch and solenoid drawings. The drawings do not confirm `output.left-drop-bank-reset.effect.1`, `output.outhole-kicker.effect.1`, `output.right-flipper.effect.1`, `output.thumper-bumper.effect.1`, `output.upper-right-drop-bank-reset.effect.1`, `switch.bonus-rollovers.sensor.1`, `switch.left-slingshot.sensor.2`, `switch.outhole.sensor.1`, `switch.right-slingshot.sensor.2`, `switch.right-spinner.sensor.1`; the photographs decide these.

These placements rest on their table objects and the switch drawing alone. The photographs carry the targets only as groups: the mean of a bank's targets lies on the bank's slot in the board.

| Placement | Offset under the control fit | Offset under the callout fit |
| --- | ---: | ---: |
| `switch.drop-target-1.sensor.1` | 0.0293 | 0.0204 |
| `switch.drop-target-2.sensor.1` | 0.0249 | 0.0193 |
| `switch.drop-target-3.sensor.1` | 0.024 | 0.02 |
| `switch.drop-target-4.sensor.1` | 0.0237 | 0.016 |
| `switch.drop-target-5.sensor.1` | 0.0232 | 0.018 |
| `switch.drop-target-6.sensor.1` | 0.0147 | 0.0152 |

## Holes of the board

Every hole of lamp-socket size and every slot on the board has its position or is explained:

- (0.23, 0.72): `arm.sling-left`.
- (0.696, 0.709): `arm.sling-right`.
- (0.458, 0.542): `button.rollover-front`.
- (0.449, 0.074): `button.rollover-rear`.
- (0.119, 0.565): `contact.rebound-1`.
- (0.797, 0.565): `contact.rebound-2`.
- (0.105, 0.447): `contact.rebound-3`.
- (0.812, 0.44): `contact.rebound-4`.
- (0.743, 0.317): `contact.rebound-5`.
- (0.382, 0.197): `contact.rebound-6`.
- (0.725, 0.192): `contact.rebound-7`.
- (0.249, 0.737): `contact.sling-left-front`.
- (0.22, 0.692): `contact.sling-left-rear`.
- (0.676, 0.734): `contact.sling-right-front`.
- (0.701, 0.69): `contact.sling-right-rear`.
- (0.214, 0.198): `contact.spinner-left`.
- (0.745, 0.366): `contact.spinner-right`.
- (0.718, 0.676): `gi.socket-01`.
- (0.201, 0.676): `gi.socket-02`.
- (0.239, 0.755): `gi.socket-03`.
- (0.69, 0.751): `gi.socket-04`.
- (0.822, 0.584): `gi.socket-05`.
- (0.084, 0.583): `gi.socket-06`.
- (0.06, 0.521): `gi.socket-07`.
- (0.861, 0.521): `gi.socket-08`.
- (0.847, 0.433): `gi.socket-09`.
- (0.057, 0.441): `gi.socket-10`.
- (0.064, 0.236): `gi.socket-11`.
- (0.339, 0.224): `gi.socket-12`.
- (0.79, 0.221): `gi.socket-13`.
- (0.281, 0.17): `gi.socket-14`.
- (0.774, 0.14): `gi.socket-15`.
- (0.089, 0.044): `gi.socket-16`.
- (0.928, 0.029): `gi.socket-19`.
- (0.088, 0.317): `gi.socket-20`.
- (0.534, 0.984): the hole at the front edge; empty.
- (0.199, 0.956): a hole under the apron, beside the large one; empty on one wired machine, absent on two boards.
- (0.13, 0.934): a large hole under the apron; empty on both wired machines.
- (0.72, 0.97): an oval hole under the apron; empty.
- (0.781, 0.955): the hole through which the wires of the shooter-lane side pass below the board.
- (0.466, 0.886): the rubber post between the flippers.
- (0.555, 0.17): `opening.bumper`.
- (0.536, 0.946): `opening.out-hole`.
- (0.275, 0.837): `shaft.flipper-left`.
- (0.654, 0.836): `shaft.flipper-right`.

## Projections

- `switch.left-spinner`, `switch.right-spinner`: The hole beside the spinner through which the leaf switch below the board reaches its wire.
- `switch.ten-point-rebounds`, `switch.left-slingshot`, `switch.right-slingshot`: The holes of the leaf contacts.
- `switch.slam-contacts`: The bracket of the weighted switch below the board.
- `output.left-slingshot`, `output.right-slingshot`: The slot of the kicker arm.
- `switch.outhole`, `output.outhole-kicker`: The centre of the opening under the apron in which the drained ball rests and through which the kicker's arm strikes.
- `output.left-drop-bank-reset`, `output.upper-right-drop-bank-reset`: The centre of the bank's slot, where the reset bar lifts the targets.
- `switch.thumper-bumper`, `output.thumper-bumper`: The centre of the bumper.
- `output.left-flipper`, `output.right-flipper`, `switch.left-flipper-eos`, `switch.right-flipper-eos`: The holes of the flipper shafts.
- `gi.general-illumination`: The bulb in the bumper cap is placed at the bumper's centre.

## Table objects left out

- sw1 and sw17: the turning targets, not the leaf switches below the board.
- sw25: one wall for seven contacts.
- leftslingshot, rightslingshot: one wall per slingshot, where the machine has two contacts and a kicker arm.
- DRAIN: the table's ball-collection kicker beside the out-hole opening.
- tsw20 to tsw24: the faces of the star targets; the placements are their slots.
- L8, L8a, L8b, L8c: glows around the two rollover buttons; the placements are the buttons.
- all objects of the two older tables, whose geometry the photographs do not check, among them GI_33 and GI_35, bulbs where no board has a hole.
