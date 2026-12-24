# Stargate: Switch Matrix Schematic Diagram, 30697 (printed pages 50-51)

Source: Stargate operation manual, scan `SG Manual.pdf` (77 PDF pages, no text layer). PDF pages 48 and 49. The numbers are wire colours: 0 black, 1 brown, 2 red, 3 orange,
4 yellow, 5 green, 6 blue, 7 violet, 8 gray, 9 white (printed page 24, "For example, 688 is a BLUE-GRAY-GRAY striped wire.").

## Strobes, from the driver board A3

| Strobe | Wire | Pin |
| --- | --- | --- |
| 0 | 400 | A3J3-9 |
| 1 | 411 | A3J3-10 |
| 2 | 422 | A3J3-11 |
| 3 | 433 | A3J3-12 |
| 4 | 444 | A3J3-13 |
| 5 | 455 | A3J3-14 |
| 6 | 466 | A3J3-6 |
| 7 | 477 | A3J3-5 |
| 8 | 700 | A3J3-4 |
| 9 | 711 | A3J3-3 |
| A | 722 | A3J3-2 |
| B | 733 | A3J3-1 |

Strobes 0 to 7 run through the diode boards 1A17 and 2A17. Strobes 8, 9, A and B run through the resistor board A13.

## Returns, to the control board A1

| Return | Wire | Pin |
| --- | --- | --- |
| 0 | 600 | A1J5-8 |
| 1 | 611 | A1J5-7 |
| 2 | 622 | A1J5-6 |
| 3 | 633 | A1J5-5 |
| 4 | 644 | A1J5-4 |
| 5 | 655 | A1J5-3 |
| 6 | 666 | A1J5-2 |
| 7 | 677 | A1J5-1 |

## Wires of single switches, as printed beside the cell

| Switch | Wire |
| --- | --- |
| SW0 | 500 |
| SW1 | 511 |
| SW2 | 5-2, the middle digit lies in the page gutter |
| SW4 | 555 |
| SW5 | 533 |
| SW6 | 577 |
| SW10 | 000 |
| SW11 | 011 |
| SW12 | 0-3, middle digit in the gutter (2 switches) |
| SW13 | 022 (2 switches) |
| SW14 | 122 |
| SW15 | 133 |
| SW16 | 166 |
| SW17 | 333 |
| SW20 | empty box, the cell prints N/U |
| SW21 | 111 |
| SW22 | 0-6, middle digit in the gutter |
| SW23 | 144 |
| SW24 | 544 |
| SW25 | 377 |
| SW26 | 311 |
| SW27 | 355 |
| SW30 | 055 |
| SW31 | 177 |
| SW32 | 0-7, middle digit in the gutter |
| SW33 | 155 |
| SW34 | 566 |
| SW35 | 300 |
| SW36 | 322 |
| SW37 | 366 |
| SWB7 | 588 |

## Cells that differ from the Switch Assignments list

- SW7 and SW20 print "N/U".
- SW21 prints "GLIDER MOTOR STOP", through connector A9J13/P13. SW25 prints "LEFT SHOOTER".
- SW80, SW90, SWA0 and SWB0 are outputs of the optical interface board 1A25 (J1 pins 8, 4, 2 and 1); SW91 is the output of 2A25
  (J1 pins 2 and 5).
- SW81 and SW82 are outputs of the sensor board 1A15 (J1 pins 2, 5 and 6). SWA1 "BALL GATE END-OF-STROKE" and SWA2 "PYRAMID
  END-OF-STROKE" are outputs of the sensor board 2A15 (J1 pins 2, 5 and 6).
- "(*)" marks switches with a .1 UFD 50 V capacitor across the contact, "(**)" the smart switches.

## Inputs beside the matrix

SLAM 544 at A1J5-11, TILT 744 at A1J5-10, TEST 777 at A1J5-9.
