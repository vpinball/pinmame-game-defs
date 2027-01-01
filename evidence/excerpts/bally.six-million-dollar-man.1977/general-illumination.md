# Six Million Dollar Man general illumination and the connectors that carry it

Sources: manual PDF pages 49 and 50, plug sheet W-1187-6c, model 1138-E, drawn 5-9-78, approved 6-5-78 (A2 TRANSFORMER, A1 INSERT and MPU A4 blocks); page 51, playfield sheet W-1192-6. Each block is transcribed in full in pin order. "N/U", "SPARE" and "KEY" are the page's own; a pin with no wire number is written `(none)`.

Wire colour code printed on page 50: 1 red, 2 blue, 3 yellow, 4 green, 5 white, 6 brown, 7 orange, 8 black, 9 gray, 0 no trace. The first digit is the body, the second the trace.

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
| 7 | - | KEY |
| 8 | 70 | A3J3-12 |
| 9 | 30 | A3J3-5 |
| 10 | 70 | GEN. ILL. BUSS |
| 11 | 10 | GEN. ILL. BUSS |
| 12 | 90 | A4J4-15 |
| 13 | 53 | SOL. BUSS N/U |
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
| 3 | - | SPARE |
| 4 | - | KEY |
| 5 | 70 | GEN.ILL.BUSS |
| 6 | 60 | SOL.BUSS(PLAYFIELD |
| 7 | 20 | SW.ILL. BUSS |
| 8 | 10 | GEN.ILL. BUSS |

J2, headed CABINET:

| pin | wire | name |
| --- | --- | --- |
| 1 | 38 | GEN.ILL. BUSS |
| 2 | 40 | SOL. BUSS |
| 3 | (none) | SPARE |
| 4 | (none) | SPARE GRND. |
| 5 | 41 | GEN.ILL. RET. |
| 6 | 30 | SW. AC POWER |
| 7 | 20 | AC RET. |
| 8 | (none) | KEY |
| 9 | 70 | FLIP. SW. RET. |
| 10 | 40 | PWR.LINE GND. |

## A1 insert, general illumination

| printed | drawn between |
| --- | --- |
| GEN ILL. LAMPS (16) | A2J3-11 (wire 10) and A2J3-2 (wire 50) |
| GEN ILL. (12) LAMPS | A2J3-10 (wire 70) and A2J3-1 (wire 40) |

The two are drawn apart, each with its own feed and return.

## A4 MPU - switch matrix connectors

J2 (pins 1 to 5 PLAYFIELD SW STROBE, 8 to 15 PLAYFIELD SW RETURN):

| pin | wire | name |
| --- | --- | --- |
| 1 | 51 | ST 0 |
| 2 | 93 | ST 1 |
| 3 | 52 | ST 2 |
| 4 | 53 | ST 3 |
| 5 | 31 | ST 4 |
| 6 | (none) | KEY |
| 7 | (none) | N/U |
| 8 | 54 | I 0 |
| 9 | 56 | I 1 |
| 10 | 57 | I 2 |
| 11 | 58 | I 3 |
| 12 | 60 | I 4 |
| 13 | 63 | I 5 |
| 14 | 65 | I 6 |
| 15 | 70 | I 7 |

J3 (pins 2 and 3 SW. CAB. STROBE, 9 to 16 CAB. SW. RET.):

| pin | wire | name |
| --- | --- | --- |
| 1 | 10 | SELF TEST SW. |
| 2 | 13 | ST 0 |
| 3 | 14 | ST 1 |
| 4 | (none) | KEY |
| 5 | (none) | N/U |
| 6 | (none) | N/U |
| 7 | (none) | N/U |
| 8 | (none) | N/U |
| 9 | 15 | I 0 |
| 10 | 65 | I 1 |
| 11 | 20 | I 2 |
| 12 | 21 | I 3 |
| 13 | 23 | I 4 |
| 14 | 25 | I 5 |
| 15 | 27 | I 6 |
| 16 | 30 | I 7 |

## Playfield sheet

The string is marked 5.9 VAC. A2J1-8 (wire 10) and A2J1-5 (wire 70) feed one side, A2J1-2 (wire 40) and A2J1-1 (wire 50) the other, marked RET. The sheet draws one lamp symbol and prints no lamp count.

## The playfield's 33 bulbs

The sheets give no count, so the bulbs are counted on the pictures of the [photo register](photo-register.md).

- 27 sockets stand in holes of the panel that belong to no feature lamp and no contact: four along the rear arch, three under the left rear plastic, two beside the saucer, three under the right rear plastic, two under the plastic along the right arch, five under the plastics of the left targets, four under the plastic behind the drop targets and two at each slingshot.
- Each of the three star buttons (the two of 25 and the one of 26) has a bulb beside it on the underside, which shines into the button.
- Each of the three thumper bumpers has one bulb of this string. No lamp output feeds a bumper.
