# Switch matrix and switch list

Source: *Tee'd Off* instruction manual, game #736, Premier Technology 1993 (Scribd document 597816623, 60 page pictures of 904 x 1169 pixels; each picture holds one or two printed pages). The list is on printed page 65 (picture 47), the schematic, drawing 29853, on printed page 51 (picture 39).

## Lines

| Strobe | Plug A3J3 pin | Wire |
| --- | --- | --- |
| 0 | 9 | 400 |
| 1 | 10 | 411 |
| 2 | 11 | 422 |
| 3 | 12 | 433 |
| 4 | 13 | 444 |
| 5 | 14 | 455 |
| 6 | 6 | 466 |
| 7 | 5 | 477 |
| 8 | 4 | 700 |
| 9 | 3 | 711 |
| A | 2 | 722 |
| B | 1 | 733 |

| Return | Plug A1J5 pin | Wire |
| --- | --- | --- |
| 0 | 8 | 600 |
| 1 | 7 | 611 |
| 2 | 6 | 622 |
| 3 | 5 | 633 |
| 4 | 4 | 644 |
| 5 | 3 | 655 |
| 6 | 2 | 666 |
| 7 | 1 | 677 |

Strobes 0 to 3 pass the diode board 1A17. Strobes 4 and 5 go over plug A9P9/J9, pins 1 and 2, to the spin unit, whose returns use pins 3 to 8 and which carries the two diodes. Strobes 8 to B pass the resistor board A13. Printed beside the matrix: slam switch 544, A1J5-11; test switch 777, pin 9; tilt switch 744, pin 10. Title block: "SWITCH MATRIX SCHEMATIC DIAGRAM", #736, RLM 03-22-93, 29853.

Notes printed on the sheet: all switch diodes are type 1N4148; all resistors are 220 ohms, 5 %, 1/4 watt; (*) denotes a .1 µF 50 V capacitor across the switch when used; (**) denotes a smart switch when used.

Every plain contact is drawn open. The two kicking rubbers 11 and 12 carry "(2)", the four bullseye contacts 21, 22, 31 and 32 "(4)". The cells 80 and 90 show an opto board, plug 1A25J2 and 2A25J2; 81 and 82 show the sensor board A15. The drop targets share plug A9J7/P7. Cell B4 is titled "RIGHT OUTSIDE ROLLOVER", cells 23 "HOLE" and 34 "SHOOTER LANE ROLLOVER".

## Cells

An asterisk marks the list's "SMART SWITCH". The wire is the one printed in the cell of the schematic; a blank means that it was not read with certainty or is not printed (the cells of 13, 14, 21 and 32 are blurred). The public address is the printed number, with A and B counted as 10 and 11.

| Printed | Public | Assignment | Part number | Cell wire |
| --- | --- | --- | --- | --- |
| 0 | 0 | LEFT COIN CHUTE (#1) | P/O FRONT DOOR | 500 |
| 1 | 1 | RIGHT COIN CHUTE (#2) | P/O FRONT DOOR | 511 |
| 2 | 2 | CENTER COIN CHUTE (#3) | P/O FRONT DOOR | 522 |
| 3 | 3 | COIN CHUTE (#4) | P/O ELECTRONIC DOOR |  |
| 4 | 4 | START (CREDIT) BUTTON | 18092 | 555 |
| 5 | 5 | TOURNAMENT | XO-1193 | 533 |
| 6 | 6 | FRONT DOOR (SERVICE) | 29305 | 577 |
| 7 | 7 | DROP TARGET #1 | 25896 | 711 |
| 10 | 10 | POP BUMPER * | 29819 | 077 |
| 11 | 11 | LEFT KICKING RUBBER(2) | 27702 | 022 |
| 12 | 12 | RIGHT KICKING RUBBER(2) | 27702 | 033 |
| 13 | 13 | TOP KICKING RUBBER | 27702 |  |
| 14 | 14 | TROUGH | 29346 |  |
| 15 | 15 | (NOT USED) |  |  |
| 16 | 16 | TOP UPKICKER | 27667A | 311 |
| 17 | 17 | DROP TARGET #3 | 25896 | 722 |
| 20 | 20 | (NOT USED) |  |  |
| 21 | 21 | LEFT BULLSEYE (INNER) | P/O 27544 |  |
| 22 | 22 | RIGHT BULLSEYE (INNER) | P/O 27544 | 188 |
| 23 | 23 | HOLE | 28080 | 166 |
| 24 | 24 | OUTHOLE | 26927 | 566 |
| 25 | 25 | (NOT USED) |  |  |
| 26 | 26 | CENTER UPKICKER | 27667A | 322 |
| 27 | 27 | DROP TARGET #4 | 25897 | 733 |
| 30 | 30 | (NOT USED) |  |  |
| 31 | 31 | LEFT BULLSEYE (OUTER) | P/O 27544 | 111 |
| 32 | 32 | RIGHT BULLSEYE (OUTER) | P/O 27544 |  |
| 33 | 33 | CENTER ROLLOVER | 27764 |  |
| 34 | 34 | SHOOTER LANE ROLLOVER | 25824 | 755 |
| 35 | 35 | (NOT USED) |  |  |
| 36 | 36 | BOTTOM UPKICKER | 27667A | 333 |
| 37 | 37 | DROP TARGET #5 | 25895 | 744 |
| 40 | 40 | SPIN UNIT "G" | P/O 29871 |  |
| 41 | 41 | SPIN UNIT "O" | P/O 29871 |  |
| 42 | 42 | SPIN UNIT "P" | P/O 29871 |  |
| 43 | 43 | SPIN UNIT "H" | P/O 29871 |  |
| 44 | 44 | SPIN UNIT "E" | P/O 29871 |  |
| 45 | 45 | SPIN UNIT "R" | P/O 29871 |  |
| 46 | 46 | (NOT USED) |  |  |
| 47 | 47 | (NOT USED) |  |  |
| 50 | 50 | SPIN UNIT "G" | P/O 29871 |  |
| 51 | 51 | SPIN UNIT "O" | P/O 29871 |  |
| 52 | 52 | SPIN UNIT "P" | P/O 29871 |  |
| 53 | 53 | SPIN UNIT "H" | P/O 29871 |  |
| 54 | 54 | SPIN UNIT "E" | P/O 29871 |  |
| 55 | 55 | SPIN UNIT "R" | P/O 29871 |  |
| 56 | 56 | (NOT USED) |  |  |
| 57 | 57 | (NOT USED) |  |  |
| 60 | 60 | (NOT USED) |  |  |
| 61 | 61 | (NOT USED) |  |  |
| 62 | 62 | (NOT USED) |  |  |
| 63 | 63 | (NOT USED) |  |  |
| 64 | 64 | (NOT USED) |  |  |
| 65 | 65 | (NOT USED) |  |  |
| 66 | 66 | (NOT USED) |  |  |
| 67 | 67 | (NOT USED) |  |  |
| 70 | 70 | (NOT USED) |  |  |
| 71 | 71 | (NOT USED) |  |  |
| 72 | 72 | (NOT USED) |  |  |
| 73 | 73 | (NOT USED) |  |  |
| 74 | 74 | (NOT USED) |  |  |
| 75 | 75 | (NOT USED) |  |  |
| 76 | 76 | (NOT USED) |  |  |
| 77 | 77 | (NOT USED) |  |  |
| 80 | 80 | RIGHT RAMP (OPTICAL INTERFACE) | MA-1558 |  |
| 81 | 81 | LEFT FLIPPER (SENSOR BOARD A15) | P/O MA-1334 |  |
| 82 | 82 | RIGHT FLIPPER (SENSOR BOARD A15) | P/O MA-1334 |  |
| 83 | 83 | TOP LEFT SPOT TARGET, NARROW, WHITE * | 29104Z |  |
| 84 | 84 | LEFT OUTSIDE ROLLOVER * | 28625 |  |
| 85 | 85 | (NOT USED) |  |  |
| 86 | 86 | (NOT USED) |  |  |
| 87 | 87 | (NOT USED) |  |  |
| 90 | 90 | RIGHT LANE (OPTICAL INTERFACE) | MA-1558 |  |
| 91 | 91 | BOTTOM LEFT SPOT TARGET #1, GREEN * | 29099S |  |
| 92 | 92 | RIGHT CENTER SPOT TARGET #1, RED * | 29099U |  |
| 93 | 93 | TOP RIGHT SPOT TARGET, YELLOW * | 29099T |  |
| 94 | 94 | LEFT RETURN ROLLOVER * | 28625 |  |
| 95 | 95 | (NOT USED) |  |  |
| 96 | 96 | (NOT USED) |  |  |
| 97 | 97 | (NOT USED) |  |  |
| A0 | 100 | (NOT USED) |  |  |
| A1 | 101 | BOTTOM LEFT SPOT TARGET #2, YELLOW | 29099T |  |
| A2 | 102 | RIGHT CENTER SPOT TARGET #2, RED | 29099U |  |
| A3 | 103 | LEFT CENTER SPOT TARGET, YELLOW | 29099T |  |
| A4 | 104 | RIGHT RETURN ROLLOVER | 28625 |  |
| A5 | 105 | (NOT USED) |  |  |
| A6 | 106 | (NOT USED) |  |  |
| A7 | 107 | (NOT USED) |  |  |
| B0 | 110 | (NOT USED) |  |  |
| B1 | 111 | BOTTOM LEFT SPOT TARGET #3, BLUE * | 29099W |  |
| B2 | 112 | RIGHT CENTER SPOT TARGET #3, RED * | 29099U |  |
| B3 | 113 | LEFT SIDE ROLLOVER * | 28625 |  |
| B4 | 114 | RIGHT SIDE ROLLOVER * | 28625 |  |
| B5 | 115 | (NOT USED) |  |  |
| B6 | 116 | (NOT USED) |  |  |
| B7 | 117 | (NOT USED) |  |  |

Below the list: a schematic of the rollover type smart switch, a piezo film that drives a transistor 2N7002 with a diode DL4148 between strobe and return, and "DO NOT ADJUST WIDE BEAM, SEE PAGE 22".

The location drawing on the same page prints the numbers at the parts. It prints 15, 25 and 35 where the list has the upkickers 16, 26 and 36, and at the right center targets "82, A2, 92" for B2, A2 and 92. "80" stands on the channel of the right ramp behind the billboard, without a leader and without a drawn part; "90" stands at the right edge of the lane, also without a leader.
