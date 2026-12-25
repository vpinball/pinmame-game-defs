# Williams Pharaoh (game 504) - Spatial method and retained table geometry

Sources:

- Retained community table `Pharaoh (Williams 1981) w VR Room v2.0.3.vpx` (UnclePaulie, September 2022, originally by 32assassin), SHA-256 `a1b6622a73d9d5164c1a3c7f1891e7e198d78c468d75a34a354a7057233d8737`, 94449664 bytes, at `external:pinmame-vpx-sources/williams/pharaoh-1981/vr-room-2.0.3/`.
- Its vpxtool (git:v0.33.3) extraction `extracted-vpxtool`: 2099 files, 126482772 bytes, manifest SHA-256 `7f39b6ab5f11063bd344a7ec5d5aed7a011f10b54478e4016231e0060b47851c`. `gamedata.json` gives table bounds left 0, top 0, right 952, bottom 1974. The embedded `script.vbs`, SHA-256 `a90ef335d6c998c887b7fa5ad92bca0cad0a5d3bffdfe472e2907e3058d39c7b`, matches the pinned `vpx-standalone-scripts` `.original` script (LF-normalized).
- The table's pictures `images/Playfield.png` (lower board) and `images/Playfield 2nd.png` (upper board), both drawn on the table's own bounds. They show the art, inserts, holes and slots, but only bare wood at the front, which the apron covers.
- Owners' photographs under `external:pinmame-manuals/by-machine/williams.pharaoh.1981/photos/pinside-threads/` and the booklet's Figures 2 and 3 (PDF pages 8 and 10) under `register-pages/`. The seed names each file with its digest.

## Method

`tools/seeds/williams/pharaoh-1981-photo-register.json` holds every read, control and check; `external:pinmame-review-artifacts/pharaoh-1981/photo-reads/` (manifest `5e79c9be5e639b723c5c1df6f24cbddd9ae68b4794f0495fc3e1115d8352328c`) holds all reads, used or not. Independent readers measured the pictures without seeing table or definition data. 32 views in 24 pictures are fitted to the two playfield pictures through parts visible in both. Each board has its own frame, and a view that shows both boards has two fits. `tools/playfield_register.py` leaves out every control within 0.02 of the part it is checking.

The bare boards confirm the table's pictures: `blanks-lower` 118 controls, largest leave-one-out error 0.0084; `blanks-upper` 116 controls, largest leave-one-out error 0.0078; `lower-bare-lower` 128 controls, largest leave-one-out error 0.0089; `stripped-pair-lower` 87 controls, largest leave-one-out error 0.0084; `stripped-pair-upper` 101 controls, largest leave-one-out error 0.0084; `upper-bare-upper` 145 controls, largest leave-one-out error 0.01.

`tools/seeds/williams/pharaoh-1981-geometry.json` holds the table objects, their file hashes and their points. Coordinates are x = raw_x / 952 and y = raw_y / 1974, rounded to six decimals. A position that bears an object's name takes that object's coordinate, because the register confirms it. Every other position is the register's own measurement, to three decimals.

## Parts outside the controls of a photograph

The front of the lower board is not on the table's picture, so no photograph has a control there. These positions follow the extrapolation rule of `docs/SPATIAL.md`: two photographs of different boards, each with its own fit, agree within 0.02, and each predicts controls held out over at least twice the distance.

| Position | x, y | Figures of the two photographs | Disagreement |
|---|---|---|---|
| `Kicker43` | 0.074, 0.415 | blanks-lower: 0.0313 beyond its controls, 8 controls held out over 0.0785, worst error 0.0067; lower-bare-lower: 0.0026 beyond its controls, 2 controls held out over 0.0357, worst error 0.0061 | 0.0022 |
| `ball-ramp-right` | 0.885, 0.872 | blanks-lower: 0.1196 beyond its controls, 37 controls held out over 0.2448, worst error 0.01; stripped-pair-lower: 0.1196 beyond its controls, 33 controls held out over 0.2448, worst error 0.0091 | 0.0129 |
| `outhole` | 0.51, 0.982 | blanks-lower: 0.1088 beyond its controls, 37 controls held out over 0.22, worst error 0.0099; lower-bare-lower: 0.0521 beyond its controls, 13 controls held out over 0.1147, worst error 0.0118 | 0.0029 |
| `playfield-tilt` | 0.104, 0.88 | blanks-lower: 0.0991 beyond its controls, 31 controls held out over 0.2037, worst error 0.012; lower-bare-lower: 0.0973 beyond its controls, 32 controls held out over 0.2037, worst error 0.0115 | 0.0003 |
| `shooter-lane` | 0.954, 0.892 | blanks-lower: 0.1767 beyond its controls, 56 controls held out over 0.3552, worst error 0.0215; stripped-pair-lower: 0.1767 beyond its controls, 45 controls held out over 0.3552, worst error 0.019 | 0.0132 |
| `sw15` | 0.061, 0.736 | blanks-lower: 0.0304 beyond its controls, 4 controls held out over 0.0661, worst error 0.0053; lower-bare-lower: 0.0304 beyond its controls, 5 controls held out over 0.0661, worst error 0.0064 | 0.0022 |
| `sw16` | 0.863, 0.74 | blanks-lower: 0.028 beyond its controls, 3 controls held out over 0.0594, worst error 0.0037; lower-bare-lower: 0.0294 beyond its controls, 3 controls held out over 0.0594, worst error 0.0091 | 0.0034 |
| `sw17p` | 0.155, 0.255 | plastics-off-upper-upper: 0 beyond its controls, largest leave-one-out error 0.0094; assembled-upper-upper: 0.0496 beyond its controls, 7 controls held out over 0.1146, worst error 0.0189 | 0.0062 |

## What marks each device

| Public address | Part measured | Table object |
|---|---|---|
| switches 13-16 | the rollover's slot | `sw13` ... `sw16` |
| switches 17-19, 21-23, 25-27, 29-31 | the target in its slot, on pictures of machines without their plastics and on assembled ones; the contacts are on the banks below the board | `sw17p` ... `sw31p` |
| switches 20, 24, 44; solenoids 17, 18, 19 | the slot of the kicker arm | none |
| switches 28, 32 | the slot of the bull's-eye target | `sw28`, `sw32` |
| switch 33, solenoid 6 | the Slaves Tomb Shooter's slot | none |
| switches 34, 35; solenoids 13, 14 | the eject hole | `Kicker34`, `Kicker35` |
| switch 36, solenoid 1 | the drain end of the ball ramp's opening, on two bare boards | `Drain` checks it |
| switch 38 | the body of the switch on the plate below the ramp, on two undersides; see below | `Slot` |
| switch 39, solenoid 2 | the shooter end of the ball ramp's opening, on two bare boards | `BallRelease` checks it |
| switch 40 | the slot at the front of the shooter lane, open to the cut-out in front of it, on two bare boards | `sw40` checks it |
| switch 41 | the slot in the oval lane of the captive ball | `SW41` |
| switch 42 | the large hole at the front left, on two bare boards | none |
| switch 43, solenoid 7 | the Hidden Tomb Shooter's slot | `Kicker43` |
| solenoid 4 | four sockets in holes and three bulb brackets of the upper board | none |
| solenoid 5 | ten sockets in holes of the lower board | none |
| solenoids 9-12 | the bank's long slot | none |
| solenoids 21, 22 | the magnet's printed emblem | `MagnetL`, `MagnetR` |
| lamps 8-35, 43, 46-64 | the insert's opening in the board; the bulb stands in a socket below it | none; the table's lights show no bulb |
| lamp 44 | the hole inside the tomb's loop | none |
| lamp 45 | the two holes in the oval inside the captive ball's lane | `GI_26` and `GI_40` check them |

Figure 3's leaders end within the limit of 0.035 of switches 13-32, 34, 35, 40, 43 and 44, each at the leader of its own number, and Figure 2's of solenoids 9-13 and 17-19. The others are not checks: the leaders of 33, 36, 38, 39, 41 and 42 and of solenoids 1, 2, 6 and 14 end farther away, those at the front of the board on the apron that covers the part. Figure 2's leaders for relays 7, 21 and 22 end at (0.037, 0.569), (0.421, 0.553) and (0.902, 0.568), away from the shooter and the magnets that they switch, so they may show the relays themselves.

## Switch 38

The switch lies on the steel plate below the ramp's opening. Its wire lever reaches the ball at the open end of the plate's long slot. The placement marks the switch's body, which three undersides show:

| Underside | Switch's body | Tip of its lever | Plate's hole beside the slot |
|---|---|---|---|
| post 6651051 | (0.800, 0.886) | (0.832, 0.888) | (0.812, 0.914) |
| post 6835059 | (0.798, 0.887) | (0.834, 0.891) | (0.813, 0.916) |
| post 9359876, a new board being fitted | (0.821, 0.897) | hidden | (0.813, 0.915) |

- Posts 6651051 and 6835059 are different machines and carry the placement under the extrapolation rule: the body lies outside the controls of both, they agree within 0.0013, and the spatial report gives the hold-out figures. A second reader's body lies within 0.005 of the first on each.
- The table's `Slot` at (0.801, 0.876) is 0.0105 from the body, so it supplies the coordinate. The lever's tip lies about 0.03 farther toward the shooter lane. It is not the placement, because the controls of post 6835059 reach slightly too little to prove a point that far out.
- On the new board the same plate sits in the same place within 0.003, but the switch hangs loosely across the slot, 0.024 from where the other two have it.
- One control on both undersides is a nut that the flipper's crank partly covers. The new board shows the bare hole in the same place. Without that nut the body moves by up to 0.014, but the controls no longer reach far enough for the rule.

An earlier read of the lever on post 9013549, 0.0295 from the one on post 6835059, was a misread: it lies on the switch's yellow terminal, and wires hide the open end of the slot there. That page is also no measure for the front of the board. Its controls are mostly lamp sockets standing off the wood, and its fit puts the drain end of the ramp's opening, known from bare boards, beyond the front edge of the photographed board.

## General illumination

The drawing set gives no count and no sockets for either playfield string. The strings of the lower board run on `8P5` in violet and white, those of the upper board on `8P8` in yellow and white-yellow. The placements of solenoids 4 and 5 are the sockets that hang on these wires in the undersides or show their bulbs with the plastics off. The three brackets of the upper board stand above it, and each is placed at the screw that holds it; the front and the rear left bracket carry two bulbs each. Bulbs on the right side of the upper board that no photograph shows clearly are not placed.

## Not applicable

Lamps 1-7 and 36-42 are backbox insert-board lamps; 65-96 are unused. Switches 1-10 and the service inputs are cabinet or service devices; 11, 12, 37 and 45-64 are unused; 81-88 are PinMAME's flipper column. Solenoids 3, 15 and 16 are in the backbox or cabinet, 8, 20, 23, 24 and 51-60 are unused, 25 is the game-on relay on the driver board, and 45-48 are PinMAME's fabricated flipper outputs.
