# Eight Ball - playfield diagram: switch matrix, playfield coils, lamps and G.I.

Transcribed from `Bally_1977_Eight_Ball_Schematic_Diagram_paginated_but_not_split_into_halves.pdf`, PDF page 7, "PLAYFIELD DIAGRAM", part no. W-1186-3c, "8-BALL 1118-E", sheet 2 of 3, whose drawing is labelled "PLAYFIELD A6", read from the 300 ppi scan. Every text element of the drawing is transcribed. Wire numbers are in parentheses; the colour code is on the back box diagram (`schematic-backbox-diagram.md`).

## Switch matrix

Returns I0 to I7 enter from the left; the strobe lines ST0 (leftmost switch column) to ST4 run down to the connector pins below. Every cell is drawn with a switch, shown open. † marks a .05 MFD capacitor drawn across the switch (its value is not printed on ST2/I5). ‡ marks a cell drawn with two parallel switches. A series diode is drawn in every ST0, ST2, ST3 and ST4 cell except ST4/I2, and in the ST1 column only at I7. The ST0 column prints its names left of or below its cells; I3 and I4 carry only their diode numbers.

| return | connector (wire) | ST0 | ST1 | ST2 | ST3 | ST4 |
| --- | --- | --- | --- | --- | --- | --- |
| I0 | A4J28 (54) | CR 2, SCORE 10 (3) REBOUND | COIN 3 | SPINNER | TARGET 8-BALL † | RIGHT OUT-LANE |
| I1 | A4J2-9 (56) | CR4, SCORE 500 ROUND TARGET | COIN 1 | N/U | TARGET 7/15 | LEFT KICKER RETURN |
| I2 | A4J2-10 (57) | CR8, ALLEY ROLL-OVER † | COIN 2 | N/U | TARGET 6/14 † | N/U (no diode) |
| I3 | A4J2-11 (58) | CR9 | N/U | N/U | TARGET 5/13 † | RIGHT SLINGSHOT ‡ |
| I4 | A4J2-12 (60) | CR13 | N/U | N/U | TARGET 4/12 | LEFT SLINGSHOT ‡ |
| I5 | A4J2-13 (63) | CR 14, PLAYER UP SCORE SET | N/U | N/U † | TARGET 3/11, and below it RIGHT SPINNER | BOTTOM BUMPER † |
| I6 | A4J2-14 (65) | CR 18, TILT | N/U | N/U | TARGET 2/10 | RIGHT BUMPER † |
| I7 | A4J2-15 (70) | CR 19, OUTHOLE | SLAM | N/U | TARGET 1/9 | LEFT BUMPER † |

| strobe | connector (wire) |
| --- | --- |
| ST0 | A4J2-1 (51) |
| ST1 | A4J2-2 (93), printed N/U |
| ST2 | A4J2-3 (52) |
| ST3 | A4J2-4 (53) |
| ST4 | A4J2-5 (31) |

"A4J28" for I0 is printed without its hyphen (A4J2-8). "RIGHT SPINNER" under TARGET 3/11 names nothing else in the manual, which has one spinner.

## Playfield coils

All coils hang from "+ 43 VDC", A2J1-6 (30); each has a diode across it.

| ref | coil as printed | return connector (wire) | drawing |
| --- | --- | --- | --- |
| L1 | LEFT FLIPPER | A3J1-8 (40) | two windings with CR1 and CR2, and a contact drawn across the lower one |
| L2 | RIGHT FLIPPER | A3J1-9 (70) | two windings with CR3 and CR4, and a contact drawn across the lower one |
| L3 | OUTHOLE BALL EJECT | A3J1-5 (63) | CR5 |
| L4 | LEFT KICKER | A3J5-10 (74) | CR6 |
| L5 | LEFT BUMPER | A3J5-11 (78) | CR7 |
| L6 | RIGHT BUMPER | A3J5-12 (75) | CR8 |
| L7 | BOTTOM BUMPER | A3J5-9 (71) | CR9 |
| L8 | SLINGSHOT | A3J5-15 (85) | a diode without a number |
| *(blank)* | N/U | A3J5-13 (80) | two coils in parallel, a diode across each |
| L10 | RIGHT SLINGSHOT | A3J5-14 (83) | CR12 |
| L11 | N/U | A3J5-8 (18) | CR13 |

## Lamps

Every line is drawn with one lamp to the 5.4 VDC bus, the NOTE 1 lines included, so the drawing states no bulb quantities. All connectors are on A5. "A5J1-20 KEY" is printed after the A5J1-13 line, without a wire or lamp.

| wire | connector | printed function |
| ---: | --- | --- |
| 58 | A5J1-18 | 1 BALL |
| 60 | A5J1-19 | 5 BALL |
| 57 | A5J1-17 | 9 BALL |
| 56 | A5J1-23 | 13 BALL |
| 54 | A5J1-14 | ALLEY 1 |
| 13 | A5J1-15 | ALLEY 5 |
| 12 | A5J1-16 | Δ 1 |
| 78 | A5J1-28 | Δ 5 |
| 50 | A5J1-24 | Δ 9 |
| 90 | A5J1-25 | Δ 13 |
| 91 | A5J1-26 | NOTE 1 |
| 53 | A5J1-27 | SUPER BONUS |
| 41 | A5J1-1 | 2 BALL |
| 52 | A5J1-9 | 6 BALL |
| 51 | A5J1-8 | 10 BALL |
| 45 | A5J1-3 | 14 BALL |
| 43 | A5J1-2 | ALLEY 2 |
| 32 | A5J1-10 | ALLEY 6 |
| 34 | A5J1-7 | Δ 2 |
| 25 | A5J1-6 | Δ 6 |
| 48 | A5J1-5 | Δ 10 |
| 65 | A5J1-11 | Δ 14 |
| 35 | A5J1-4 | NOTE 1 |
| 61 | A5J1-12 | 5X |
| 96 | A5J1-13 | Δ 7 |
| 38 | A5J3-26 | 3 BALL |
| 36 | A5J3-25 | 7 BALL |
| 67 | A5J3-19 | 11 BALL |
| 27 | A5J3-17 | 15 BALL |
| 25 | A5J3-16 | ALLEY 3 |
| 98 | A5J3-23 | OUTLANE SPECIAL |
| 40 | A5J3-27 | Δ 3 |
| 30 | A5J3-21 | Δ 11 |
| 64 | A5J3-20 | Δ 15 |
| 23 | A5J3-22 | SPNR. & RETRN. ARRW. |
| 72 | A5J3-24 | 3X |
| 10 | A5J3-1 | 4 BALL |
| 21 | A5J3-12 | 8 BALL |
| 53 | A5J3-15 | 12 BALL |
| 20 | A5J3-11 | LEFT ARROW |
| 15 | A5J3-9 | ALLEY 4 |
| 13 | A5J3-13 | CREDIT IND. |
| 14 | A5J3-4 | Δ 4 |
| 95 | A5J3-2 | Δ 8 |
| 91 | A5J3-10 | Δ 12 |
| 56 | A5J3-18 | RIGHT ARROW |
| 81 | A5J3-3 | S.P.S.A. |
| 84 | A5J3-14 | 2X |
| 20 | A2J1-7 | FEATURE LAMP BUS (the bus itself, no lamp) |

## G.I.

One lamp symbol, "GEN. ILLUM.", between 5.9 VAC on A2J1-8 (10) and A2J1-5 (70) and the return "RET." on A2J1-2 (40) and A2J1-1 (50). No driver is drawn in the circuit.

## NOTES

> 1. INDICATES NOT USED
> 2. N/U = NOT USED ON PLAYFIELD
> 3. \* INDICATES AID TEST POINT
> 4. Δ INDICATES RACKED BALL
