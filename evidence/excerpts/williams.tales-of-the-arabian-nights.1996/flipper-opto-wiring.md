# Tales of the Arabian Nights: flipper opto and end-of-stroke wiring (printed 3-11, 3-14 and 3-24)

Transcribed from the rendered pages 141, 144 and 154 of `Williams_1996_Tales_of_the_Arabian_Nights_Manual.pdf`.
Of printed 3-11 and 3-24 only the flipper switch rows are given.

## Printed 3-11 (PDF 141), Flipper Circuit Diagram, CPU board side

CABINET OPTO SWITCHES, drawn from J212 to a block labelled "FLIPPER OPTO BOARDS":

| J212 pin | Wire | Name | Switch | Input |
| ---: | --- | --- | --- | --- |
| 13 | ORANGE | GROUND | (blank) | (blank) |
| 12 | BLUE-VIOLET | L. RIGHT FLIPPER | F2 | U25A-1 |
| 11 | BLUE-GRAY | L. LEFT FLIPPER | F4 | U25B-2 |
| 10 | BLACK-YELLOW | U. RIGHT FLIPPER | F6 | U25C-14 |
| 9 | BLACK-BLUE | U. LEFT FLIPPER | F8 | U25D-13 |

END-OF-STROKE SWITCHES, drawn from J208 to four switch symbols:

| J208 pin | Wire | Name | Switch | Input |
| ---: | --- | --- | --- | --- |
| 14 | ORANGE | GROUND | (blank) | (blank) |
| 13 | BLACK-GREEN | L. RIGHT FLIPPER | F1 | U26A-1 |
| 12 | BLACK-BLUE | L. LEFT FLIPPER | F3 | U26B-2 |
| 11 | BLACK-VIOLET | U. RIGHT FLIPPER | F5 | U26C-14 |
| 10 | BLACK-GRAY | U. LEFT FLIPPER | F7 | U26D-13 |

Below the drawing: "The upper right flipper coil power and hold circuits are used for the Left Diverter. The upper left
flipper coil power circuit is used for the Vanish Magnet. The upper left flipper hold circuit is used for the Loop Post
Diverter."

The same page puts the lower right flipper's power wire (YELLOW-GREEN, Q90) on J120 pin 12. The solenoid table (printed
2-40) and the board's connector list ("J120-12 N/C", "J120-13 Yellow-Green, power, lower right flipper coil", PDF 156)
both put it on pin 13.

## Printed 3-14 (PDF 144), Flipper Opto Board Assembly A-17316

The board carries two optos, OPTO1 and OPTO2, each fed through its own 470 ohm resistor (R1, R2). OPTO1's output goes to
J1 pin 1 (SW1) and OPTO2's to J1 pin 2 (SW2). J1 pins 3 and 4 are GND, 5 KEY, 6 and 7 +12V.

| Left Flipper Opto Board Assembly | Right Flipper Opto Board Assembly |
| --- | --- |
| J1-1 Black-Blue from CPU board J212-9 | J1-1 Black-Yellow from CPU board J212-10 |
| J1-2 Blue-Gray from CPU board J212-11 | J1-2 Blue-Violet from CPU board J212-12 |
| J1-3 N/C | J1-3 Orange from CPU board J212-13 |
| J1-4 Orange from CPU board J212-13 | J1-4 Orange from Left Flipper Opto Board Assy J1-4 |
| J1-5 N/C | J1-5 N/C |
| J1-6 Gray-Yellow from Power Driver Board J139-2 | J1-6 Gray-Yellow from Left Flipper Opto Board Assy J1-6 |
| J1-7 Gray-Yellow from Power Driver Board J139-2 | J1-7 N/C |

## Printed 3-24 (PDF 154), Security CPU Board Assembly A-20119-50047, flipper pins of J208 and J212

- J208-10 N/C
- J208-11 N/C
- J208-12 Black-Blue, F3, to lower left E.O.S. switch
- J208-13 Black-Green, F1, to lower right E.O.S. switch
- J208-14 Orange, ground to E.O.S. switches
- J212-9 Black-Blue, F8, to left flipper opto board J1-1
- J212-10 Black-Yellow, F6, to right flipper opto board J1-1
- J212-11 Blue-Gray, F4, to left flipper opto board J1-2
- J212-12 Blue-Violet, F2, to right flipper opto board J1-2
- J212-13 Orange, Ground to left flipper opto board J1-4

## Reading

Each cabinet button has one board with two optos. The right button's brings OPTO1 out as F6 and OPTO2 as F2, the left
button's OPTO1 as F8 and OPTO2 as F4. So F6 and F8 are the second optos of the two buttons, although the names on 3-11 and
the Not Used rows of the switch list (printed 2-39) speak of upper flippers, which this game does not have. F5 and F7 have
no wire: their pins are N/C.
