# Strange Science cabinet wiring

Source: operating manual PDF page 53, cabinet sheet (M051-00E35-A083), checked against the connectors CJ-3 and CJ-7 on PDF page 55.

| part | strobe side | return side |
| --- | --- | --- |
| CREDIT RESET | ST0, CJ3-15, wire 13 | I5, CJ3-5, wire 30 |
| LEFT BUTTON | ST0, CJ3-15, wire 13 | I4, CJ3-6, wire 97 |
| RIGHT BUTTON | ST0, CJ3-15, wire 13 | printed I7, CJ3-4, wire 21 |
| RIGHT COIN | ST1, CJ3-14, wire 14 | I0, CJ3-10, wire 15 |
| LEFT COIN | ST1, CJ3-14, wire 14 | I1, CJ3-9, wire 82 |
| MIDDLE COIN (EUROPE ONLY) | ST1, CJ3-14, wire 14 | I2, CJ3-8, wire 20 |
| SLAM SW. | ST1, CJ3-14, wire 14 | I5, CJ3-5, wire 30 |
| TILT PLUMB BOB and TILT ROLL CAGE, in parallel, capacitor C1 .05 | ST1, CJ3-14, wire 14 | I6, CJ3-4, wire 27 |
| TEST SW. | CJ3-1, wire 10 | PJ2-5, wire 70, TEST SW RETURN |
| LEFT FLIPPER SW | CJ7-7, wire 20 | PJ2-5, wire 70 |
| RIGHT FLIPPER SW | CJ7-8, wire 10 | PJ2-5, wire 70 |

- The right button is misprinted. Its pin CJ3-4 is I6, wire 27, on this sheet at the tilt and on PDF page 55. The matrix sheet has the button at ST0/I6, number 7, and the ROM's switch test shows RIGHT BUTTON there. Wire 21 is I3.
- The left coin's I1 has wire 82 here. The keyboard table on the same sheet and PDF page 55 print 65 for CJ3-9.

All contacts are drawn open.

## Keypad

The keypad hangs on the same strobes and returns: ST2 is CJ3-13, wire 74, ST3 CJ3-12, wire 35, I3 CJ3-7, wire 21.

|  | I0 | I1 | I2 | I3 |
| --- | --- | --- | --- | --- |
| ST0 | ENTER | 0 | KBD/CLR | GAME |
| ST1 | 3 | 2 | 1 | A |
| ST2 | 6 | 5 | 4 | B |
| ST3 | 9 | 8 | 7 | C |

So it closes the positions 1-4, 9-12, 17-20 and 25-28 of the matrix.
