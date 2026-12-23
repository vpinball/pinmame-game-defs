# Devil's Dare: controlled and non-controlled playfield circuits

Source and method: as in the switch matrix excerpt; printed page = viewer page - 3. Drawing E-21857 spans viewer pages 43 and 44 (printed 40 and 41). An overbar on a connector letter is written as "-bar".

## Viewer page 43, printed 40: PLAYFIELD "CONTROLLED" SOLENOIDS AND ILLUMINATION

| Output | connector pin | wire | load | supply side |
| --- | --- | --- | --- | --- |
| SOLENOID #5 | A3J4-6 | 211 | LEFT BANK | 266, F13 2 AMP SLO-BLO |
| SOLENOID #6 | A3J4-12 | 233 | RIGHT BANK | 266, F13 |
| SOLENOID #2 | A3J4-13 | 200 | TOP BALL KICKER | 266, F13 |
| SOLENOID #1 | A3J4-7 | 266 | TOP BANK | 188, F10 1 AMP SLO-BLO |
| SOLENOID #9 | A3J4-8 | 244 | OUTHOLE | 188, F10 |
| L12 | A3J3-25 | 100 | base of Q1 2N5875 (R1 4.7K to +24V DC); its emitter, wire 211, drives BALL RELEASE | 255, F11 1 AMP SLO-BLO |
| SOLENOID #3 | A3J6-3 | 655 | base of Q2 2N5875 (R2 4.7K to +24V DC); its emitter, wire 288, drives HOLE | 277, F12 1 AMP SLO-BLO |
| SOLENOID #4 | A3J6-2 | 644 | BALL SAVE RELAY; the same node returns through relay contact B, wire 077 and the normally closed "ON BALL SAVE SW." contact to the common of Q1 and Q2, which runs to the ground bus | 388, SWITCHED +24V DC (traced across both pages) |
| - | A3J3-A-bar | 288 | GAME OVER RELAY | +24V DC |
| - | A3J3-B-bar | 277 | TILT RELAY | +24V DC |

No SOLENOID #7 and no SOLENOID #8 is drawn on this sheet.

Lamps. Every lamp except L3 shares wire 055, which a normally closed T relay contact feeds from +6V DC wire 255. L3 is tied to 255 ahead of that contact.

| Lamp | connector pin | wire | printed name |
| --- | --- | --- | --- |
| L3 | A3J3-C-bar | 588 | SHOOT AGAIN |
| L15 | A3J3-23 | 133 | RIGHT OUTSIDE ROLLOVER (SPECIAL) |
| L16 | A3J3-13 | 144 | POP BUMPER (3) |
| L17 | A3J3-14 | 155 | RIGHT OUTSIDE RETURN ROLLOVER |
| L18 | A3J3-16 | 166 | #1 LEFT DROP TARGET |
| L19 | A3J3-15 | 177 | #2 LEFT DROP TARGET |
| L20 | A3J3-21 | 300 | #3 LEFT DROP TARGET |
| L21 | A3J3-20 | 311 | #4 LEFT DROP TARGET |
| L22 | A3J3-18 | 322 | #5 LEFT DROP TARGET |
| L23 | A3J3-19 | 333 | #1 TOP DROP TARGET |
| L24 | A3J3-9 | 344 | #2 TOP DROP TARGET |
| L25 | A3J3-10 | 355 | #3 TOP DROP TARGET |
| L26 | A3J3-12 | 366 | #1 RIGHT DROP TARGET |
| L27 | A3J3-11 | 377 | #2 RIGHT DROP TARGET |
| L28 | A3J3-Y | 500 | #3 RIGHT DROP TARGET |
| L29 | A3J3-X | 511 | #4 RIGHT DROP TARGET |
| L30 | A3J3-V | 522 | #5 RIGHT DROP TARGET |
| L31 | A3J3-W | 533 | LEFT SPIN TARGET |
| L32 | A3J3-5 | 544 | RIGHT SPIN TARGET |
| L33 | A3J3-G (the driver board sheet prints 6) | 555 | HOLE (2 BALL MULTI-BALL) |
| L34 | A3J3-K | 566 | HOLE (CAPTURE) |
| L35 | A3J3-7 | 577 | TOP KICKER (CAPTURE) |
| L40 | A3J3-4 | 744 | INSIDE RETURN ROLLOVERS (2) |
| L41 | A3J3-3 | 755 | LEFT OUTSIDE RETURN ROLLOVER |
| L42 | A3J3-T | 766 | ROLLUNDER |
| L43 | A3J3-2 | 777 | EXTRA BALL |
| L44 | A3J3-D | 800 | #1 LEFT TOP TARGET |
| L45 | A3J3-F | 811 | #2 LEFT TOP TARGET |
| L46 | A3J3-P | 822 | #3 LEFT TOP TARGET |
| L47 | A3J3-M | 833 | #4 LEFT TOP TARGET |
| L36 | A3J4-1 | 700 | TOP LEFT BOTTOM TARGET |
| L37 | A3J4-2 | 711 | BOTTOM LEFT BOTTOM TARGET |
| L38 | A3J4-4 | 722 | 2X |
| L39 | A3J4-3 | 733 | 3X |
| L4 | A3J2-2 | 500 | #1 RIGHT BOTTOM TARGET |
| L5 | A3J2-3 | 511 | #2 RIGHT BOTTOM TARGET |
| L6 | A3J2-4 | 533 | #3 RIGHT BOTTOM TARGET |
| L7 | A3J2-5 | 522 | #4 RIGHT BOTTOM TARGET |

Notes on the sheet: 1. ALL DIODES ARE 1N4004. 2. LAMPS L32 THRU L43 ARE DRIVEN BY MPS-A13'S: ALL OTHER LAMPS ARE DRIVEN BY MPS-U45'S. 3. UNLESS OTHERWISE SPECIFIED; ALL LAMPS ARE #44. GROUND WIRE COLOR IS 54, 18GA. 4. [XXX] INDICATES WIRE COLOR.

COILS USED: A-17891 LEFT BANK; A-17891 RIGHT BANK; A-5194 TOP BALL KICKER; A-18102 TOP BANK; A-16570 OUTHOLE; A-16570 BALL RELEASE; A-5195 HOLE; A-16890 BALL SAVE RELAY; A-16890 GAME OVER RELAY; A-16890 TILT RELAY; A-1496 KICKING RUBBER (5); A-17875 TOP FLIPPER; A-4893 BALL SAVER; A-20095 LEFT FLIPPER; A-20095 RIGHT FLIPPER; A-1496 POP BUMPERS (3).

COLOR CODE: 0 BLACK, 1 BROWN, 2 RED, 3 ORANGE, 4 YELLOW, 5 GREEN, 6 BLUE, 7 PURPLE, 8 SLATE, 9 WHITE.

## Viewer page 44, printed 41: PLAYFIELD "NON-CONTROLLED" SOLENOIDS AND ILLUMINATION

Connector A12P8, output from the bottom board A12J8:

| Pin | wire | function |
| --- | --- | --- |
| 3 | 222 | +24V DC (SOURCE), then a normally closed T contact, wire 888, a normally open Q contact, wire 388: SWITCHED +24V DC (SOURCE) |
| 4 | 255 | +6V DC (SOURCE) |
| 9 | 088 | BALL SAVE SW.; through a normally open B contact and wire 044 to the BALL SAVER coil |
| 11 | 388 | RIGHT FLIPPER SW. RETURN |
| 12 | 388 | LEFT FLIPPER SW. RETURN |
| 8 | 055 | LEFT FLIPPER SW., to the LEFT FLIPPER coil |
| 7 | 044 | RIGHT FLIPPER SW., to the RIGHT FLIPPER coil and the TOP FLIPPER coil in parallel |
| 1 | 000 | 6.3V AC RETURN |
| 2 | 066 | 6.3V AC |

Each flipper coil has its own normally closed end-of-stroke contact across the hold winding. Five KICKING RUBBER coils sit on switched +24V DC, each fired directly by its own normally open KICKING RUBBER SW. contacts: 2, 2, 1, 2 and 2 contacts in the order drawn.

6.3V AC illumination, through a normally closed T contact: POP BUMPERS (3); PLAYFIELD ILLUMINATION ( ), the count between the brackets left blank; and, through a normally open B contact between wires 788 and 455, LEFT OUTSIDE ROLLOVER (2). The other T contact feeds 022, and the Q contacts feed 011 (normally closed) and 033 (normally open), TO LIGHTBOX A10P4.

| Pop bumper driver board | switch (pin 4) | output (pin 1) | coil fuse |
| --- | --- | --- | --- |
| 1A8J1 | 077 LEFT POP BUMPER SW. | 188 | F16 2 AMP SLO-BLO, 200/388 |
| 2A8J1 | 011 RIGHT POP BUMPER SW. | 488 | F15 2 AMP SLO-BLO, 233/388 |
| 3A8J1 | 022 TOP POP BUMPER SW. | 888 | F14 2 AMP SLO-BLO, 244/388 |

Pins 6 (9, DC GROUND), 5 (688 INPUT, +5V DC) and 2 (GROUND BUS) are the same on all three. A1J6-9 (9) is DC GROUND and A1J6-18 (688) +5V DC (SOURCE).

## Viewer page 54, printed 51: PLAYBOARD SWITCH MATRIX PARTS/LAMP ASSIGNMENTS, lamp list

L3 Shoot Again; L4 #1, L5 #2, L6 #3, L7 #4 Right Bottom Target; L15 Right Outside Rollover; L16 Pop Bumper (3); L17 Right Outside Return Rollover; L18 #1, L19 #2, L20 #3, L21 #4, L22 #5 Left Drop Target; L23 #1, L24 #2, L25 #3 Top Drop Target; L26 #1, L27 #2, L28 #3, L29 #4, L30 #5 Right Drop Target; L31 Left Spin Target; L32 Right Spin Target; L33 Hole (2 Ball Multi-Ball); L34 Hole Capture; L35 Top Kicker Capture; L36 Top Left Bottom Target; L37 Bottom Left Bottom Target; L38 2X; L39 3X; L40 Inside Return Rollovers (2); L41 Left Outside Return Rollover; L42 Rollunder; L43 Extra Ball; L44 #1, L45 #2, L46 #3, L47 #4 Left Top Target.

On the location drawing the four round inserts beside the right bottom targets read, from rear to front, L4, L5, L7, L6. The two wedge inserts of the left outside lane carry no L number.
