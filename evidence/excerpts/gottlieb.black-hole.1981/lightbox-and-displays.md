# Black Hole — Auxiliary lamp driver board, light box and four-digit display (printed pages 34, 35-36 and 38)

Source: the Scribd copy of the Gottlieb *Black Hole Instruction Manual* (document 223467608), viewer pages 36, 37, 38 and
40 (printed pages 34, 35, 36 and 38). Read from the page images. Pages 35 and 36 are the two halves of one fold-out,
"LIGHTBOX SCHEMATIC DIAGRAM", used on "SYSTEM 80, GAME #668", 8-4-81, E-21339.

## Auxiliary lamp driver board (A11), page 34

Drawing E-21338 "AUX. LAMP DRIVER BOARD (1A11), SYSTEM 80, GAME #668", dated 7-22-81. A1P1 "FROM LIGHTBOX 1A11J1": pin
1 "(NOT USED)", pin 4 +5V DC, pin 2 ground. An LM555M timer (U5) clocks an SN7490N decade counter (U3) through an
SN7400N (U1); an SN7442N decoder (U4) drives ten MPS-U45 transistors Q1-Q10 through SN7405N inverters (U2, U6). The
outputs leave on A11P2 / A11J2 pins 1-10 and A10J9 / A10P9 pins 2-11 (wires 600, 611, 622, 633, 644, 655, 666, 677,
700, 711) to lamps numbered 1-28 drawn around a "LIGHTBOX LAMP IDENTIFICATION FRONT VIEW" frame (lamps 1-10 on the
first column of drivers, 11-19 and 20-28 in parallel rows); A10J8-1 (wire 322) brings "+6VDC". Notes: "1. ALL
TRANSISTORS ARE MPS-U45. 2. ALL RESISTORS ARE ±5%, 1/4W. 3. ALL STROBED LAMPS ARE #44."

## Light box, pages 35 and 36

A1J2 (from A1 control board) carries segment lines a-h for three digit groups A, B, C (wires 300-377, 600-677,
800-877, group C through A10P5/A10J5), and A1J3 the digit strobes D1-D16 (wires 400-455, 466-733, and 744-777 through
A10P5/A10J5). They feed "TO A4 SCORE DISPLAY" at 1A4J1 (segments A, digits D1-D6), 2A4J1 (A, D7-D12), 3A4 (B, D1-D6) and
4A4J1 (B, D7-D12), and inside a dashed frame "LOCATED ON UPPER PLAYFIELD" "TO A4 BONUS DISPLAY" at 5A4J1 (C, D1-D6) and
"TO A5 STATUS DISPLAY" at 1A5J1 (C, D13-D16). A2J3 from the A2 power supply brings +60V DC (044), +42V DC (055) and +5V DC
(688). A12P4 from the transformer panel brings 5V AC (122), 5V AC RET. (144), 3V AC (155) and 3V AC RET. (177) through
A10J3/A10P3, pin 7 "[077] 6.3V AC" and pin 8 "[000] 6.3V AC RET." to "NAME AND SCENE LAMPS (50)", pin 9 "[322] +6V DC
(SOURCE)" and pin 6 "[555] SOUND 16".

Lines from the A3 driver board. TILT LIGHT hangs on the 6.3 V AC side; L2, L10 and L11 are drawn with their lamps on +6 V DC; the
others have no lamp here and go on to A10J4, whose plug A10P4 is on the playfield sheets:

| Line, as printed | Wire | Connector |
| --- | --- | --- |
| TILT LIGHT, with its lamp | 022 | A10J4-1 |
| PLAYER 1 | 500 | A10J4-2 to A3J2-2 |
| PLAYER 2 | 511 | A10J4-3 to A3J2-3 |
| PLAYER 3 | 522 | A10J4-4 to A3J2-5 |
| PLAYER 4 | 533 | A10J4-5 to A3J2-4 |
| L8 (SOUND 32) | 544 | A10J4-6 to A3J2-10 |
| L11, with its lamp, HIGH GAME TO DATE | 577 | A3J2-7 |
| L10, with its lamp, GAME OVER LIGHT | 566 | A3J2-8 |
| L2, with its lamp, SHOOT AGAIN LIGHT | 588 | A3J2-1 |
| L9 (SOUND 16) | 555 | A3J2-9 |

A3J2-6 is ground. The motor of the rotating disc is on A10J10: pin 2 (322) +6V DC and pin 1 ground, with "MOTOR ASSY. AND
A10J10 NOT USED IN GAME #668A."

Notes: "1. NAME AND SCENE LAMPS ARE #44 OR #455 FLASHING. 2. [XXX] INDICATES WIRE COLOR. 3. GROUND WIRE COLOR IS 54,
18GA."

## Four-digit display (A5), page 38

Drawing E-20927 "4-DIGIT DISPLAY (A5), SYSTEM 80", dated 2-27-81. A5J1 pins 7-14 carry segments a-h to a UDN6118A
segment driver (Z2) and an SN7432N OR gate (Z1); pins 2, 3, 5 and 6 carry digit strobes D16, D15, D14 and D13 to a
second UDN6118A (Z3). The tube DS1 is a "4-LT-11 (FUTABA)" showing two pairs of digits ("88 88"); note "SIMILAR
SEGMENTS OF EACH DIGIT ARE INTERNALLY WIRED IN PARALLEL." Parts list: C1 1 mfd 100V; C2, C3 .01 mfd; DS1 4-Digit Display
Tube—FUTABA 4-LT-11; Z1 SN7432N; Z2, Z3 UDN6118A.
