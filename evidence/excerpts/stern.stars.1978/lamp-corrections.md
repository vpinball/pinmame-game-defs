# Stars lamp names: the factory's correction sheet

Source: *Stern 1978 Stars Manual*, PDF page 5, sheet `B-431-S-103`, `LAMP DRIVER SCHEMATIC FOR STARS SOLID STATE`, dated `9-21-77`. The page shows the right-hand side of the lamp driver schematic twice, headed `READS` and `SHOULD READ`: the three connectors with the name and the wire of every pin. Checked against the native render.

## Rows that differ

| Pin | READS | Wire | SHOULD READ | Wire |
| --- | --- | --- | --- | --- |
| J1-18 | SPECIAL WITH YELLOW STAR | BRN-B | SPECIAL WITH PURPLE STAR | BRN-B |
| J1-19 | SPECIAL WITH WHITE STAR | GREY-G | SPECIAL WITH AMBER STAR | GREY-G |
| J1-15 | STAR-YELLOW | -R- | STAR-PURPLE | -R- |
| J1-16 | STAR-AMBER | O-B | STAR-YELLOW | O-B |
| J1-1 | SPECIAL WITH PURPLE STAR | BLU-R | SPECIAL WITH GREEN STAR | BLU-R |
| J1-10 | SPECIAL WITH GREEN STAR | G-R | SPECIAL WITH WHITE STAR | B-W |
| J3-26 | SPECIAL WITH AMBER STAR | -B- | SPECIAL WITH YELLOW STAR | -B- |
| J3-23 | STAR-PURPLE | O-R | STAR-GREEN | O-R |
| J3-1 | STAR-GREEN | B-W | STAR-WHITE | G-R |
| J3-3 | STAR-WHITE | BRN-R | STAR-AMBER | BRN-R |

Every other row of J1, J2 and J3 is the same on both halves and the same as in the [full table](lamps.md). The corrected half still exchanges the last pair: it gives J1-10 the name `SPECIAL WITH WHITE STAR` and J3-1 the name `STAR-WHITE`. The machine has them the other way round (see below). The wires of these two rows, black-white on J1-10 and green-red on J3-1, are right on the corrected half.

## Order of the pins on the sheet

- J1, `TO PLAYFIELD`: 18, 19, 17, 23, 14, 15, 16, 28, 24, 25, 26, 27, 1, 9, 8, 3, 2, 10, 7, 6, 5, 11, 13, 4, 12.
- J2, `TO BACK BOX`: 21, 13, 22, 16, 14, 8, 12, 23, 20, 15, 11, 6, 2, 9, 4, 5, 3, 10, 7, 1.
- J3, `TO PLAYFIELD`: 26, 25, 19, 17, 16, 23, 27, 21, 20, 22, 24, 1, 12, 15, 11, 9, 3, 4, 2, 10, 18, 13, 14.

## What settles each lamp

A star target lights its star; with all five lit, a special lamp moves from star to star, and a hit on the target beside it pays the special. The program therefore says which lamp belongs to which target ([five runs](special-award.md)). The star insert beside each target is coloured, as can be seen on [photographs](playfield-photographs.md).

| Lamp | Pin | Program | Star insert beside the target | Corrected half | Name in the definition |
| ---: | --- | --- | --- | --- | --- |
| 6 | J1-15 | star of target 24 | purple | STAR-PURPLE | Star-Purple |
| 38 | J3-23 | star of target 23 | green | STAR-GREEN | Star-Green |
| 7 | J1-16 | star of target 22 | yellow | STAR-YELLOW | Star-Yellow |
| 22 | J1-10 | star of target 21 | white | SPECIAL WITH WHITE STAR | Star-White |
| 54 | J3-3 | star of target 20 | amber | STAR-AMBER | Star-Amber |
| 1 | J1-18 | special at target 24 | purple | SPECIAL WITH PURPLE STAR | Special With Purple Star |
| 17 | J1-1 | special at target 23 | green | SPECIAL WITH GREEN STAR | Special With Green Star |
| 33 | J3-26 | special at target 22 | yellow | SPECIAL WITH YELLOW STAR | Special With Yellow Star |
| 49 | J3-1 | special at target 21 | white | STAR-WHITE | Special With White Star |
| 2 | J1-19 | special at target 20 | amber | SPECIAL WITH AMBER STAR | Special With Amber Star |

No name rests on the corrected sheet alone. The two wire colours of J1-10 and J3-1 are those of the photographed connectors.
