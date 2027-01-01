# System 80B sound board A6: the input port

From Hollywood Heat's manual (Premier Technology), printed page 31, SOUND BOARD (A6) COMPONENT LOCATION and PARTS LIST, and printed page 33, schematic SOUND BOARD (A6), E-24711, 9 October 1985; PDF pages 37 and 39. Read from the rendered pages. Genesis's own sound board sheet was not found.

B3, an LS244, puts these lines on the data bus:

| Bit | Line |
| --- | --- |
| D7 | pin 6 of the SP0250 speech chip E4 |
| D6 | SW1 TEST, to ground |
| D5 | DIP SW. (OPT), pole 1, to ground |
| D4 | DIP SW. (OPT), pole 2, to ground |
| D3 to D0 | no switch drawn |

Resistor pack SIP-2 (1K) pulls the lines up to +5 V.

Parts list: Sound Board Assembly (A6) MA766. SW1, SW2: Switch, Push Button, N.O., XO-365. DIP SW: Dip Switch, 4 Position, 8 Pin, XO-640. SIP1, SIP2: Resistor Pack, SIP, 1K Ohm, 9 Pin, XO-493.
