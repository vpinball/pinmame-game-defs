# Raven lamps on the playboard

Source: Premier Technology, "Raven" instruction manual, game #702, 59 scanned pages without a text layer. Printed pages 41 and 42 (PDF pages 47 and 48), PLAYBOARD SOLENOIDS AND ILLUMINATION, E-24877, 9 DEC 85.

Wire colour code printed on the sheets: 0 black, 1 brown, 2 red, 3 orange, 4 yellow, 5 green, 6 blue, 7 violet, 8 gray, 9 white. "xxx" in a box is a wire. Unless noted, all lamps are type #44 and hang between their driver and +6 V DC (255, from A12P1-4).

| output | pin | wire | name | bulbs |
| --- | --- | --- | --- | --- |
| L3 | A3J3-C-bar | 588 | SHOOT AGAIN | 1 |
| L5 | A3J2-3 | 511 | #1 TOP SPOT TARGET | 1 |
| L6 | A3J2-5 | 522 | #2 TOP SPOT TARGET | 1 |
| L7 | A3J2-4 | 533 | #3 TOP SPOT TARGET | 1 |
| L8 | A3J2-10 | 544 | #4 TOP SPOT TARGET | 1 |
| L9 | A3J2-9 | 555 | #1 TOP ROLLOVER | 1 |
| L10 | A3J2-7 | 577 | #2 TOP ROLLOVER | 1 |
| L11 | A3J2-8 | 566 | #3 TOP ROLLOVER | 1 |
| L17 | A3J3-14 | 155 | TOP LEFT DROP TARGET (2 LAMPS) | 2 |
| L18 | A3J3-16 | 177 | TOP RIGHT DROP TARGET (2 LAMPS) | 2 |
| L19 | A3J3-15 | 166 | BOTTOM LEFT DROP TARGET (2 LAMPS) | 2 |
| L20 | A3J3-21 | 333 | BOTTOM RIGHT DROP TARGET (2 LAMPS) | 2 |
| L21 | A3J3-20 | 322 | SPINNER | 1 |
| L22 | A3J3-18 | 300 | 1000 | 1 |
| L23 | A3J3-19 | 311 | 2000 | 1 |
| L24 | A3J3-9 | 344 | 3000 | 1 |
| L25 | A3J3-10 | 355 | 4000 | 1 |
| L26 | A3J3-12 | 377 | 5000 | 1 |
| L27 | A3J3-11 | 366 | 6000 | 1 |
| L28 | A3J3-Y | 533 | 7000 | 1 |
| L29 | A3J3-X | 522 | 8000 | 1 |
| L30 | A3J3-V | 500 | 9000 | 1 |
| L31 | A3J3-W | 511 | 10,000 | 1 |
| L32 | A3J3-5 | 544 | 20,000 | 1 |
| L33 | A3J3-6 | 555 | 30,000 | 1 |
| L34 | A3J3-K | 566 | 1X | 1 |
| L35 | A3J3-7 | 577 | 2X | 1 |
| L36 | A3J4-1 | 700 | 4X | 1 |
| L37 | A3J4-2 | 711 | 8X | 1 |
| L38 | A3J4-4 | 722 | SPECIAL | 1 |
| L39 | A3J4-3 | 733 | EXTRA | 1 |
| L40 | A3J3-4 | 777 | BALL | 1 |
| L41 | A3J3-3 | 755 | #1 LEFT SPOT TARGET | 1 |
| L42 | A3J3-T | 766 | #2 LEFT SPOT TARGET | 1 |
| L43 | A3J3-2 | 744 | #3 LEFT SPOT TARGET | 1 |
| L44 | A3J3-D | 800 | #1 RIGHT SPOT TARGET | 1 |
| L45 | A3J3-F | 822 | #2 RIGHT SPOT TARGET | 1 |
| L46 | A3J3-P | 866 | #3 RIGHT SPOT TARGET | 1 |
| L47 | A3J3-M | 844 | RIGHT SIDE ROLLOVER | 1 |
| L48 | A3J3-E | (empty box) | (NOT USED) | 1 |
| L49 | A3J3-H | (empty box) | (NOT USED) | 1 |
| L50 | A3J3-R | (empty box) | (NOT USED) | 1 |
| L51 | A3J3-N | 855 | LEFT SIDE ROLLOVER | 1 |

L48, L49 and L50 are drawn with a lamp symbol, an empty wire box and the name (NOT USED).

Lamps behind transistors on the playboard (2N5879), type #67, named PLAYBOARD ILLUMINATION, fed from +24 V over a resistor of 8 ohm, 5 W:

| output | pin | wire | transistor | lamp wire | name | resistor and wire |
| --- | --- | --- | --- | --- | --- | --- |
| SOL.#4 | A3J6-2 | 644 | Q2 | 033 | #67 (LEFT) | R4, 077 |
| SOL.#7 | A3J6-1 | 633 | Q3 | 044 | #67 (RIGHT) | R5, 088 |

Lamps of the auxiliary lamp driver 1A11, plug 1A11J2, fed from +6 V over R6, 0.33 ohm 5 W (311). RIGHT SIDE has AL1 to AL10 directly on that wire. LEFT SIDE has AL1 to AL9 on the same outputs, each over a diode, and their supply goes on through a normally closed contact, ON RAMP SWITCH (355):

| output | 1A11J2 pin | wire | RIGHT SIDE | LEFT SIDE |
| --- | --- | --- | --- | --- |
| AL1 | 1 | 400 | 1 bulb | 1 bulb |
| AL2 | 2 | 411 | 1 bulb | 1 bulb |
| AL3 | 3 | 422 | 1 bulb | 1 bulb |
| AL4 | 4 | 433 | 1 bulb | 1 bulb |
| AL5 | 5 | 444 | 1 bulb | 1 bulb |
| AL6 | 6 | 455 | 1 bulb | 1 bulb |
| AL7 | 7 | 466 | 1 bulb | 1 bulb |
| AL8 | 8 | 477 | 1 bulb | 1 bulb |
| AL9 | 9 | 600 | 1 bulb | 1 bulb |
| AL10 | 10 | 611 | 1 bulb | (none) |

Behind the same ON RAMP SWITCH contact a last lamp, RAMP, is drawn between wire 355 and ground (9, A12J4-7). It has no driver.

## Auxiliary lamp driver board

Printed page 43 (PDF page 49), AUX. LAMP DRIVER BOARD (1A11), E-21594, 10-15-81. A timer U5 (LM555M, R12 3K, R13 680K, C1 0.1 uF) clocks a decade counter U3 (SN7490N) through the gate U1 (7400N). The decoder U4 (SN7442N) and the inverters U2 and U6 (SN7405N) drive Q1 to Q10 (NSD-U45), one after the other. The plug 1A11P1 has +5V DC on pin 4 and ground on pin 2. Pin 1, which could stop the gate, is marked (NOT USED); R1 pulls it up. So no output of the CPU reaches the board. With the printed parts the timer's period is 0.693 x (3K + 2 x 680K) x 0.1 uF, about 0.094 s, and a round of the ten takes a little less than a second. Note 3: all strobed lamps are #44.

## Lamp list and location drawing

Printed page 48 (PDF page 54) prints the same names in lower case. The drawing prints each of L17, L18, L19 and L20 twice, once at the rollover target, with the star of its trip coil and its switch number, and once at a long insert in front of it. AL1 to AL9 run up the lane at the left, AL1 at the front. The dial in front of the flippers has AL10 at the rear and goes on clockwise with AL1 to AL9. SOL.4 #67 LAMP and SOL.7 #67 LAMP stand at round holes in the left and right corner behind the side rollovers. The star rollover has the number SW 73(A) and no lamp number. Notes on the drawing: 1. "AL" lamps driven by auxiliary lamp driver. 2. (star) denotes trip coil driver (L12 to L15 at the four targets). 3. (two stars) denotes ramp coil driver (L16 at the ramp).
