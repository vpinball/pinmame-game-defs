# Star Wars Episode I playfield photographs

Source: owner photographs on the Internet Pinball Database page of machine 4458, retained locally and not redistributed. A picture's page is `https://www.ipdb.org/showpic.pl?id=4458&picno=<number>`.

| Picture | SHA-256 | What it shows |
| --- | --- | --- |
| 28125 (Philippe Thibault) | `9fc923e8471da294c3069a2456686779b002bb590192191005e5edfc70f4c448` | Bare production playfield with art and inserts, from the front |
| 66955 (Dave Slabiak) | `7599e2ca530ec1baea69b1fb22cb36d0c3204c0ae3e1546c0469a3281b38afb3` | Bare unpainted playfield with its holes, from the front |
| 23342 | `3163f5a985684c7f8e7c5d289bfbf762958c173fe4006fccf8ba19fbfd75fa25` | Underside of a complete playfield |
| 23343 | `4afc67e8c8fbfcf2a6bb4d07767bf2b264431903456d2fd6c6f7b5f419ca0306` | Underside at the apron end, with the cabinet |
| 44661 (Mark Clayton) | `0ee4fcafd85237d00e7c751f1951cfa50937b8833761c93523dba2f22d6f1a42` | Lit saber, right saucer, reflector lamp and deflector |
| 45166 | `ed710b732e0898cf6d99e0b347de3382762f725bab26600509492cf47be757ff` | Whole playfield from the front, glass off |
| 51232 | `92a8e9bf9d9cd6e5d0c58f9a3ddf18a346a5521ce8e3d84047a64c5ee8fb0115` | Shield, side targets, scoop and back panel from the player's view |

## Position checks

- 66955: 87 lamp, switch and coil openings were marked by eye and fitted to the drawing positions with one homography. All 87 agree within 0.0100 of the playfield, 0.0035 on average.
- 28125: 36 inserts and openings were fitted the same way. All 36 agree within 0.0074, 0.0028 on average.
- The marked points of both pictures and the drawing positions they were fitted to are in tools/seeds/williams/star-wars-episode-i-1999-photograph-fits.json; tools/photo_fit.py makes the fits.
- 66955 shows a hole at the scoop's upper left (picture pixel 447, 265). The same fit puts it at (0.370, 0.094); the drawing has it at (0.365, 0.092), without a callout. It mirrors the hole of 81B across the scoop. The hole of 78B is the next one to the left, at (0.284, 0.094). Two larger holes farther back carry no lamp callout.
- Slingshot contacts. Each slingshot has eight openings on both bare boards: three small post holes at the corners, two large ones with a lamp callout each, the slot of the kicker arm, and two middle-sized holes just behind the rubber line, one on either side of the slot. The last two are where the two leaf switches of A-17801 stand. Their centres, as picture pixels and through the fits above:

| Contact | 66955 pixel | 66955 position | 28125 pixel | 28125 position |
| --- | --- | --- | --- | --- |
| 61, rear | 293, 1626 | 0.2071, 0.6893 | 316.4, 1234.8 | 0.2086, 0.6889 |
| 61, front | 340, 1716 | 0.2515, 0.7336 | 351.9, 1288.1 | 0.2502, 0.7325 |
| 62, rear | 793, 1619 | 0.7007, 0.6881 | 684.8, 1211.9 | 0.7001, 0.6875 |
| 62, front | 750, 1710 | 0.6594, 0.7328 | 652.8, 1270 | 0.6585, 0.7321 |

- 66955 and 28125 have no bulb hole at the bracket socket drawn for lamp 37B under the apron. The opening at the apron's edge lies on the right border of the board. These photographs cannot show a bracket that is screwed on later; the game's own lamp test settles which of the two places is meant (see the lamp's note).

## Light tunnels

23342 shows a long white plastic light tunnel below each row of red slots. Each tunnel carries one flashlamp socket, at its rear end near the shield. No second socket is visible on either.

## Neon saber

45166 and 44661 show the lit green tube running along the right side above the right ramp arm and the jet bumpers, with the black and silver hilt over the right end of the apron.

## Shield and deflector

51232, taken with the game switched on, shows the shield at rest: it stands on the playfield between the two round purple targets as a stack of black rubber rings and closes the way to the popper. The scoop's metal band curves down over it. 44661 shows a two-lobed plastic deflector over the right saucer.
