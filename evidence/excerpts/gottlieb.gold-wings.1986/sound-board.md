# Gold Wings sound board

Source: Premier Technology, "Gold Wings" instruction manual, game #707, 59 scanned pages without a text layer. Printed page 33 (PDF page 39), SOUND BOARD (A6), E-24711, 9-OCT-85, right half.

The buffer B3 (LS244) puts eight lines on the data bus of the processor with the speech chip:

| bus line | B3 input | connected to |
| --- | --- | --- |
| D7 | 2A4, pin 17 | pin 6 of the speech chip E4 (SP0250) |
| D6 | 2A3, pin 2 | SW1 TEST, a normally open push button to ground |
| D5 | 2A2, pin 4 | DIP SW. (OPT), contacts 1 and 8, to ground |
| D4 | 2A1, pin 13 | DIP SW. (OPT), contacts 2 and 7, to ground |
| D3 | 1A4, pin 8 | nothing but the pull-up |
| D2 | 1A3, pin 11 | nothing but the pull-up |
| D1 | 1A2, pin 6 | nothing but the pull-up |
| D0 | 1A1, pin 15 | nothing but the pull-up |

SIP-2 (1K x 8) pulls the lines up to +5 V.

## Adjustments

Printed page 7 (PDF page 13), SWITCH BANK SETTINGS, DIP SWITCH: Position 1 Not Used, Position 2 Not Used, Position 3 Off, Position 4 On. Positions 1 and 2 are the contacts of the sheet's DIP SW. (OPT). Printed page 6: "The Sound Board installed in this game has been programmed for sound only."
