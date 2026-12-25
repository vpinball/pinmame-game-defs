# Catacomb (Stern, 1981) spatial audit

Coverage: **author_ready**.

Placements: 131 validated. Cabinet, back-box, option-switch and unused devices carry controlled `not_applicable` records (23 cabinet_or_service, 32 dip_switch, 1 internal_nonvisual, 5 unused, 5 virtual).

The geometry source is the retained `Catacomb (Stern 1981) v2.0.1.vpx`, SHA-256 `aa4566613123d8e511228497715d8c0bec0e68cc2ebc5fd2fb584e9c36a4628c`. Its extraction (vpxtool git:v0.33.3, 2738 files, 216402447 bytes) has manifest `e173f51a4b8c1dc3ea328b41dc6ad732307cf2ae5c13e0f2b98616b0cebc77a7`. A table object is rounded to six places; a position measured on the board picture to three.

## Photographs

The table's playfield picture is a flat picture of the whole board, so its pixels are table coordinates. Each photograph is fitted to it with a homography. No check may miss by more than 0.0125, and a fit leaves out every control within 0.02 of the position it checks. Controls must surround a position in one photograph that checks it, or photographs of two different boards must agree on it outside their controls. [Method and reads](../../../evidence/excerpts/stern.catacomb.1981/photo-register.md)

| Page | Source | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `bare-top` | `photo.catacomb.bare-top` | 116 | 0.008 | 0.009 |
| `bare-underside` | `photo.catacomb.bare-underside` | 120 | 0.0074 | 0.0079 |
| `board-picture` | `table.catacomb` | the frame itself | - | - |
| `second-wired-underside-front` | `photo.catacomb.second-underside-front` | 27 | 0.0072 | 0.0077 |
| `second-wired-underside-rear` | `photo.catacomb.second-underside-rear` | 19 | 0.0079 | 0.0089 |
| `wired-underside` | `photo.catacomb.wired-underside` | 16 | 0.0037 | 0.0055 |

The largest offset of any check is 0.0104. The bare underside is a reproduction playfield; the other photographs show originals.

These positions lie outside the controls of their photographs. Two different boards agree on each:

- `gi.socket-032`: the two photographs differ by 0.0038 (bare-underside: 0.0071 beyond its controls, 2 controls held out over 0.0368, worst error 0.0061; bare-top: 0.0062 beyond its controls, 2 controls held out over 0.0368, worst error 0.0022).
- `lane.18`: the two photographs differ by 0.0006 (bare-underside: 0.0168 beyond its controls, 2 controls held out over 0.0521, worst error 0.0079; bare-top: 0.0165 beyond its controls, 2 controls held out over 0.0521, worst error 0.009).

## Factory drawings

33 of 35 checked placements lie within 0.07 of their own number on the manual's switch and solenoid drawings. The drawings do not confirm `device.outhole-reflex.effect.drain`, `switch.matrix-04.sensor.sw4`; the photographs decide these.

These placements rest on their table objects and one factory drawing each. The photographs carry the parts only as groups: the mean of a bank's targets lies on the bank's slot in the board, and the middle runway position on the runway's opening.

| Placement | Offset under the control fit | Offset under the callout fit |
| --- | ---: | ---: |
| `device.outhole-turnstyle.effect.ballrelease` | 0.036 | 0.0574 |
| `switch.matrix-14.sensor.sw14` | 0.0323 | 0.0275 |
| `switch.matrix-15.sensor.sw15` | 0.0219 | 0.0146 |
| `switch.matrix-16.sensor.sw16` | 0.0203 | 0.0186 |
| `switch.matrix-22.sensor.sw22` | 0.0302 | 0.0263 |
| `switch.matrix-23.sensor.sw23` | 0.0201 | 0.0176 |
| `switch.matrix-24.sensor.sw24` | 0.0059 | 0.0034 |
| `switch.matrix-30.sensor.sw30` | 0.0076 | 0.0207 |
| `switch.matrix-31.sensor.sw31` | 0.0147 | 0.0018 |
| `switch.matrix-32.sensor.sw32` | 0.0309 | 0.0189 |
| `switch.matrix-33.sensor.ballrelease` | 0.0531 | 0.0508 |
| `switch.matrix-34.sensor.slot1` | 0.0259 | 0.017 |
| `switch.matrix-35.sensor.slot2` | 0.0185 | 0.0083 |
| `switch.matrix-38.sensor.sw38` | 0.0035 | 0.0122 |
| `switch.matrix-39.sensor.sw39` | 0.0018 | 0.0152 |
| `switch.matrix-40.sensor.sw40` | 0.004 | 0.019 |

## Holes of the board

Every hole of lamp-socket size and every slot on the board has its position or is explained:

- (0.228, 0.698): `arm.sling-left`.
- (0.682, 0.688): `arm.sling-right`.
- (0.083, 0.537): `arm.sling-top`.
- (0.53, 0.028): `button.star`.
- (0.246, 0.715): `contact.sling-left-front`.
- (0.213, 0.671): `contact.sling-left-rear`.
- (0.655, 0.714): `contact.sling-right-front`.
- (0.69, 0.669): `contact.sling-right-rear`.
- (0.103, 0.553): `contact.sling-top-front`.
- (0.066, 0.511): `contact.sling-top-rear`.
- (0.158, 0.366): `contact.spinner`.
- (0.066, 0.139): `contact.spinner-lane-gate`.
- (0.185, 0.659): `gi.socket-001`.
- (0.713, 0.656): `gi.socket-002`.
- (0.205, 0.275): `gi.socket-003`.
- (0.057, 0.582): `gi.socket-004`.
- (0.241, 0.737): `gi.socket-005`.
- (0.664, 0.735): `gi.socket-006`.
- (0.787, 0.136): `gi.socket-007`.
- (0.857, 0.052): `gi.socket-008`.
- (0.843, 0.196): `gi.socket-009`.
- (0.872, 0.258): `gi.socket-010`.
- (0.68, 0.148): `gi.socket-011`.
- (0.851, 0.573): `gi.socket-014`.
- (0.099, 0.087): `gi.socket-017`.
- (0.432, 0.104): `gi.socket-021`.
- (0.332, 0.1): `gi.socket-025`.
- (0.226, 0.105): `gi.socket-026`.
- (0.574, 0.123): `gi.socket-027`.
- (0.162, 0.224): `gi.socket-028`.
- (0.142, 0.318): `gi.socket-029`.
- (0.858, 0.431): `gi.socket-031`.
- (0.942, 0.086): `gi.socket-032`.
- (0.504, 0.982): a hole under the apron; no part identified.
- (0.772, 0.949): the hole through which the wires of the out-hole reflex coil pass below the board.
- (0.227, 0.249): `hole.kickout-left`.
- (0.843, 0.388): `hole.kickout-right`.
- (0.105, 0.928): a hole under the apron; no part identified.
- (0.506, 0.094): a flat upright metal strip stands in it on two assembled machines; no bulb.
- (0.932, 0.025): an open round hole outside the ball arch; no part stands in it on any photograph.
- (0.861, 0.832): a hole beside the runway; no part identified.
- (0.42, 0.396): `opening.bumper-bottom`.
- (0.588, 0.315): `opening.bumper-top`.
- (0.524, 0.939): `opening.out-hole`.
- (0.754, 0.884): `opening.runway`.
- (0.276, 0.819): `shaft.flipper-left`.
- (0.621, 0.818): `shaft.flipper-right`.
- (0.695, 0.969): a slot under the apron; no part identified.
- (0.064, 0.451): `target.27`.

## Projections

- `switch.matrix-04`, `switch.matrix-05`: The hole beside the wire through which the leaf switch below the board reaches it.
- `switch.matrix-11`, `switch.matrix-12`, `switch.matrix-13`: The holes of the two leaf contacts, rear one first.
- `device.top-slingshot`, `device.left-slingshot`, `device.right-slingshot`: The slot of the kicker arm.
- `switch.matrix-17`, `device.outhole-reflex`: The centre of the opening under the apron in which the drained ball rests and through which the reflex arm strikes.
- `device.outhole-turnstyle`: The ball position beside the turnstyle wheel, which is also the upper runway contact.
- `device.drop-bank-a-reset`, `device.drop-bank-b-reset`, `device.drop-bank-c-reset`, `device.drop-bank-d-reset`: The centre of the bank's slot, where the reset bar lifts the targets.
- `device.left-kickout-hole`, `device.right-kickout-hole`, `device.top-thumper-bumper`, `device.bottom-thumper-bumper`: The centre of the hole or bumper; the coil hangs below the board.
- `device.left-flipper`, `device.right-flipper`, `switch.direct-1`, `switch.direct-2`: The holes of the flipper shafts.
- `gi.transformer-illumination`: The two bulbs in the bumper caps are placed at the bumper centres.

## Table objects left out

- sw4 and sw5: the turning target and a trigger in the lane, not the leaf switches below the board.
- UpperSlingshot, LeftSlingshot, RightSlingshot: one wall per slingshot, where the machine has two contacts and a kicker arm.
- Drain: the table's ball-collection kicker, near the centre of the out-hole opening.
- lN and lNa: render doubles of the inserts' bulbs; the bulb meshes stand for the lamps.
- l2: the light the table binds to lamp 2, an output without a load.
- the members of the GI collection: light maps and glow helpers, among them the glow under the unlit star button.
- TriggerB14 to TriggerB40 and the VR mirrors: rendering of the back-box playfield.
