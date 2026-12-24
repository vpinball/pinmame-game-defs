# Viking general illumination and the connectors that carry it

Sources: manual PDF p. 44, plug-connector sheet W-1187-21c marked VIKING (A2 TRANSFORMER, A1 INSERT and MPU A4 J2 and J3 blocks); p. 38, transformer sheet W-1185-1c; p. 43, playfield sheet W-1192-21c. Each block is transcribed in full in pin order. "N/U" and "KEY" are the page's own; a pin with no wire number is written `(none)`.

Wire colour code printed on p. 44: 1 red, 2 blue, 3 yellow, 4 green, 5 white, 6 brown, 7 orange, 8 black, 9 gray, 0 no trace. The first digit is the body, the second the trace.

## A2 transformer

J3:

| pin | wire | name |
| --- | --- | --- |
| 1 | 40 | GEN.ILL.RET.(BACKBOX) |
| 2 | 50 | GEN.ILL.RET.(BACKBOX) |
| 3 | 18 | A5J4-2 |
| 4 | 51 | A5J4-1 |
| 5 | 92 | A3J3-6 |
| 6 | 20 | SW. ILL. BUSS |
| 7 | (none) | KEY |
| 8 | 70 | A3J3-12, A8J1-10 |
| 9 | 30 | A3J3-5, A8J1-9 |
| 10 | 70 | GEN. ILL. BUSS |
| 11 | 10 | GEN.ILL. BUSS |
| 12 | 90 | A4J4-15 |
| 13 | 53 | SOL. BUSS |
| 14 | 58 | A5J4-11 |
| 15 | 52 | A3J3-21 |
| 16 | 82 | A3J3-22 |
| 17 | 56 | A3J3-10 |
| 18 | 50 | A3J3-3 |
| 19 | 13 | A3J3-23 |
| 20 | 57 | A3J3-24 |

J1, headed PLAYFIELD:

| pin | wire | name |
| --- | --- | --- |
| 1 | 50 | GEN.ILL.RET.(PLAYFIELD) |
| 2 | 40 | GEN.ILL.RET. |
| 3 | (none) | SPARE |
| 4 | (none) | KEY |
| 5 | 70 | GEN.ILL. BUSS |
| 6 | 60 | SOL.BUSS (PLAYFIELD |
| 7 | 20 | SW.ILL. BUSS |
| 8 | 10 | GEN.ILL. BUSS |

Pin 1's name is printed on two lines ("GEN.ILL.RET.(PLAY-" / "FIELD)"); pin 6 prints no closing bracket.

J2, headed CABINET:

| pin | wire | name |
| --- | --- | --- |
| 1 | 38 | GEN.ILL. BUSS |
| 2 | 40 | SOL. BUSS |
| 3 | (none) | SPARE |
| 4 | (none) | SPARE GRND. |
| 5 | 41 | GEN.ILL. RET. |
| 6 | 30 | SW.AC POWER |
| 7 | 20 | AC RET. |
| 8 | (none) | KEY |
| 9 | 70 | FLIP. SW. RET. |
| 10 | 40 | PWR.LINE GND. |

## A1 insert, general illumination

| printed | drawn between |
| --- | --- |
| GEN ILL. LAMPS (   ), 5.9 V.A.C., one lamp symbol | A2J3-11 (wire 10) and A2J3-2 (wire 50) |
| GEN ILL. (   ) LAMPS, one lamp symbol | A2J3-10 (wire 70) and A2J3-1 (wire 40) |

Both counts are blank.

## A4 MPU - switch matrix connectors

J2 (playfield switches):

| pin | wire | name |
| --- | --- | --- |
| 1 | 51 | ST0 |
| 2 | [blank] | ST1 |
| 3 | 52 | ST2 |
| 4 | 53 | ST3 |
| 5 | 31 | ST4 (PLAY-FIELD SW STROBE) |
| 6 | (none) | KEY |
| 7 | (none) | N/U |
| 8 | 54 | I0 |
| 9 | 56 | I1 |
| 10 | 57 | I2 |
| 11 | 58 | I3 |
| 12 | 60 | I4 |
| 13 | 63 | I5 |
| 14 | 65 | I6 |
| 15 | 70 | I7 (PLAY-FIELD SW RETURN) |

J3 (cabinet switches):

| pin | wire | name |
| --- | --- | --- |
| 1 | 10 | SELF TEST SW. |
| 2 | 13 | ST0 |
| 3 | 14 | ST1 (SW. CAB. STROBE) |
| 4 | (none) | KEY |
| 5 | (none) | N/U |
| 6 | (none) | N/U |
| 7 | (none) | N/U |
| 8 | (none) | N/U |
| 9 | 15 | I0 |
| 10 | 65 | I1 |
| 11 | 20 | I2 |
| 12 | 21 | I3 |
| 13 | 23 | I4 |
| 14 | 25 | I5 |
| 15 | 27 | I6 |
| 16 | 30 | I7 (CAB. SW. RET.) |

J2 pin 2 has a lead without a number here; the playfield sheet prints 93 for ST1.

## Transformer and playfield sheets

The transformer sheet takes every GEN. ILL. BUS pin from one 7.3 VAC winding behind F5 (20 A). The playfield sheet marks the string 5.9 VAC and connects A2J1-8 (10) and A2J1-5 (70) to one side, A2J1-2 (40) and A2J1-1 (50) to the other. It prints no lamp count.

## The playfield's 29 bulbs

The sheets give no count, so the bulbs are counted on the pictures of the [photo register](photo-register.md).

- 22 round holes of lamp size in the bare board (IPDB 14415) belong to no feature lamp and no contact. The wired underside shows a socket in 16 of them, on the braid and mostly with orange or green wires, and the edge of the hole at the left side guide. Three holes beside the drop-target banks and the hole at the right rear lane guide lie behind assemblies there and are open on the assembled playfield. The harness covers the right hole of the rear arch.
- Two sockets hang on brackets under the slingshot plastics, over the cut-out in front of the kicking arm.
- One metal barrel socket lies beside the star rollover button's hole and points into it. Its wires are plain orange and plain green, 70 and 40 of the string. The photographed machine carries a later LED insert plugged into that socket.
- The four thumper bumpers have bulbs in their bodies: IPDB photograph 16665 shows all four caps lit in a dark room, each wooden disc of the bare board has two side holes for the leads, and the lamp matrix has no bumper lamp.
