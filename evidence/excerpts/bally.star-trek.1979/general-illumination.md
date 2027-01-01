# Star Trek general illumination and the connectors that carry it

Sources: schematics PDF page 8, plug sheet W-1187-9c, model 1148-E, drawn 9-13-78, approved 11-16-78 (A2 TRANSFORMER, A1 INSERT and MPU A4 blocks); page 9, playfield sheet W-1192-9c; page 5, transformer W-1185-4. Each block is transcribed in full in pin order. "N/U", "SPARE" and "KEY" are the page's own; a pin with no wire number is written `(none)`.

Wire colour code printed on page 8: 1 red, 2 blue, 3 yellow, 4 green, 5 white, 6 brown, 7 orange, 8 black, 9 gray, 0 no trace. The first digit is the body, the second the trace.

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
| 8 | 70 | A3J3-12 |
| 9 | 30 | A3J3-5 |
| 10 | 70 | GEN. ILL. BUSS |
| 11 | 10 | GEN.ILL. BUSS |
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
| 3 | (none) | SPARE |
| 4 | (none) | KEY |
| 5 | 70 | GEN.ILL. BUSS |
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
| 6 | 30 | SW.AC POWER |
| 7 | 20 | AC RET. |
| 8 | (none) | KEY |
| 9 | 70 | FLIP. SW. RET. |
| 10 | 40 | PWR.LINE GND. |

## A1 insert, general illumination

| printed | drawn between |
| --- | --- |
| GEN ILL. LAMPS (14) | A2J3-11 (wire 10) and A2J3-2 (wire 50) |
| GEN ILL. (13) LAMPS | A2J3-10 (wire 70) and A2J3-1 (wire 40) |

The two are drawn apart, each with its own feed and return.

## A4 MPU - switch matrix connectors

J2 (pins 1 to 5 PLAYFIELD SW STROBE, 8 to 15 PLAYFIELD SW RETURN):

| pin | wire | name |
| --- | --- | --- |
| 1 | 51 | ST0 |
| 2 | (none) | ST1 |
| 3 | 52 | ST2 |
| 4 | 53 | ST3 |
| 5 | 31 | ST4 |
| 6 | (none) | KEY |
| 7 | (none) | N/U |
| 8 | 54 | I0 |
| 9 | 56 | I1 |
| 10 | 57 | I2 |
| 11 | 58 | I3 |
| 12 | 60 | I4 |
| 13 | 63 | I5 |
| 14 | 65 | I6 |
| 15 | 70 | I7 |

J3 (pins 2 and 3 SW. CAB. STROBE, 9 to 16 CAB. SW. RET.):

| pin | wire | name |
| --- | --- | --- |
| 1 | 10 | SELF TEST SW. |
| 2 | 13 | ST0 |
| 3 | 14 | ST1 |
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
| 16 | 30 | I7 |

## Playfield sheet

The string is marked 5.9 VAC. A2J1-8 (wire 10) and A2J1-5 (wire 70) feed one side, A2J1-2 (wire 40) and A2J1-1 (wire 50) the other, marked RET. The sheet draws one lamp symbol and prints no lamp count.

## The playfield's 26 bulbs

The sheets give no count, so the bulbs are counted on the pictures of the [photo register](photo-register.md).

- 20 sockets stand in holes of the panel that belong to no feature lamp and no contact: five along the rear edge with the two corners, two beside the rear lanes, two at the saucer's plastics, one at the left upper plastic, two at the shooter lane, two behind the drop targets, one at each lower plastic and two at each slingshot.
- One socket stands in the rear end of the top left target's slot, behind the target. The red and the cream wire of the string run to it.
- Each of the two star buttons (22, 18) has a bulb beside it on the underside, which shines into the button.
- Each of the three thumper bumpers has one bulb of this string. No lamp output feeds a bumper.
