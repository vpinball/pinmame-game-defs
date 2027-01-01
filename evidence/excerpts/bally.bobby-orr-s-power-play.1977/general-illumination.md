# Power Play general illumination and the connectors that carry it

Sources: schematics PDF page 7, plug sheet W-1187c (A2 TRANSFORMER, A1 INSERT and MPU A4 blocks); page 8, playfield sheet W-1192c; page 5, transformer W-1185-1c. Each block is transcribed in full in pin order. "N/U" and "KEY" are the page's own; a pin with no wire number is written `(none)`.

Wire colour code printed on page 7: 1 red, 2 blue, 3 yellow, 4 green, 5 white, 6 brown, 7 orange, 8 black, 9 gray, 0 no trace. The first digit is the body, the second the trace.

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
| 6 | 60 | SOL.BUSS(PLAYFIELD |
| 7 | 20 | SW.ILL. BUSS |
| 8 | 10 | GEN.ILL. BUSS |

Pin 1's name is printed on two lines; pin 6 prints no closing bracket.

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

W-1185-1c joins all four GEN. ILL. BUS pins of J1, J2 and J3 behind one 20 A fuse, F5, and the returns to ground.

## A1 insert, general illumination

| printed | drawn between |
| --- | --- |
| GEN. ILL. LAMPS (15), 5.9V.A.C. | A2J3-11 (wire 10) and A2J3-2 (wire 50) |
| GEN ILL. (16) LAMPS | A2J3-10 (wire 70) and A2J3-1 (wire 40) |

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

## The playfield's 25 bulbs

The sheets give no count, so the bulbs are counted on the pictures of the [photo register](photo-register.md).

- 21 sockets stand in or beside holes of the panel that belong to no feature lamp and no contact: three along the rear edge, two at the left arch and one at the right, two at the rebounds beside the top lane, one beside each upper thumper bumper, two at the plastics of the drop target banks, one at the shooter lane, one at the left upper flipper, two at the plastics of the flipper feeder lanes, two at each slingshot, and one in the large hole at the right end of the rear arch.
- Four of the ten star buttons have an unswitched bulb below them, on the same red and orange wires: the top rollover button, the center rollover button and the two post-down buttons. The bulbs of the six alley buttons are the matrix lamps 4, 20, 36 and 52.
- The three thumper bumpers have no bulb of this string. Theirs are the matrix lamps 42 and 58.
