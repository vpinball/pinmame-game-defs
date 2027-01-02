# Spirit (Gottlieb 1982) - lightbox schematic from the factory manual

Source: one picture of the manual's printed pages 29 and 30, "X. WIRING AND SCHEMATIC DIAGRAMS, PARTS LISTS". Title block: `D. GOTTLIEB & CO.`, `LIGHTBOX SCHEMATIC DIAGRAM`, `USED ON GAME #673`, date `6-8-82`, `E-21903`. Quench posted it on Pinside (topic "Home for the Gottlieb Sys1, Sys 80/B guys", post 7266770). Retained as `lightbox-schematic-e-21903.png`, 2068 x 1340 pixels. No other page of the manual is public.

Color code: 0 BLACK, 1 BROWN, 2 RED, 3 ORANGE, 4 YELLOW, 5 GREEN, 6 BLUE, 7 PURPLE, 8 SLATE, 9 WHITE. Notes: `[XXX] INDICATES WIRE COLOR.`, `UNMARKED GND WIRE IS #522, 22GA.`, `LAMPS ARE #44 .`

## Lamps, from A3 driver board (A3J2) through A10J4/A10P4

| Printed name | A3J2 pin | wire | A10J4/P4 pin | supply |
| --- | --- | --- | --- | --- |
| `L2 SHOOT AGAIN LIGHT` | 1 | 588 | 8 | +6V DC, wire 322, A12P4-13 |
| `L11 HIGH GAME TO DATE LIGHT` | 7 | 577 | 7 | +6V DC, wire 322 |
| `L10 GAME OVER LIGHT` | 8 | 566 | 6 | +6V DC, wire 322 |
| `L9 (SOUND 16)` | 9 | 555 | 5 | no lamp; goes on as `SOUND 16`, wire 555, A12P4-14 |

The sheet draws no other pin of A3J2.

| Printed name | wire | A10J4/P4 pin | switched by |
| --- | --- | --- | --- |
| `TILT LIGHT` | 022 | 2 | open contact of relay T |
| `MATCH LIGHT` | 011 | 1 | closed contact of relay Q |
| `BALL IN PLAY LIGHT` | 033 | 3 | open contact of relay Q |

These three run on 6.3V AC, wire 066 from A12P8-2. A closed contact of relay T passes the 6.3V AC on to wire 000, return to A12P8-1.

`LIGHTBOX ILLUMINATION`: lamps in parallel between 077 (A12P4-12, 6.3V AC) and 000 (A12P4-11, 6.3V AC RET.), no relay and no transistor. The drawing shows three lamps and a broken line, without a number.

## Motor and auxiliary lamp driver

- A12P9 pin 1, wire 277, `28V AC`, and pin 2, wire 288, `28V AC RET.`, to `M`, `MOTOR ASSY.`; below it `(OPTIONAL)`. Nothing switches the motor.
- 1A11J1 `TO 1A11P1 AUXILIARY LAMP DRIVER`: pin 4 wire 688, +5V DC; pin 2 GND. No other pin is drawn, so no signal of the control or driver board reaches it.

## Displays

Segments from A1J2: group A pins 1-8 (300, 311, 322, 333, 344, 355, 366, 377), group B pins 9-16 (600, 611, 622, 633, 644, 655, 666, 677), group C pins 17-24 (800, 811, 822, 833, 844, 855, 866, 877). Digits from A1J3: D1-D6 pins 1-6 (400, 411, 422, 433, 444, 455), D7-D12 pins 7-12 (466, 477, 700, 711, 722, 733), D13-D16 pins 13-16 (744, 755, 766, 777).

| Connector | board | segments | digits |
| --- | --- | --- | --- |
| 1A14J1 | A14 score display | A | D1-D6, D16 |
| 2A14J1 | A14 score display | A | D7-D12, D13 |
| 3A14J1 | A14 score display | B | D1-D6, D16 |
| 4A14J1 | A14 score display | B | D7-D12, D13 |
| 1A5J1 | A5 status display | C | D13-D16 |
| A10J5/A10P5 to 1A4J1 | A4 bonus display, `LOCATED ON MAIN PLAYFIELD` | C | D1-D6 |

The bonus display gets 5V AC, +60V DC and ground over A10J6/A10P6.

## Reading the two swapped lamp names

The sheet prints `L11` beside High Game to Date and `L10` beside Game Over. The driver board sheet of the Devil's Dare manual (Game #670, drawing E-20915, same A3 board) ties A3J2-7 to transistor Q11 and A3J2-8 to Q12, and prints the same swapped numbers; lamp state n drives transistor Q(n+1). So state 10 drives A3J2-7, High Game to Date, and state 11 drives A3J2-8, Game Over. Spirit's ROM behaves that way: state 11 flashes in attract mode, goes out when a game starts and returns when it ends; state 10 comes on for about a second every five seconds in attract mode. The same board sheet ties A3J2-1, which it prints as `L2 SHOOT AGAIN (LIGHTBOX)`, to transistor Q4, the driver of state 3, and state 2 (Q3) to A3J5-2, the coin lockout.

That board sheet brings states 4, 5, 6, 7 and 8 out on A3J2 pins 2, 3, 5, 4 and 10. States 4 and 5 light playfield inserts in Spirit, so a pin of A3J2 that is missing here can still lead to the playfield. The sheet therefore settles nothing about states 6, 7 and 8 outside the lightbox.
