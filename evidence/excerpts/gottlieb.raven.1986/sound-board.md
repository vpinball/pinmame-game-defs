# Raven sound board

Source: Premier Technology, "Raven" instruction manual, game #702, 59 scanned pages without a text layer. Printed pages 32 and 33 (PDF pages 38 and 39), SOUND BOARD (A6), E-24711, 9-OCT-85; parts list on printed page 31.

The buffer B3 (LS244) puts eight lines on the data bus of the processor with the speech chip:

| bus line | B3 input | connected to |
| --- | --- | --- |
| D7 | 2A4, pin 17 | pin 6 of the speech chip E4 (SP0250) |
| D6 | 2A3, pin 2 | SW1 TEST, a normally open push button to ground |
| D5 | 2A2, pin 4 | DIP switch, contacts 1 and 8 (position 1), to ground |
| D4 | 2A1, pin 13 | DIP switch, contacts 2 and 7 (position 2), to ground |
| D3 | 1A4, pin 8 | nothing but the pull-up |
| D2 | 1A3, pin 11 | nothing but the pull-up |
| D1 | 1A2, pin 6 | nothing but the pull-up |
| D0 | 1A1, pin 15 | nothing but the pull-up |

SIP-2 (1K x 8) pulls the lines up to +5 V. Positions 3 and 4 of the switch choose how the line SOUND 16 passes the gate A2 (7430); they do not reach this port.

## Sound adjustments

Printed page 7 (PDF page 13), B. SOUND ADJUSTMENTS, DIP SWITCH:

| position | setting | effect |
| --- | --- | --- |
| 1 | On | Background Enable |
| 1 | Off | Background Disabled |
| 2 |  | Not Used |
| 3 | Off |  |
| 4 | On |  |

The volume is set with a potentiometer beside the hinge of the front door. C. POST ADJUSTMENTS: "There are no liberal/conservative post adjustments in this game".
