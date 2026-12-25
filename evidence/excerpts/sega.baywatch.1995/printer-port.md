# Baywatch: the printer port behind public 37-44

Curator; the manual was read from renders of `Baywatch_Manual.pdf` (SHA-256 `9545ae03f7ef1bcc41f3e5e08b6be996d581f9141b1f70228fe9969ba9ace400`). ROM places are addresses only.

## Backbox Wiring Diagram (PDF 87 / printed 83), CPU connector CN3

| Pin | Wire | Function |
| --- | --- | --- |
| 1 | ORG/GRY | DATA LINE TO PRINTER |
| 2 | ORG/VIO | DATA LINE TO PRINTER |
| 3 | ORG/BLU | DATA LINE TO PRINTER |
| 4 | ORG/GRN | DATA LINE TO PRINTER |
| 5 | ORG/YEL | DATA LINE TO PRINTER |
| 6 | KEY | KEY |
| 7 | ORG/BLK | DATA LINE TO PRINTER |
| 8 | ORG/RED | DATA LINE TO PRINTER |
| 9 | ORG/BRN | DATA LINE TO PRINTER |
| 10 | GRY/RED | CB2 METER STROBE |
| 11 | ORG/WHT | CA2 PRINTER BUSY |
| 12 | N.C. | N.C. |

On CN1 of the same board pin 5 is PRINTER STROBE (VIO) and pin 6 PRINTER CONTROL (VIO/WHT).

## Cabinet Wiring Diagram (PDF 86 / printed 82), PRINTER BOARD

A dashed box labelled PRINTER BOARD holds two connectors. The wires of CN1 are marked DATA LINES CPU CN3/1-9.

| Pin of CN1 | Wire | Pin of CN2 | From | Wire |
| --- | --- | --- | --- | --- |
| 1 | ORG/BRN | 1 | PS CN6/3 12 VDC | GRY/RED |
| 2 | ORG/RED | 2 | KEY | KEY |
| 3 | ORG/BLK | 3 | CPU CN1/6 PRINTER CONTROL | VIO/WHT |
| 4 | KEY | 4 | CPU CN1/5 PRINTER STROBE | VIO |
| 5 | ORG/YEL | 5 | CPU CN2/1 ENABLE | GRY/BLK |
| 6 | ORG/GRN | 6 | [blank] | N.C. |
| 7 | ORG/BLU | 7 | CPU CN3/11 CA2 PRINTER BUSY | ORG/WHT |
| 8 | ORG/VIO | 8 | [blank] | N.C. |
| 9 | ORG/GRY | 9 | PS CN6/10 +5VDC | GRY |
| | | 10 | CPU CN5/7 GRND | BLK |

## The printer is an option

- Printer Adjustments (PDF 34 / printed 30): Adj. 53, 'Quik': Printer Interface, "Allows the operator to print by pressing the Start Button." Adj. 54, Full: ALISON Interface, "Allows the operator to down load to a lap top and process the information. Special equipment is needed." Adj. 55, Reset: Reset Printer?, "Provides the operator with the ability to reset the printer option."
- Backbox - Parts (PDF 48 / printed 44) lists the CPU, PPB, power supply, sound, display and display controller boards, and Cabinet - Parts (PDF 49 / printed 45) the two flipper boards and a shaker motor board that is not used. Neither lists a printer or a printer board.

So the eight lines go to the plug of a printer board that the operator could add. No coil, lamp or other part of the game hangs on them.

## Which bit is on which pin

CPU Board Logic Diagram, sheet 2 of 4 (PDF 94 / printed 90): PIA 11B has PB0 on pin 9, PB1 on 8, PB2 on 7, PB3 on 5, PB4 on 4, PB5 on 3, PB6 on 2 and PB7 on 1, CA2 on 11 and CB2 on 10. This sheet is the general drawing of the board and not of this game: it names the pins SEG.A to SEG.G for the display board of earlier games and prints N.C. at pins 10 to 12. The game's own diagrams above decide what is connected.

## What the CPU ROMs write there

Every instruction that stores to `$2802`, port B of this PIA, in the CPU ROMs that were at hand:

| Driver | Member | CRC32 | Start-up | Printer routine |
| --- | --- | --- | --- | --- |
| baywatch | baycpua.400 | 89facfda | CLR 44DC, STAB 459E | STAA D886 |
| bay_d400 | baycpud.400 | 45019616 | CLR 44DC, STAB 459E | STAA D886 |
| bay_e400 | baycpua2.400 | 07b77fe2 | CLR 44DC, STAB 459E | STAA D886 |
| bay_d300 | baycpud.300 | c160f045 | CLR 44DD, STAB 459F | STAA D7DE |
| bay_402 | baycpua.402 | c5c7cc6d | CLR 44DC, STAB 459E | none |

The CPU ROMs of `bay_401`, `bay_f201` and `bay_g300` were not at hand.

The list also covers word stores that begin at `$2801` or `$2802` and pointers loaded with an address of this PIA; there are none.

The start-up stores clear the port and set its direction. The printer routine polls bit 6 of `$2801`, the flag that a transition on CA2 raises, before every character. When it never comes, the routine leaves through a message without storing to the port.

## What PinMAME publishes

`s11.c` at revision 46e1a01a: `pia2b_w` (lines 392-409) publishes port B as public 37-44, bit 0 as 37, because the driver sets `S11_PRINTERLINE`. The PIA's set-up (line 733) names no CA2 input, and the driver sets only CA1 and CB1 (lines 104-117). So the printer routine never gets its flag and the eight lines stay 0. The retained run of Adjustment 53, PRINTER INTERFACE, shows this: the ROM writes TRANSMITTING DATA, then CHECK CONNECTIONS, and none of 37-44 moves.

On other games of this board some ROMs drive a coin meter through port B. The five Baywatch ROMs have no store for it, and the diagram puts the meter on CB2. In the retained gameplay run of version 4.00 two coins are inserted at the left slot, and none of 37-44 moves.
