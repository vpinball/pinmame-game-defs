# Swords of Fury - photographs of the playfield, 2026-12-24

Used for what no manual drawing settles: the general illumination sockets, the flash lamps, the lamps on raised parts and the
switches at the top loop.

The files stay external, under the working root's `review-artifacts/williams.swords-of-fury.1988/playfield-photos/`, pinned by that
folder's canonical manifest (`manifest.json`, SHA-256 `d0598802857c2e3b312af0977409a65cb8746ef186a0f7b1474a12a802b6ea7c`), with URLs and times in `urls.tsv`,
the posts in `posts.json` and the readers' pixels in `reads-*.json`. Copyright stays with each photographer; rights and license
are `NOASSERTION`. This excerpt records only what the pictures show. Posts and gallery pictures are Pinside's.

| File | What it is | SHA-256 |
| --- | --- | --- |
| `SOFPF.tif` | a bare original playfield, scanned flat; from the maintainer's resource library | `b42e2e4ca27344291a57504728d5115af92e334833ab82cc37c5e3b182d8c964` |
| `8006478-1.jpg` | post 8006478: underside with the harness and no mechanisms, front | `8e7f35a11a1943b8a1a46bdbd638090b19e095b22892b53adceb55ba19d8352f` |
| `8006478-2.jpg` | post 8006478: the same, middle | `4e9b0f0b7a2548bacf3bf32d1536640a0c0d988b6bd0f3085d0964ac0ae4353e` |
| `8006478-3.jpg` | post 8006478: the same, rear | `ad47818d0e7dbe11809af2fa58ff5a6661e6ddb641ce7d49debe03c79505f821` |
| `8014707-1.jpg` | post 8014707: the playfield being rebuilt, its G.I. lit from another game | `42cc0f01743407ad191bb0cbc5c46eed01a8c590593f1bc06b2c736d1cba0b8d` |
| `8034853-1.jpg` | post 8034853: that playfield later, with ball guides | `43ec046f8f611d231f2166f168bde2ec7a75135de613e32d6adf3815ddb0f324` |
| `8069417-1.jpg` | post 8069417: that game with the mini-playfield, the centre ramp off | `25eac84c39d4a26fb067249d7be93110126e425e9652eb80ee28e48ece1f714c` |
| `gallery-2548053.jpg` | gallery picture 2548053: another game, stripped at the rear, mini-playfield off | `876ed285e72dadd89870e2bc3baf9e1cc4f72ad11cce97bf9583cc026ce14168` |
| `gallery-2548047.jpg` | gallery picture 2548047: the same game | `c363adf1eeed930aa39b64c53530a6654ae08b72a50ac1281dd8601c3d746b11` |
| `gallery-2548048.jpg` | gallery picture 2548048: the same game | `509dff42b3506833e9af5ed27223d86967a986381b07adfccd52ccb7550dcd30` |
| `8092303-1.jpg` | post 8092303: that game from the right side | `c7315268a2a097e25248a775cf959697b80306e9c59db82438112d4197ce5f65` |
| `8092303-3.jpg` | post 8092303: that game nearly complete | `4c7350f9a6feca2280dd484c8f18f01c50cee700ae01c13ccf53868ca2d22cac` |
| `8094926-1.jpg` | post 8094926: that game complete | `40fc8c99da5a6cb8070ecd866c699430c38fe81fb3ea121635ad9160292d42db` |
| `8010939-1.jpg` | post 8010939: the owner's drawing of the G.I. bus wires | `1b1ce021d9db0677ac0974a57d1eeeef979e06ea97df3deadfa12514b05782de` |
| `8010959-1.jpg` | post 8010959: its correction near the Balrog flasher | `db0286f264999c3b7ff09bb56b9abaa24e4222f549defa2b87c3fc9e2c9ca3f2` |
| `6826018-1.jpg` | post 6826018: the mini-playfield of a third game | `7a5b78a637be449113303254bf76a26a92149e5f014ce3729dd0233a1048b049` |
| `2871702-1.jpg` | post 2871702: a bare mini-playfield | `21584ff1d61fb28aaeaf27ed736b5c9d4df69cf5829be706669dd9a2dde7d874` |
| `6227737-5.jpg` | post 6227737: the loop seen through clear ramps | `071b55668226aa2dccc913d7497a9335e0ca505427bd79923321cc4d02794197` |
| `6506130-2.jpg` | post 6506130: the assembled rear of another game | `6668805d83a5c4d773d7ca9f9c0da8dd8214328b9b10bf3e666f0cdf653a077d` |

## Positions on the main playfield

Each image has its own homography to the table, fitted to insert windows and drilled holes (`tools/playfield_register.py`, seed
`tools/seeds/williams/swords-of-fury-1988-photo-register.json`). The table coordinate of a hole comes from the holes cut out of the
table's baked playfield picture. A position is measured on one image and checked on the others.

| Placement | x, y | Measured on | Checks and offsets |
| --- | --- | --- | --- |
| `solenoid-10.gi-2` | 0.545, 0.135 | top | scan 0.0062; lit 0.0044; underside-3 0.0036; table-hole.7 0.0016 |
| `solenoid-10.gi-1` | 0.78, 0.089 | top | scan 0.0084; lit 0.0009; underside-3 0.0028; table-hole.6 0.0009 |
| `solenoid-10.gi-3` | 0.781, 0.183 | top | scan 0.0041; lit 0.0008; underside-3 0.0019; table-hole.17 0.0012 |
| `solenoid-10.gi-4` | 0.711, 0.204 | lit | scan 0.003; top 0.0007 |
| `solenoid-10.gi-5` | 0.761, 0.245 | lit | scan 0.004; top 0.0004; table-hole.23 0.0002 |
| `solenoid-10.gi-6` | 0.78, 0.279 | top | scan 0.0041; lit 0.002; table-hole.31 0.0005 |
| `solenoid-10.gi-7` | 0.199, 0.349 | top | scan 0.0053; lit 0.0072; underside-2 0.0065; underside-3 0.0065; table-hole.43 0.0005 |
| `solenoid-10.gi-8` | 0.35, 0.429 | top | scan 0.005; lit 0.0072; underside-1 0.0067; underside-2 0.0053; underside-3 0.0065; table-hole.50 0.002 |
| `solenoid-10.gi-10` | 0.137, 0.469 | top | scan 0.0042; lit 0.014; underside-1 0.0038; underside-3 0.016; table-hole.55 0.0007 |
| `solenoid-10.gi-11` | 0.039, 0.567 | underside-2 | scan 0.0029; lit 0.0016; top 0.0048; underside-3 0.0012; table-hole.65 0.0011 |
| `solenoid-10.gi-9` | 0.888, 0.466 | scan | lit 0.0042; top 0.0015; underside-1 0.0002; underside-2 0.0023; underside-3 0.0021; table-hole.53 0.0017 |
| `solenoid-10.gi-12` | 0.853, 0.598 | underside-2 | scan 0.0033; lit 0.0084; top 0.0026; underside-1 0.0037; table-hole.69 0.0016 |
| `solenoid-10.gi-18` | 0.137, 0.792 | underside-2 | scan 0.0163; table-hole.106 0.0116 |
| `solenoid-10.gi-17` | 0.761, 0.788 | underside-2 | underside-1 0.0036; scan 0.0054; table-hole.105 0.005 |
| `solenoid-10.gi-14` | 0.18, 0.678 | scan | lit 0.0148; underside-1 0.0053; underside-2 0.0126; table-hole.80 0.0035 |
| `solenoid-10.gi-16` | 0.213, 0.741 | scan | lit 0.0137; underside-1 0.0174; underside-2 0.0116; table-hole.101 0.004 |
| `solenoid-10.gi-13` | 0.721, 0.675 | scan | lit 0.0079; underside-1 0.0078; underside-2 0.006; table-hole.79 0.0024 |
| `solenoid-10.gi-15` | 0.693, 0.74 | scan | lit 0.0107; underside-1 0.0062; underside-2 0.0039; table-hole.100 0.0018 |
| `solenoid-16.socket` | 0.052, 0.725 | underside-2 | scan 0.0117; top 0.0194; table-hole.92 0.0039 |
| `solenoid-25.socket` | 0.172, 0.161 | underside-3 | scan 0.0092; lit 0.0012; top 0.0026; underside-2 0.0127; table-hole.9 0.0003 |
| `solenoid-27.socket` | 0.735, 0.178 | lit | scan 0.0051; top 0.0012; table-hole.13 0.0011 |
| `solenoid-28.socket` | 0.724, 0.109 | scan | lit 0.0066; top 0.0068 |
| `solenoid-29.socket` | 0.217, 0.371 | lit | scan 0.0034; top 0.0045; underside-2 0.0145; underside-3 0.0186; table-hole.45 0.0015 |
| `solenoid-31.socket` | 0.053, 0.584 | top | scan 0.0039; lit 0.0037; underside-1 0.0199; underside-2 0.0191; underside-3 0.0137; table-hole.68 0.0017 |
| `solenoid-30.socket` | 0.534, 0.454 | underside-2 | underside-1 0.017; underside-3 0.0002 |
| `solenoid-26.socket-left` | 0.233, 0.513 | scan | lit 0.0025; top 0.0086; lamp-insert.23 0.0011 |
| `solenoid-26.socket-right` | 0.335, 0.491 | scan | lit 0.0038; top 0.0077; lamp-insert.24 0.0001 |
| `switch-37.sw37` | 0.715, 0.381 | top | scan 0.0049; lit 0.0017; underside-3 0.0009; table-hole.47 0.0001 |
| `switch-40.sw40` | 0.829, 0.566 | top | scan 0.0021; lit 0.005; underside-1 0.0015; underside-2 0.0013; underside-3 0.0011; table-hole.64 0.0008 |
| `lamp-11.l11` | 0.848, 0.707 | top | scan 0.0043; lit 0.0057; lamp-insert.11 0.001 |
| `lamp-12.l12` | 0.847, 0.678 | top | scan 0.0027; lit 0.0033; lamp-insert.12 0.0008 |

The general illumination has 18 sockets in the main playfield. They are the ones wired with the bare bus wire on the undersides and
lit in `8014707-1.jpg`. The retained table has 15 lights for them.

## Raised parts

Each part is placed where the sight lines of two or more photographs meet, with every camera fitted to the inserts and holes
(`tools/photo_cameras.py`, seed `tools/seeds/williams/swords-of-fury-1988-photo-cameras.json`). Heights are in table units.

| Part | x, y | Height | Photographs | Largest pixel error | Compared with |
| --- | --- | --- | --- | --- | --- |
| face 1 | 0.097, 0.077 | 182 | 3 | 6.0 | drop-lamp.17 0.023 |
| face 2 | 0.154, 0.086 | 183 | 3 | 5.7 | drop-lamp.18 0.025 |
| face 3 | 0.213, 0.095 | 186 | 3 | 4.7 | drop-lamp.19 0.026 |
| face 4 | 0.271, 0.105 | 188 | 3 | 3.7 | drop-lamp.20 0.028 |
| face 5 | 0.326, 0.112 | 188 | 3 | 4.0 | drop-lamp.21 0.029 |
| red lamp rear | 0.852, 0.152 | 218 | 2 | 2.0 | red-lamp.46 0.038 |
| red lamp middle | 0.859, 0.246 | 207 | 2 | 1.7 | red-lamp.47 0.022 |
| red lamp front | 0.871, 0.31 | 168 | 2 | 1.7 | red-lamp.48 0.013 |
| rear flash socket | 0.543, 0.067 | 71 | 2 | 0.3 | baked-glow.9 0.006 |
| loop gate | 0.635, 0.187 | 73 | 4 | 14.0 | loop-gate.62 0.013 |
| tunnel lamp | 0.818, 0.395 | 65 | 2 | 1.0 | tunnel bracket bulb 0.024 |
| tunnel bracket bulb | 0.835, 0.412 | 95 | 2 | 9.6 | -  |

**Lamp 37.** A bracket at the mouth of the right ramp holds one bulb. On `8069417-1.jpg` one of its wire pairs is yellow-green and
the other red, the column and row colours of lamp 37 in the printed matrix. On the complete game the bulb sits behind the MAGIC
TUNNEL arch.

**Playfield multipliers.** The rear insert of the pair is lettered 3X and the front one 2X.

**Mini-playfield.** Three bulbs stand on its left side (`6826018-1.jpg`, and mirrored in the retained IPDB picture of the upper
playfield). Solving a photograph and its reflection agrees only on the middle bulb.

**Top loop.** A gate plate hangs over the right leg on `8069417-1.jpg`, `gallery-2548053.jpg`, `8094926-1.jpg`, `8092303-3.jpg`,
`6227737-5.jpg` and `6506130-2.jpg`. No picture shows a switch at the left leg. With the mini-playfield off (`gallery-2548047.jpg`,
`gallery-2548048.jpg`, `gallery-2548053.jpg`) nothing stands there. The black switch with a wire actuator on `8069417-1.jpg` hangs
loose by its wires, because the centre ramp that carries it is off.
