# Lost World general illumination and the connectors that carry it

Sources: manual PDF page 42, BACKBOX WIRING DIAGRAM W-1187-3, #1119-E (A2 TRANSFORMER, A1 INSERT and MPU A4 blocks); page 43, playfield sheet W-1192-3c. Each block is transcribed in full in pin order. "N/U" and "KEY" are the page's own; a pin with no wire number is written `(none)`.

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
| GEN ILL. LAMPS (16), 5.9 V.A.C., one lamp symbol | A2J3-11 (wire 10) and A2J3-2 (wire 50) |
| GEN ILL. (14) LAMPS, one lamp symbol | A2J3-10 (wire 70) and A2J3-1 (wire 40) |

The counts are handwritten. The feeds and returns of the two symbols run to the plug without a junction, so they are two strings.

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

## Playfield sheet

The string is marked 5.9 VAC. A2J1-8 (wire 10) and A2J1-5 (wire 70) feed one side, A2J1-2 (wire 40) and A2J1-1 (wire 50) the other. The sheet draws one lamp symbol and prints no lamp count.

## The playfield's 27 bulbs

The playfield sheet gives no count, so the bulbs are counted on the pictures of the [photo register](photo-register.md).

- 20 sockets stand at round holes that belong to no feature lamp and no contact: one in the left rear corner, one at each end of the rear arch, one in the large hole at the right rear, two at the left rear, three between and beside the top lanes, two at the right rear, three along the right side of the Dragon's Den lane and one at its left, one behind the long rubber of the left side, and two under each slingshot. The wired underside shows their sockets.
- Four more stand behind the C, D, E and F targets, each in the outer end of its target's slot.
- Each of the three thumper bumpers has a bulb in its body. Its two leads come down through the two small holes beside the bumper's own opening and are soldered to the bare bus wires of the string on the wired underside.

The lamp matrix has no bumper lamp. Outputs 10 and 26, which the retained script binds to the bumpers, are printed N/U on both sheets.
