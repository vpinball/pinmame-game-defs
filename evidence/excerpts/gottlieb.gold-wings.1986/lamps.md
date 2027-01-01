# Gold Wings lamps

Source: Premier Technology, "Gold Wings" instruction manual, game #707, 59 scanned pages without a text layer. Printed pages 41 and 42 (PDF pages 47 and 48), PLAYBOARD SOLENOIDS AND ILLUMINATION, E-25183, 9-OCT-86.

Wire colour code printed on the sheets: 0 black, 1 brown, 2 red, 3 orange, 4 yellow, 5 green, 6 blue, 7 violet, 8 gray, 9 white. "xxx" in a box is a wire. Unless noted, all lamps are type #44 and hang between their driver and +6 V DC (255, from A12P1-4).

| output | pin | wire | name | bulbs |
| --- | --- | --- | --- | --- |
| L3 | A3J3-C-bar | 588 | SHOOT AGAIN | 1 |
| L5 | A3J2-3 | 511 | 50,000 VERTICAL LOOP | 1 |
| L6 | A3J2-5 | 522 | 100,000 VERTICAL LOOP | 1 |
| L7 | A3J2-4 | 533 | 150,000 VERTICAL LOOP | 1 |
| L8 | A3J2-10 | 544 | 200,000 VERTICAL LOOP | 1 |
| L9 | A3J2-9 | 555 | SPECIAL VERTICAL LOOP | 1 |
| L10 | A3J2-7 | 577 | LEFT EXTRA BALL | 1 |
| L11 | A3J2-8 | 566 | RIGHT EXTRA BALL | 1 |
| L20 | A3J3-21 | 333 | ADVANCE MULTPLIER | 1 |
| L21 | A3J3-20 | 322 | "CAPTURE" (HOLE) | 1 |
| L22 | A3J3-18 | 300 | "RELEASE" (RIGHT ROLLUNDER) | 1 |
| L23 | A3J3-19 | 311 | 100,000 RIGHT ROLLUNDER | 1 |
| L24 | A3J3-9 | 344 | 500,000 SHOOTER LANE ROLLOVER | 1 |
| L25 | A3J3-10 | 355 | #1 SPOT TARGET | 1 |
| L26 | A3J3-12 | 377 | #2 SPOT TARGET | 1 |
| L27 | A3J3-11 | 366 | #3 SPOT TARGET | 1 |
| L28 | A3J3-Y | 533 | #4 SPOT TARGET | 1 |
| L29 | A3J3-X | 522 | #5 SPOT TARGET | 1 |
| L30 | A3J3-V | 500 | #6 SPOT TARGET | 1 |
| L31 | A3J3-W | 511 | #7 SPOT TARGET | 1 |
| L32 | A3J3-5 | 544 | #8 SPOT TARGET | 1 |
| L33 | A3J3-6 | 555 | 1X BONUS MULTIPLIER | 1 |
| L34 | A3J3-K | 566 | 2X BONUS MULTIPLIER | 1 |
| L35 | A3J3-7 | 577 | 4X BONUS MULTIPLIER | 1 |
| L36 | A3J4-1 | 700 | 8X BONUS MULTIPLIER | 1 |
| L37 | A3J4-2 | 711 | 1000 BONUS | 1 |
| L38 | A3J4-4 | 722 | 2000 BONUS | 1 |
| L39 | A3J4-3 | 733 | 4000 BONUS | 1 |
| L40 | A3J3-4 | 777 | 8000 BONUS | 1 |
| L41 | A3J3-3 | 755 | 16,000 BONUS | 1 |
| L42 | A3J3-T | 766 | 32,000 BONUS | 1 |
| L43 | A3J3-2 | 744 | 64,000 BONUS | 1 |
| L44 | A3J3-D | 800 | #1 TOP ROLLOVER | 1 |
| L45 | A3J3-F | 822 | #2 TOP ROLLOVER | 1 |
| L46 | A3J3-P | 866 | #3 TOP ROLLOVER | 1 |
| L47 | A3J3-M | 844 | RIGHT LOOP 50,000; LEFT LOOP "SPOT TOP ROLLOVER" | 2 |
| L51 | A3J3-N | 855 | LEFT LOOP 50,000; RIGHT LOOP "SPOT TOP ROLLOVER" | 2 |
| L48 | A3J3-E | (empty box) | (NOT USED) | 1 |
| L49 | A3J3-H | (empty box) | (NOT USED) | 1 |
| L50 | A3J3-R | (empty box) | (NOT USED) | 1 |

L48, L49 and L50 are each drawn with a lamp symbol, an empty wire box and the name (NOT USED). L20 is spelt MULTPLIER on the sheet. The pin of L43 is half filled in by the scan; the driver board's sheet prints 2.

Lamps behind transistors on the playboard (2N5879), two of type #67 each, fed from +24 V over a resistor of 4 ohm, 7 W:

| output | pin | wire | transistor | lamp wire | name | resistor and wire |
| --- | --- | --- | --- | --- | --- | --- |
| L14 | A3J3-22 | 100 | Q1 | 277 | RAMP | R8, 066 |
| L15 | A3J3-23 | 111 | Q2 | 288 | BOTTOM DOMES | R9, 055 |
| L16 | A3J3-13 | 144 | Q3 | 488 | LEFT THRUSTER | R10, no number |
| L17 | A3J3-14 | 155 | Q4 | 888 | RIGHT THRUSTER | R11, no number |
| L18 | A3J3-16 | 177 | Q5 | 088 | COCKPIT | R12, no number |
| L19 | A3J3-15 | 166 | Q6 | 077 | MISSILE | R13, no number |

Lamps of type #67 on the solenoid drivers, fed from +24 V:

| output | pin | wire | name | bulbs | resistor |
| --- | --- | --- | --- | --- | --- |
| SOLENOID 2 | A3J4-13 | 200 | VERTICAL LOOP | 2 | R14, 4 ohm 7 W, wire 888 |
| SOLENOID 5 | A3J4-6 | 211 | TOP LEFT DOMES | 2 | R15, 4 ohm 7 W |
| SOLENOID 6 | A3J4-12 | 233 | TOP RIGHT DOME | 1 | R16, 8 ohm 5 W |

Lamps of the auxiliary lamp driver 1A11 on the playboard, each output with two bulbs, fed from +6 V (255); every output uses two pins of the plug:

| output | pins | wire |
| --- | --- | --- |
| AL1 | 1A11J2-1, 6 | 811 |
| AL2 | 1A11J2-2, 7 | 822 |
| AL3 | 1A11J2-3, 8 | 833 |
| AL4 | 1A11J2-4, 9 | 844 |
| AL5 | 1A11J2-5, 10 | 855 |

AUXILIARY LAMPS MOUNTED ATOP LIGHTBOX, from a second driver 2A11, each output with two bulbs. ALL LAMPS AL11 THRU AL17 #67. They are fed from +24 V through R17, 4 ohm 10 W (677), and a normally open contact of the lightbox lamp relay A (666):

| output | pin | wire |
| --- | --- | --- |
| AL11 | 2A11J2-1 | 400 |
| AL12 | 2A11J2-2 | 411 |
| AL13 | 2A11J2-3 | 422 |
| AL14 | 2A11J2-4 | 433 |
| AL15 | 2A11J2-5 | 444 |
| AL16 | 2A11J2-6 | 455 |
| AL17 | 2A11J2-7 | 466 |

## Auxiliary lamp driver board

Printed page 43 (PDF page 49), AUX. LAMP DRIVER BOARD (1A11), E-21594, 10-15-81. A timer U5 (LM555M, R12 3K, R13 680K, C1 0.1 uF) clocks a decade counter U3 (SN7490N) through the gate U1 (7400N). The decoder U4 (SN7442N) and the inverters U2 and U6 (SN7405N) drive Q1 to Q10 (NSD-U45), one after the other. The plug 1A11P1 has +5V DC on pin 4 and ground on pin 2. Pin 1, which could stop the gate, is marked (NOT USED); R1 pulls it up. So no output of the CPU reaches the board. Sheet 42 gives both boards, 1A11 and 2A11, only +5 V (688) and ground. With the printed parts the timer's period is 0.693 x (3K + 2 x 680K) x 0.1 uF, about 0.094 s, and a round of the ten a little less than a second. On the playboard pins 1 to 5 are tied to pins 6 to 10, so AL1 to AL5 light twice in each round. Note 3: all strobed lamps are #44.

## Lamp list

Printed page 48 (PDF page 54) prints the names of the lamps again, in lower case, from L3 to L11, L20 to L47 and L51, without a difference in meaning. Notes on the drawing: "AL" lamps driven by auxiliary lamp driver. The drawing places L14 to L19, AL1 to AL5, and the lamps of solenoids 2, 5 and 6, which the list leaves out.

## Auxiliary lightbox

Printed page 52 (PDF page 58), AUXILIARY LIGHTBOX MA-889, on top of the lightbox: 14 sockets 25053 with #67 lamps (items 13 and 14), and three sockets 2913 with #44 lamps (items 10 and 11), two behind a blue and one behind a red shield. The three are the AUXILIARY ILLUMINATION of the sheet, on the wires of the playboard illumination (788, 000).
