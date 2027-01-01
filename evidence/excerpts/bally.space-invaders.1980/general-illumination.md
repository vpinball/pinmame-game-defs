# Space Invaders general illumination and the connectors that carry it

Sources: the English manual with schematics on yellow pages, PDF page 48, plug connector sheet W-1187-19c (A2 TRANSFORMER, A1 INSERT and MPU A4 blocks); page 44, playfield sheet W-1192-19c. Each block is transcribed in full in pin order. "N/U" and "KEY" are the page's own; a pin with no wire number is written `(none)`.

Wire colour code printed on page 48: 1 red, 2 blue, 3 yellow, 4 green, 5 white, 6 brown, 7 orange, 8 black, 9 gray, 0 no trace. The first digit is the body, the second the trace.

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
| 6 | 60 | SOL.BUSS(PLAYFIELD |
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

Both counts are blank. The sheet joins the two feeds (wires 10 and 70) and the two returns (wires 50 and 40) with dots, so the two lamp symbols are one string with two pairs of pins.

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

## The playfield's 34 bulbs

The sheets give no count, so the bulbs are counted on the pictures of the [photo register](photo-register.md) and on five pictures of two wired playfields, `pinside-market-37232-108`, `-109`, `-110` and `-113` (a populated panel that was never installed) and `pinside-market-223924-154` (a used machine).

- 21 sockets stand at round holes that belong to no feature lamp and no contact: one in each rear corner, five along the left edge, five beside the clone chamber lane, two at the right rear, one under the plastic of the drop targets, three along the spinner lane, one behind the single drop target and one on each side of the hoop. The wired panels show a socket at each.
- Four more stand at openings with another purpose or shape: in the slot of the 50-point contact at the right wall, in the outer end of a contact slot of each slingshot, and in the large hole at the right rear.
- Two bulbs stand beside the hoop's two star rollover buttons and light them.
- Each of the four passive top bumpers and the three thumper bumpers has a bulb in its body, whose leads are soldered to the bare bus wires of the string below. The lamp matrix has no bumper lamp.
