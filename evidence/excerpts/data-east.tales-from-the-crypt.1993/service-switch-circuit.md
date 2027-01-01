# Tales from the Crypt (Data East 1993) - The diagnostics switches and CPU jumper J8

Transcribed by hand from 150 to 400 dpi renders of `Data_East_1993_Tales_from_the_Crypt_Manual.pdf`.

## Cabinet Wiring Diagram (printed page 62, PDF 73-74)

The coin door is a dashed box. Connector `1F/M4` leads out of it, connector `1M/F` from the cabinet to the boards.

| Switch as labelled | Contact as drawn | 1F/M4 pin | Wire | 1M/F pin | CPU board |
| --- | --- | --- | --- | --- | --- |
| (common of STEP and FOR/REV) | | 10 | WHT | 3 | CN14-2 |
| STEP | open | 11 | GRN | 1 | CN14-3 |
| FOR/REV | open | 12 | BLU | 2 | CN14-4 |
| MEMORY LOCK SWITCH | open, to the WHT common | | BLK/RED | 4 | CN14-1 |

`RIGHT FLIPPER SWITCH` is drawn open between `ORG/VIO` (1M/F pin 20, CN19-1) and `BLU/VIO` (pin 21), `LEFT FLIPPER SWITCH` open between `ORG/GRY` (pin 23, CN19-2) and `BLU/GRY` (pin 24). The diagram draws a cabinet speaker and no knocker.

## CPU Board Logic Diagram, sheet 1 (printed page 69, PDF 87-88)

| CPU pin | Printed name | Pull-up | Path | Gate | Line to sheet 2 |
| --- | --- | --- | --- | --- | --- |
| CN14-4 | UP/DOWN | R8 4.7K to +5 | R7 470, C83 | 1F (LS02) pin 8 with the inverted IRQ on pin 9, output pin 10 | labelled `ADV.` |
| CN14-3 | ADVANCE | to +5 | | 1F (LS02) pins 5 and 6, output pin 4 | labelled `UP/D` |

The two line labels are exchanged against the connector's names; the lines themselves are continuous.

## CPU Board Logic Diagram, sheet 2 (printed page 70, PDF 89)

The 6821 at 11B takes `ADV.` at CB1 (pin 18) and `UP/D` at CA1. Its pin 9, PA7, is pulled up to +5 through RA19-9 (4.7K) and joined to ground by the link `J8`.

## CPU Jumper Table (PDF 2)

| Game | CPU version | ROM location | Jumpers installed | Jumpers removed |
| --- | --- | --- | --- | --- |
| Tales From the Crypt | Ver 3 | 5C | J1b, J3, J5, J5b, J6b, J7b, & J8 | J1a, J2, J4, J5a, J6a, & J7a |

Only this game's row is copied.

## Reading

An LS02's output is low whenever one input is high. With CN14-4 open, R8 holds pin 8 high and the output cannot move. With CN14-4 grounded by the closed contact, the output follows the interrupt line, so CB1 changes at every interrupt. PinMAME's `s11.c` passes `core_getSw(DE_SWUPDN)` to CB1 and changes it at every interrupt only for public 0. The contact is therefore closed at public 0, FORWARD with the button up, and open at public 1, REVERSE with the button down.

An installed J8 grounds PA7, which the machine reads as 0. PinMAME's `pia2a_r` returns `core_getDip(0) << 7` for that bit under the shared comment "Jumper W7", and its default is 0.
