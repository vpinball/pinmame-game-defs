# RoboCop service buttons: wiring, board and use

Sources: PDF page 34, printed page 30, `Cabinet Wiring Diagram`; PDF page 43, printed page 39, `CPU Board Logic Diagram (Sheet 1 of 4)`; PDF pages 9, 13 and 21, printed pages 5, 9 and 17. The drawings were read from renders.

## Cabinet wiring diagram, coin door and cabinet switches

| CPU connector | Printed at the connector | Plug 1M/F pin | Wire | Goes to |
| --- | --- | --- | --- | --- |
| CN8-1 | SW DRIVE 1 | 11 | GRN-BRN | plumb tilt, start and, through plug 1F/M4 pin 3, the four coin-door matrix switches |
| CN10-1 | SW RETURN 1 | 12 | WHT-BRN | SW1 PLUMB TILT, through a diode |
| CN10-3 | SW RETURN 3 | 13 | WHT-ORN | SW3 START, through a diode |
| CN10-4 | SW RETURN 4 | 14 | WHT-YEL | 1F/M4 pin 4, SW4 RIGHT COIN, through a diode |
| CN10-5 | SW RETURN 5 | 15 | WHT-GRN | 1F/M4 pin 5, SW5 CENTER COIN, through a diode |
| CN10-6 | SW RETURN 6 | 16 | WHT-BLU | 1F/M4 pin 6, SW6 LEFT COIN, through a diode |
| CN10-7 | SW RETURN 7 | 17 | WHT-VIO | 1F/M4 pin 7, SW7 SLAM TILT, through a diode |
| CN10-9 | SW RETURN 8 | 18 | (none) | NC |
| CN14-1 | DIAGNOSTIC SWITCHES | 4 | BLK-RED | MEMORY LOCK SWITCH, whose other side joins WHT |
| CN14-2 | DIAGNOSTIC SWITCHES | 3 | WHT | 1F/M4 pin 10, the common of STEP and FOR/REV |
| CN14-3 | DIAGNOSTIC SWITCHES | 1 | GRN | 1F/M4 pin 11 |
| CN14-4 | DIAGNOSTIC SWITCHES | 2 | BLU | 1F/M4 pin 12 |
| CN19-1 | FLIPPER GROUND FROM CPU RELAY | 20 | ORN-VIO | RIGHT FLIPPER SWITCH, other side BLU-VIO (21), SWITCHED GROUND FOR FLIPPERS |
| CN19-2 | FLIPPER GROUND FROM CPU RELAY | 23 | ORN-GRY | LEFT FLIPPER SWITCH, other side BLU-GRY (24), SWITCHED GROUND FOR FLIPPERS |

Every contact on the page is drawn open. The second service button's legend reads `FOR / REV`, with `(CLOSED)` printed below FOR and `(OPENED)` below REV: its contact is closed in Forward and open in Reverse. STEP has no such legend. The drawing leads STEP to 1F/M4 pin 11 and FOR/REV to pin 12.

## CPU sheet 1

| Connector | Printed | Path |
| --- | --- | --- |
| CN14-4 | ADVANCE | pull-up R8 4.7K to +5; R7 470 and C83 .01 to pin 8 of NOR gate 1F (LS02), output pin 10 to `ADV. (2-1C)` |
| CN14-3 | UP/DOWN | pull-up R5 4.7K to +5; R6 470 and C82 .01 to pin 5 of NOR gate 1F (LS02), output pin 4 to `UP/D (2-1C)` |
| CN14-1 | MEM PROT (with a bar) | pull-up R83 4.7K to +5; R32 and C158 .1 to MEM.PROTECT |
| CN14-2 | GND | ground |

The other input of both gates (pins 9 and 6) is the interrupt line, inverted by 6F (7404, pins 5 and 6). The sheet therefore has STEP on pin 4 and the direction button on pin 3, and the cabinet page the other way round. Both name the same two buttons; which wire goes to which pin changes nothing for either of them.

A closed contact pulls its input low, so its gate stands high between interrupts and falls with every interrupt. An open contact holds the gate low.

## What the program does with it

The interrupt routine reads the falling-edge flags of CA1 and CB1 of the PIA at $2800 (excerpt rom-pia-control-registers), so a closed contact sets the flag and an open one does not. PinMAME gives CA1 the inverse of public -7 and CB1 public -6 during an interrupt, and holds both high at all other times: public -7 at 1 is a closed STEP contact, and public -6 at 0 is a closed FOR/REV contact.

## The manual's words

- Printed page 5: `make sure that the FORWARD/REVERSE switch is in the FORWARD (up) position`, and `the forward/reverse push-button switch to the REVERSE (down) position`.
- Printed page 17: `make sure that the FORWARD/REVERSE push-button switch is set to REVERSE (down) and depress the STEP push-button switch. The Player displays will show the tollfree Customer Service number 1-800-KICKERS`.

In the retained runs public -6 stands at 0 after start-up. One press sets it to 1, and the next STEP shows the customer-service number: 1 is Reverse, the button down.
