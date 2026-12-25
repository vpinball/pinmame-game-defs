# Silverball Mania playfield positions from photographs

The retained table's playfield picture is a scan of a real playfield, stretched over the whole table (952 × 1974 units). Resampled to 2048 × 4026 pixels, a pixel divided by that size is a table coordinate. Four photographs of four other boards are fitted to it, each by one homography. The reads, controls and checks are in `tools/seeds/bally/silverball-mania-1978-photo-register.json`; `tools/playfield_register.py` evaluates them.

| Page | File | What it shows | Controls | Largest residual | Largest leave-one-out miss |
| --- | --- | --- | ---: | ---: | ---: |
| table-picture | `playfield-register/table-playfield.png` | Artwork, inserts, lane slots, target slots, cut-outs and drilled holes | frame |  |  |
| reproduction-underside | `photos/post-1608885-pinside_forum_1608885_ae653e42d99c.jpg` | The underside of a bare reproduction board, still in its wrapping, with all inserts, holes and slots | 46 | 0.0098 | 0.0131 |
| worn-original | `photos/post-631327-pinside_forum_631327_cfd35a234a18.jpg` | A bare, worn original board from above, except its front end | 33 | 0.0054 | 0.0092 |
| original-underside | `photos/post-5710074-pinside_forum_5710074_4_f140b6c8efbc.jpg` | The wired underside of an original machine, all but its rear edge | 31 | 0.0045 | 0.0052 |
| ipdb-underside | `photos/ipdb-2156-image-2.jpg` | The wired underside of another original machine | 16 | 0.0064 | 0.0085 |

The register holds 113 positions. Each is read on one picture and confirmed on at least one other, inside that picture's controls and within 0.0125 normalized. The largest check offset is 0.0118, at the service button between the two original undersides. The fit that measures or checks a position leaves out the controls within 0.02 of it.

## Lamps

The 46 inserts and the hole of the credit indicator (59) make 47 lamp places. A lamp is placed on the centre of its insert. The credit indicator's hole lies in the bare wood under the apron at the left, (0.184, 0.872); the table's `Light59` is elsewhere.

## Contacts

- The two spinner contacts are worked by a wire through a hole beside each lane, at (0.248, 0.385) and (0.666, 0.384). The table's spinner objects hang over the lanes.
- The four 50-point rebound contacts stand behind the rubbers beside the center thumper bumper, (0.324, 0.341) and (0.584, 0.342), and at the sides, (0.070, 0.276) and (0.831, 0.336).
- Each slingshot has a leaf contact toward each end of its rubber. The kicking arm works in the opening between them.
- The outhole opening is at (0.467, 0.949), under the apron. The outhole coil's body lies on top of the board to the left of it, with its leads through a slot. A hole at (0.111, 0.921) has nothing mounted.
- The eleven targets are placed on their slots. The table's target objects lie up to 0.007 from them.
- The panel tilt and the service button are on the two original undersides. The panel tilt's bracket is at the front left, middle at (0.134, 0.735); its weighted blade reaches about 0.05 to the left. The third machine whose front underside was photographed carries it at the same place. The service button, (0.603, 0.955), sits at the front edge behind the coin door.

## Lighting sockets

Twenty sockets belong to no lamp output: ten behind the ten letter targets of the top and the sides, two at each slingshot, one at each end of the hoop, two behind the rear arch and one in each rear corner. The table's `GI_13` lies 0.0095 from the socket in the right rear corner, so that socket is placed where it was measured.

## Open holes

The openings of the reproduction board that are neither inserts, lane slots nor target slots were listed one by one: 33. 31 are places of this register. The other 2 are named with their part in the register. So no lamp hole is left over.
