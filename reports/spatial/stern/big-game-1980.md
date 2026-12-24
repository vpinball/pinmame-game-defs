# Big Game (Stern, 1980) spatial audit

Coverage: **author_ready**.

Placements: 154 validated. Cabinet, back-box, option-switch, internal and unused devices carry controlled `not_applicable` records (21 cabinet_or_service, 32 dip_switch, 1 internal_nonvisual, 12 unused, 2 virtual).

The geometry source is the retained `Big Game (Stern 1980) - redbone(MOD) v1.2.0.vpx`, SHA-256 `6d37ab3ac46fdc116c3324c46bffae19ce784fc4bbece209b13f31840f823bfe`, playfield 1093 x 2115 units. Its embedded script, SHA-256 `61b2cf1d0cd6e6e09e7582a1ab5f8c3c092d54da113a74c436de552646d93e85`, binds the same addresses as the pinned known-working 1.5.1 script. A table object is rounded to six places; a position measured on the board picture or a photograph to three.

## Photographs

The table's playfield picture is a flat picture of the whole board, so its pixels are table coordinates. Each photograph is fitted to it with a homography. No check may miss by more than 0.0125, and a fit leaves out every control within 0.02 of the position it checks. Controls must surround a position where it is measured and in one photograph that checks it, or two photographs of different boards must agree on it outside their controls. [Method and reads](../../../evidence/excerpts/stern.big-game.1980/photo-register.md)

| Page | Source | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `board-picture` | `vpx-table.big-game-redbone-1-2-0` | the frame itself | - | - |
| `first-underside` | `photo.big-game.stripped-underside-1` | 85 | 0.0092 | 0.0099 |
| `original-top` | `photo.big-game.original-playfield-top` | 100 | 0.0099 | 0.0109 |
| `second-underside` | `photo.big-game.stripped-underside-2` | 79 | 0.0081 | 0.0089 |
| `worn-top` | `photo.big-game.worn-playfield-top` | 70 | 0.0095 | 0.0111 |

The largest offset of any check is 0.0121.

These positions lie outside the controls of their photographs. Two different boards agree on each:

- `gi.left-side`: the two photographs differ by 0.0024 (original-top: 0.0083 beyond its controls, 2 controls held out over 0.0469, worst error 0.0046; worn-top: 0.0186 beyond its controls, 2 controls held out over 0.0476, worst error 0.0044).
- `gi.rear-right`: the two photographs differ by 0.0017 (original-top: 0.0435 beyond its controls, 2 controls held out over 0.1393, worst error 0.007; first-underside: 0.045 beyond its controls, 2 controls held out over 0.1699, worst error 0.0082).
- `gi.rear-right-corner`: the two photographs differ by 0.0011 (original-top: 0.0481 beyond its controls, 2 controls held out over 0.1359, worst error 0.0055; first-underside: 0.0516 beyond its controls, 2 controls held out over 0.1739, worst error 0.0069).
- `insert.outlane-left`: the two photographs differ by 0.0028 (original-top: 0.0057 beyond its controls, 2 controls held out over 0.0433, worst error 0.004; worn-top: 0.0082 beyond its controls, 2 controls held out over 0.0433, worst error 0.0046).
- `slot.outlane-left`: the two photographs differ by 0.0016 (original-top: 0.0133 beyond its controls, 2 controls held out over 0.0433, worst error 0.004; worn-top: 0.0148 beyond its controls, 2 controls held out over 0.0433, worst error 0.0043).

## Factory drawings

46 of 49 checked placements lie within 0.07 of their own number on the manual's switch and solenoid drawings. The drawings do not confirm `device.lower-left-thumper-bumper.effect`, `device.saucer-eject.effect`, `device.top-left-bank-reset.effect`; the photographs decide these.

## General illumination

| Playfield bulb | x | y |
| --- | ---: | ---: |
| `gi.center-button-front` | 0.447 | 0.549 |
| `gi.center-button-rear` | 0.436 | 0.516 |
| `gi.eject-pocket` | 0.329 | 0.131 |
| `gi.lane-divider-1` | 0.438 | 0.14 |
| `gi.lane-divider-2` | 0.525 | 0.139 |
| `gi.lane-divider-3` | 0.617 | 0.139 |
| `gi.lane-divider-4` | 0.706 | 0.139 |
| `gi.left-arch` | 0.13 | 0.106 |
| `gi.left-loop` | 0.139 | 0.214 |
| `gi.left-return-lane` | 0.117 | 0.752 |
| `gi.left-side` | 0.038 | 0.541 |
| `gi.left-slingshot-front` | 0.164 | 0.696 |
| `gi.left-slingshot-rear` | 0.139 | 0.649 |
| `gi.lower-right-bank-front` | 0.87 | 0.474 |
| `gi.lower-right-bank-rear` | 0.869 | 0.403 |
| `gi.rear-left` | 0.226 | 0.029 |
| `gi.rear-right` | 0.907 | 0.054 |
| `gi.rear-right-corner` | 0.952 | 0.101 |
| `gi.right-lower-button-front` | 0.879 | 0.343 |
| `gi.right-lower-button-rear` | 0.831 | 0.311 |
| `gi.right-middle-button-front` | 0.832 | 0.236 |
| `gi.right-middle-button-rear` | 0.885 | 0.235 |
| `gi.right-return-lane` | 0.788 | 0.756 |
| `gi.right-slingshot-front` | 0.741 | 0.696 |
| `gi.right-slingshot-rear` | 0.767 | 0.623 |
| `gi.top-lanes-left` | 0.412 | 0.096 |
| `gi.top-lanes-right` | 0.737 | 0.098 |
| `gi.top-left-bank` | 0.309 | 0.249 |
| `gi.top-left-button-front` | 0.26 | 0.2 |
| `gi.top-left-button-rear` | 0.22 | 0.17 |
| `gi.top-right-bank` | 0.792 | 0.278 |
| `gi.top-right-button-front` | 0.818 | 0.194 |
| `gi.top-right-button-rear` | 0.758 | 0.182 |
| `gi.top-right-plastic` | 0.817 | 0.14 |
| `gi.top-thumper-bumper` | 0.542084 | 0.271046 |
| `gi.lower-left-thumper-bumper` | 0.453467 | 0.392844 |
| `gi.lower-right-thumper-bumper` | 0.633005 | 0.374527 |

Every hole of lamp-socket or switch size on the board has its part:

- (0.051, 0.018): open hole in the rear left corner; no socket or wire at it on the wired board.
- (0.226, 0.029): `gi.rear-left`.
- (0.907, 0.054): `gi.rear-right`.
- (0.737, 0.098): `gi.top-lanes-right`.
- (0.412, 0.096): `gi.top-lanes-left`.
- (0.952, 0.101): `gi.rear-right-corner`.
- (0.13, 0.106): `gi.left-arch`.
- (0.329, 0.131): `gi.eject-pocket`.
- (0.817, 0.14): `gi.top-right-plastic`.
- (0.706, 0.139): `gi.lane-divider-4`.
- (0.617, 0.139): `gi.lane-divider-3`.
- (0.525, 0.139): `gi.lane-divider-2`.
- (0.438, 0.14): `gi.lane-divider-1`.
- (0.139, 0.214): `gi.left-loop`.
- (0.309, 0.249): `gi.top-left-bank`.
- (0.792, 0.278): `gi.top-right-bank`.
- (0.869, 0.403): `gi.lower-right-bank-rear`.
- (0.87, 0.474): `gi.lower-right-bank-front`.
- (0.038, 0.541): `gi.left-side`.
- (0.767, 0.623): `gi.right-slingshot-rear`.
- (0.159, 0.637): `contact.left-slingshot-rear`.
- (0.75, 0.637): `contact.right-slingshot-rear`.
- (0.139, 0.649): `gi.left-slingshot-rear`.
- (0.176, 0.678): `contact.left-slingshot-front`.
- (0.728, 0.68): `contact.right-slingshot-front`.
- (0.164, 0.696): `gi.left-slingshot-front`.
- (0.741, 0.696): `gi.right-slingshot-front`.
- (0.117, 0.752): `gi.left-return-lane`.
- (0.788, 0.756): `gi.right-return-lane`.
- (0.267, 0.277): `contact.right-spinner`.
- (0.134, 0.284): `contact.left-spinner`.
- (0.204, 0.776): `flipper.left-upper`.
- (0.703, 0.778): `flipper.right-upper`.
- (0.309, 0.833): `flipper.left-lower`.
- (0.595, 0.835): `flipper.right-lower`.
- (0.801, 0.949): hole under the apron.
- (0.578, 0.977): hole under the apron.

## Lamps the table binds differently

The placements follow this game's Lamp Driver Schematic, which the ROM confirms.

- Lamp 5: The second placement is the `100 / 2.000 WHEN LIT` insert beside the right roll-over buttons (table light l64), which the row's `R. 1,000 WHEN LIT` names. The retained script binds that light to lamp 34 (the reserve bonus) instead, a defect of the table: in the retained gameplay run the right roll-over buttons scored their lit 2,000 while card Z (this lamp) was on and lamp 34 was off.
- Lamp 6: Placed on the `5.000 WHEN LIT` insert above the middle top lane (table light l72), which the row `TOP R.O.W. "I" 5,000` names. The retained script does not drive that light from lamp 6; it lights it itself whenever lamps 10, 26 and 42 (B, I, G) are all on, the condition under which the ROM turns lamp 6 on, and it binds lamp 6 to the two spinner inserts instead (lights l6 and l48), a defect of the table.
- Lamp 30: Placed on the `100 OR 1000 WHEN LIT` insert beside the right spinning target (table light l6), which the row `RIGHT SPIN. TARG. 1,000` names; the retained script binds that light to lamp 6. The script binds lamp 30 to l30, a glow under the top-left roll-over button (not a bulb light), which is not placed; no printed row names a lamp at that button.
- Lamp 37: The second placement is the `200 OR 2000 WHEN LIT` insert beside the left spinning target (table light l48), which the row `"X" & LEFT SPIN. TARG.` names. The retained script binds that light to lamp 6, a defect of the table: in the retained gameplay run the left spinner scored its lit 2,000 while card X (this lamp) was on and lamp 6 was off.

## Projections

- `switch.left-spinner`: Placed at the hole of the left loop where the blade of its leaf switch ends. The target itself turns on the wire above the board, at the retained table's Spinner `sw4`.
- `switch.right-spinner`: Placed at the hole of the left loop where the blade of its leaf switch ends. The target itself turns on the wire above the board, at the retained table's Spinner `sw5`.
- `switch.left-slingshot`: Two leaf contacts wired in parallel, one behind each end of the rubber, each placed at the hole its blade comes through. The retained table has one wall, `LeftSlingshot`, for both.
- `switch.right-slingshot`: Two leaf contacts wired in parallel, one behind each end of the rubber, each placed at the hole its blade comes through. The retained table has one wall, `RightSlingshot`, for both.
- `switch.outhole`: Placed on the table's Drain kicker, its ball-collection proxy below the apron; the out-hole switch itself is not modelled. The shooter-lane BallRelease kicker is the virtual serve destination and is not used.
- `switch.top-10-point-switches`: One placement per contact, each at the mean of the drag points of the rubber wall the script pulses (sw37 left of the top lanes, sw37a right of them).
- `device.left-slingshot`: Placed at the slot the kicker arm comes through, between the two contacts.
- `device.right-slingshot`: Placed at the slot the kicker arm comes through, between the two contacts.
- `device.top-left-bank-reset`: Placed at the middle of the bank it resets: the mean of the table's three target objects, checked against the slot of the bank.
- `device.top-right-bank-reset`: Placed at the middle of the bank it resets: the mean of the table's three target objects, checked against the slot of the bank.
- `device.lower-right-bank-reset`: Placed at the middle of the bank it resets: the mean of the table's three target objects, checked against the slot of the bank.
- `device.out-hole-kicker`: Placed on the table's Drain kicker, the ball-collection proxy where the ball enters the out-hole; the out-hole coil is not modelled.
- `switch.left-flipper-end-of-stroke-contacts`, `switch.right-flipper-end-of-stroke-contacts`: Contacts of the flipper assemblies, placed at the flipper pivots (lower, upper).
- `device.left-flippers`, `device.right-flippers`: Flipper coils, placed at the pivots of the two flippers one callback moves (lower, upper).
- `gi.general-illumination`: Bulbs in the bumper caps are placed at the bumper centres; a socket that lies flat beside a roll-over button is placed at the middle of its barrel.

## Table objects left out

- gi*, Light001-Light007 and accent* lights: render and general-illumination helpers; the bulbs of the real string come from photographs.
- l13, l29, l45, l61, l63: backglass text boxes of the backbox lamps (a controlled cabinet_or_service record each).
- l14, l15, l16, l30, l31: glows under the five star roll-over buttons (not bulb lights); the script binds them to lamp numbers 14, 15, 16, 30 and 31 and keeps them lit, and no printed row names a lamp under a button.
- BallRelease: the shooter-lane kicker the script serves the ball from, a virtual destination rather than the out-hole kicker.
- Gate2: a hidden gate in the shooter lane; Gate1 and Gate3 are the two passive gates of the mechanism record and carry no controller binding.
