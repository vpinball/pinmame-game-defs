# Stars lamp harness

Source: *Stern 1978 Stars Manual*, PDF pages 27, 28 and 30, checked against the native renders. These sheets print the names before the factory's [correction of the star colours](lamp-corrections.md).

## Connectors of the lamp driver board, PDF page 27, sheet `12B-185-1`

`[blank]` is an empty cell. `N.U.` is printed.

| Pin | J1 | J2 | J3 |
| ---: | --- | --- | --- |
| 1 | S/W PUR ★ | P.UP4 | STAR-GREEN |
| 2 | 10K BONUS | P.UP3 | [blank] |
| 3 | 6K BONUS | N.U. | STAR-WHITE |
| 4 | [blank] | N.U. | [blank] |
| 5 | L&R RET. LANE | N.U. | [blank] |
| 6 | L&R OUT LANE | PLAYER#3 | [blank] |
| 7 | [blank] | PLAYER#4 | [blank] |
| 8 | 2K BONUS | MATCH | [blank] |
| 9 | [blank] | N.U. | [blank] |
| 10 | S/W G ★ | TILT | [blank] |
| 11 | T.B. FEA. | GAME OVER | 8K BONUS |
| 12 | 400 #2 SPINNER | N.U. | [blank] |
| 13 | [blank] | N.U. | 7000 LEFT |
| 14 | 9K BONUS | P UP1 | TRIPLE BONUS |
| 15 | STAR-YELLOW | P UP2 | 4K BONUS |
| 16 | STAR-AMBER | PLAYER#1 | [blank] |
| 17 | 1K BONUS | N.U. | 7K BONUS |
| 18 | S/W Y ★ | KEY | SP. FEATURE |
| 19 | S/W W ★ | N.U. | 3K BONUS |
| 20 | [blank] | PLAYER#2 | WOW FEATURE |
| 21 | [blank] | N.U. | [blank] |
| 22 | [blank] | BALL IN PLAY | 7000 RIGHT |
| 23 | 5K BONUS | HI SCORE | STAR-PURPLE |
| 24 | [blank] | | DOUBLE BONUS |
| 25 | D.B. FEATURE | | [blank] |
| 26 | SPSA | | S/W A ★ |
| 27 | 400 #1 SPINNER | | [blank] |
| 28 | 2) ADV. BONUS | | [blank] |

## Playfield lamps, PDF page 30, sheet `12B-185-2`, `WIRING DIAGRAM FOR STARS`, dated `1-19-78`

| Wire | A5J1 | A5J3 | Name |
| --- | ---: | ---: | --- |
| BLU-Y | 28 | | 2) ADVANCE BONUS |
| R-Y | | 24 | DOUBLE BONUS |
| BRN-O | 25 | | DOUBLE BONUS FEATURE |
| B-Y | 6 | | LEFT & RIGHT OUT LANE |
| BLU-O | 5 | | LEF & RIGHT RETURN LANE |
| G-W | 26 | | SAME PLAYER SHOOTS AGAIN |
| R-BLU | | 18 | SPECIAL FEATURE |
| -B- | | 26 | SPECIAL WITH AMBER STAR |
| G-R | 10 | | SPECIAL WITH GREEN STAR |
| BLU-R | 1 | | SPECIAL WITH PURPLE STAR |
| GREY-G | 19 | | SPECIAL WITH WHITE STAR |
| BRN-B | 18 | | SPECIAL WITH YELLOW STAR |
| O-B | 16 | | STAR-AMBER |
| B-W | | 1 | STAR-GREEN |
| O-R | | 23 | STAR-PURPLE |
| BRN-R | | 3 | STAR-WHITE |
| -R- | 15 | | STAR-YELLOW |
| PUR-W | | 14 | TRIPLE BONUS |
| B-O | 11 | | TRIPLE BONUS FEATURE |
| PUR-B | | 20 | WOW FEATURE |
| PURPLE | 17 | | 1K BONUS |
| G-B | 8 | | 2K BONUS |
| Y-G | | 19 | 3K BONUS |
| GREY-Y | | 15 | 4K BONUS |
| BLU-W | 23 | | 5K BONUS |
| R-G | 3 | | 6K BONUS |
| Y-W | | 17 | 7K BONUS |
| W-GREY | | 11 | 8K BONUS |
| R-B | 14 | | 9K BONUS |
| GREY-O | 2 | | 10K BONUS |
| BRN-BLU | 27 | | 400 #1 SPINNER |
| G-Y | 12 | | 400 #2 SPINNER |
| Y-B | | 13 | 7000 LEFT |
| PUR-Y | | 22 | 7000 RIGHT |

Below these 34 rows the form's remaining lamp lines are drawn without wire, pin or name. The common return is `A2J1-7 (BLU) FEATURE LAMP BUS`.

## Back-box lamps, PDF page 28, box `A1 INSERT`

The box draws its lamps at 5.4/5.7 VDC, with these names in this order: `A5J2-14` P.UP1, `-15` P.UP2, `-2` P.UP3, `-1` P.UP4, one line without a name, `-11` GAME OVER, `-10` TILT, `-16` PLAYER#1, `-20` #2, `-6` #3, `-7` #4, `-23` HIGH SCORE, `-8` MATCH, `-22` BALL IN PLAY, and further lines without a name. That makes 13 named circuits.

## Outputs without a load

The [decoder table](lamps.md) leaves 21 connector pins without a name. Thirteen are the only pin of their output: J1-24, J1-9, J1-7, J3-25, J3-16, J3-27, J1-13, J3-21, J3-12, J3-9, J3-4, J3-2 and J3-10 (public 9, 18, 23, 34, 37, 39, 40, 41, 50, 53, 55, 56 and 57). Seven are second pins on J2: 21, 13, 12, 9, 4, 5 and 3, all printed `N.U.` above. The last is J1-4, the second pin of the MATCH output.

- The harness list of the playfield names none of the fourteen J1 and J3 pins.
- They are empty on the photographed connectors of an original machine ([photographs](playfield-photographs.md)).
- The board has 40 inserts and two lit rollover buttons. The 34 named circuits account for every one of them, so no insert is left for another output.
- The light panel of the back box has a bulb for each of its 13 named circuits and none besides the general illumination.

The thirteen outputs and the eight second pins therefore drive nothing on this machine.
