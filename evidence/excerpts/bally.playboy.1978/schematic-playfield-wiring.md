# Playboy - playfield wiring sheet: switch matrix, playfield coils, lamps and G.I.

Transcribed from `Bally_1978_Playboy_Schematics.pdf`, PDF page 8, the sheet titled "SWITCH MATRIX" / "PLAYBOY", part no. W-1192-7c (title block game "1116-E"), whose drawing is labelled "PLAYFIELD A6"; the drawing is dated 5-27-78 (drawn) with approval dates 5-30-78 and 8-10-78 in the title block. Read from native-resolution crops of the ~320 dpi scan. Every text element of the drawing is transcribed below. Wire numbers are printed beside the connector pins and are given in parentheses; the sheet's wire colour code is on the plug connectors sheet (`schematic-plug-connectors.md`). The glyph written "✱" below is the printed asterisk-like mark drawn before or above a name (note 3, AID test point).

## Switch matrix

Returns I0-I7 enter from the left, strobes ST0-ST4 leave at the bottom; the five vertical strobe lines run down to ST0 (leftmost column of switches) through ST4 (rightmost). Every matrix cell is drawn with a switch. A series diode is drawn in every cell except the ST1 column, where the switch is drawn without a diode in I0 to I6 and with one in I7. An asterisk is printed over A4J2-9 to A4J2-15 (not over A4J2-8) and over ST0 to ST4 (note 3). A cell below marked *(blank)* is drawn with a switch but carries no label.

| return | connector (wire) | ST0 | ST1 | ST2 | ST3 | ST4 |
| --- | --- | --- | --- | --- | --- | --- |
| I0 | A4J2-8 (54) | TOP "A" | *(blank)* | ✱5 KEY TARGET | SEPTEMBER TARGET | 100 PT DROP TARGET REB. |
| I1 | A4J2-9 (56) | "B" | *(blank)* | ✱4 KEY LANE | JULY TARGET | *(blank)* |
| I2 | A4J2-10 (57) | "C" | *(blank)* | ✱3 KEY LANE | JANUARY TARGET | *(blank)* |
| I3 | A4J2-11 (58) | "D" | *(blank)* | ✱2 KEY LANE | MAY TARGET | RIGHT SLINGSHOT |
| I4 | A4J2-12 (60) | (BOTTOM)"E" DROP TARGET | *(blank)* | ✱1 KEY LANE | MARCH TARGET | LEFT SLINGSHOT |
| I5 | A4J2-13 (63) | *(blank)* | *(blank)* | RIGHT OUTLANE | ROLLOVER BUTTON | BOTTOM BUMPER |
| I6 | A4J2-14 (65) | TILT | *(blank)* | LEFT OUTLANE | 5000 ARROW LANE | RIGHT BUMPER |
| I7 | A4J2-15 (70) | OUTHOLE | *(blank)* | L & R FLIP. FEEDER LANES | GROTTO KICKBACK | LEFT BUMPER |

| strobe | connector (wire) |
| --- | --- |
| ST0 | A4J2-1 (51) |
| ST1 | A4J2-2 (93) |
| ST2 | A4J2-3 (52) |
| ST3 | A4J2-4 (53) |
| ST4 | A4J2-5 (31) |

A capacitor is drawn across the cells ST2/I0, ST3/I0, ST3/I1, ST3/I2, ST3/I3, ST3/I4, ST3/I5, ST4/I5, ST4/I6 and ST4/I7 (the 5 key target; the five month targets, ST3/I0 to ST3/I4, and the rollover button, ST3/I5; and the three bumpers); no other cell carries one. In particular ST3/I6 (5000 ARROW LANE) and ST4/I0 (100 PT DROP TARGET REB.) have none. The label "(BOTTOM)"E" DROP TARGET" is printed under the I4 switch of the ST0 column; the ST0/I5 cell has no label of its own.

## Playfield coils

All coils hang from "+ 43 VDC" (wire 60, from A2J1-6, printed "60 A2J1-6"); each is drawn with a diode across it.

| coil (as printed) | return connector (wire) | notes on the drawing |
| --- | --- | --- |
| LEFT FLIPPER | A3J1-8 (40) | two windings, a diode across each; a contact drawn beside the upper winding, with no label printed (the "RIGHT FLIPPER" contact is drawn the same way); no "N.C.", "N.O." or "E.O.S." text appears on this sheet |
| RIGHT FLIPPER | A3J1-9 (70) | two windings, a diode across each; a contact drawn beside the upper winding, no label (a "60" is printed above the right flipper's supply branch) |
| OUT HOLE KICKER | A3J1-5 (95) | fed from the +43 VDC line through a fuse printed "1A. S.B."; "30" is printed after the fuse |
| GROTTO KICKBACK | A3J5-10 (74) | |
| RIGHT BUMPER | A3J5-11 (78) | |
| LEFT BUMPER | A3J5-12 (75) | |
| BOTTOM BUMPER | A3J5-9 (71) | |
| LEFT SLINGSHOT | A3J5-15 (85) | |
| DROP TARGET RESET | A3J5-13 (80) | |
| RIGHT SLINGSHOT | A3J5-14 (83) | |
| *(no label printed)* | A3J5-8 (18) | a coil with a diode, drawn beside RIGHT SLINGSHOT; no name is printed under it. Its winding is drawn open at the bottom: the lower end of the coil stops short of the horizontal lead to the lower terminal dot, while the RIGHT SLINGSHOT winding beside it joins both of its terminal dots |

The grotto kickback, bumpers, bottom bumper, slingshots, drop target reset and the unlabelled coil share the fused supply ("30", after "1A. S.B.") with the out hole kicker; the two flippers are supplied from the line before the fuse.

## Lamps

The lamp column is printed in this order, each line ending in one lamp symbol tied to the "5.4 VDC" bus (printed at the top right), except the last line. Every line is drawn with one lamp, including the N/U lines, so the drawing does not state bulb quantities. There is a blank gap in the column between the A5J1-13 line and the A5J3-26 line. Each line reads wire number, connector pin, printed lamp name.

| wire | connector and printed function |
| ---: | --- |
| 58 | A5J1-18 BONUS 1K |
| 60 | A5J1-19 BONUS 5K |
| 57 | A5J1-17 BONUS 9K |
| 56 | A5J1-23 ✱1 KEY LANE |
| 54 | A5J1-14 ✱5 KEY TARGET |
| 13 | A5J1-15 GROTTO ✱1 |
| 12 | A5J1-16 GROTTO ✱5 |
| 78 | A5J1-28 MARCH TARGET |
| 50 | A5J1-24 SEPTEMBER TARGET |
| 90 | A5J1-25 N/U |
| 91 | A5J1-26 N/U |
| 53 | A5J1-27 N/U |
| 41 | A5J1-1 BONUS 2K |
| 52 | A5J1-9 BONUS 6K |
| 51 | A5J1-8 BONUS 10K |
| 45 | A5J1-3 ✱2 KEY LANE |
| 43 | A5J1-2 GROTTO 25K |
| 32 | A5J1-10 GROTTO ✱2 |
| 34 | A5J1-7 5X BONUS |
| 25 | A5J1-6 MAY TARGET |
| 48 | A5J1-5 ROLLOVER BUTTON |
| 65 | A5J1-11 N/U |
| 35 | A5J1-4 N/U |
| 61 | A5J1-12 N/U |
| 96 | A5J1-13 JANUARY TARGET |
| | *(printed gap in the column; no entry)* |
| 38 | A5J3-26 BONUS 3K |
| 36 | A5J3-25 BONUS 7K |
| 67 | A5J3-19 BONUS 20K |
| 27 | A5J3-17 ✱3 KEY LANE |
| 25 | A5J3-16 5000 ARROW |
| 98 | A5J3-23 GROTTO ✱3 |
| 40 | A5J3-27 3X BONUS |
| 30 | A5J3-21 SPECIAL ARROW |
| 64 | A5J3-20 N/U |
| 23 | A5J3-22 S.P.S.A. |
| 72 | A5J3-24 RIGHT OUTLANE |
| 10 | A5J3-1 BONUS 1K |
| 21 | A5J3-12 BONUS 8K |
| 53 | A5J3-15 5KEYS SPECIAL |
| 20 | A5J3-11 ✱4 KEY LANE |
| 15 | A5J3-9 DROP TAR. SPECIAL |
| 13 | A5J3-13 CREDIT INDICATOR |
| 14 | A5J3-4 2X BONUS |
| 95 | A5J3-2 JULY TARGET |
| 91 | A5J3-10 E.B. ARROW |
| 56 | A5J3-18 N/U |
| 81 | A5J3-3 GROTTO ✱4 |
| 84 | A5J3-14 LEFT OUTLANE |
| 20 | A2J1-7 FEATURE LAMP BUS |

The last line, "FEATURE LAMP BUS", ends on the bus with no lamp symbol.

## G.I.

A general illumination lamp is drawn at the bottom left of the matrix, labelled "GEN. ILLUM.", between a "5.9 VAC" feed and a "RET." return:

| wire | connector | printed role |
| ---: | --- | --- |
| 10 | A2J1-8 | printed above the 5.9 VAC line |
| 70 | A2J1-5 | the line to "5.9 VAC" |
| 40 | A2J1-2 | printed above the return line |
| 50 | A2J1-1 | the line to "RET." |

## NOTES

> 1. INDICATES NOT USED
> 2. N/U = NOT USED ON PLAYFIELD
> 3. ✱ INDICATES AID TEST POINT
> 4. ALL DIODES ARE IN4004 ,(E-587-6)
> ALL CAPACITORS ARE .05 MFD. (E-586-80)

Note 1 is printed with no symbol before "INDICATES".
