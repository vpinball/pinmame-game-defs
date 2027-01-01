# Tales from the Crypt (Data East 1993) - How the remaining places were measured

The pictures are at `review-artifacts/data-east.tales-from-the-crypt.1993/photos-20270101`; `sources.json` there gives every address.

## The frame

`images/Playfield.jpg` of the retained table Bigus (MOD) 1.3 is a flat scan of a bare board, 1826 x 4096 pixels, which the table lays over its 952 x 2162 playfield edge to edge. The VPW 1.01 table has the same bounds. Only the picture is used from the Bigus table, not its objects.

## The pages

| Picture | What it shows |
| --- | --- |
| `pinside_market_214102_2_f5c9318766dc.jpg` | the underside of a new, never populated board |
| `pinside_market_223694_1_551f68bab9ff.jpg` | the underside of a second new board |
| `pinside_archive_477_a6928436fb8a.jpg` | a bare board from above |

Independent readers listed the openings on gridded, shifted tiles of the scan and of the three photographs. Each photograph is fitted to the scan through 55 to 70 openings that are visible in both. The seed `tools/seeds/data-east/tales-from-the-crypt-1993-photo-register.json` holds the reads.

## Which openings carry a lamp

A hole in a bare board proves no lamp. Each recorded place is an opening in which a machine's photograph shows a bulb, or behind which it shows a wired socket.

| Opening (pixels on the scan) | What the photographs show |
| --- | --- |
| (197, 176), (141, 225) | small bulbs in front of the large flash bulb of the rear left corner (`481e25023aa8`); wired sockets below (`222459_8`) |
| (424, 422) | socket (`222459_8`); bulb (`72f674ca8246`) |
| (420, 532), (338, 598), (312, 799) | bulbs (`72f674ca8246`, `8d9bcf48d936`, `392db29183f3`) |
| (53, 1229) | a bracket socket on white and green wires, directly behind the orange-wired flash lamp (`4222844`) |
| (1724, 1417), (1676, 1475) | bulbs (`7f258b8e208d`); sockets (`222459_8`) |
| (79, 1573) | bulb (`0daf8b175a5a`) |
| (1691, 1917) | bulb (`3247ecc50e18`); socket (`222459_8`, `222459_9`) |
| (1733, 2068) | socket (`222459_9`) |
| (1539, 2302) | bulb behind the right target bank (`3247ecc50e18`, `a5059d12358a`) |
| (53, 2200), the lower lobe of the left target bank's opening | bulb behind the target (`b187ac0bf64a`); holder on white/yellow and green wires (`222459_9`, `4222844`) |
| (58, 2519) | socket (`222459_9`, `4222844`) |
| (351, 2941), (1304, 2945), (404, 3117), (287, 3289), (1371, 3281) | sockets (`222459_9`, `4222844`) |
| (1249, 3117) | the white wire pair of a socket that other wires cover (`222459_9`, `4222844`) |

## Flash lamps

| Opening | What the photographs show |
| --- | --- |
| (64, 2097), the upper lobe of the left target bank's opening | 1R, holder on orange wires (`222459_8`, `222459_9`) |
| (1589, 2413) | 1R, the large bulb behind the right target bank (`3247ecc50e18`) and its holder (`222459_9`) |
| (1716, 1839) | 2R, large holder (`222459_8`, `222459_9`, `4222844`) |
| (1720, 1549) | empty on two machines (`7f258b8e208d`, `222459_8`), though the manual's drawing marks a third 2R lamp there |

## Openings without a lamp of their own

The holes at (372, 78) and (1508, 89) are empty. The hole at (977, 920) passes a yellow and white wire pair to a lamp above the board (`f91ef1aa8e35`). At (1574, 2442) the board has no opening beside 1R's. The manual's bulb drawing (printed page 39) marks none of the four.

## Bulbs above the board

The same drawing marks three more No. 44 bulbs near (1783, 230), (1763, 1047) and (865, 766). They are reflector lamps on brackets above the board (`222459_4`, `222459_5`, `222459_6`), so no opening gives their place.

## The Crypt Jam wheel

The wheel's lamp board carries two flash lamps, one of 7R and one of 8R, on tall brackets. Photographs `4222844` and `8951716` show both holders from below. Fitted through the wheel's twelve lamp sockets, the two pictures put the same holder 0.033 to 0.037 apart, because it stands off the board. The places stay the table's.

## The tombstone

The opening in the board through which the tombstone rises was read on the undersides of the two new boards; the scan's tiles do not show it whole.
