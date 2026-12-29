# Batman Forever: the printer port behind public 37-44

Curator; the manual was read from renders of `Sega_1995_Batman_Forever_Manual_with_schematics_duplicate_pages_33_34_missing_pages_143_144.pdf` (SHA-256 `e4ffe85699953dcaa7f1882eae8d0e3b4d01926d60039800965d62616d34d3d4`). ROM places are addresses only.

## Backbox Wiring Diagram (PDF 129 / printed 121), CPU connector CN3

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

## Cabinet Wiring Diagram (PDF 104 / printed 96), PRINTER BOARD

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
| 9 | ORG/GRY | 9 | PS CN6/10 +5VDC, GRY to a plug | GRY/WHT (+5VDC) |
| | | 10 | CPU CN5/7 GRND | BLK |

## The printer is an option

"SPECIAL EQUIPMENT IS REQUIRED FOR THIS MENU" stands over the chapter Go To Printer Menu (PDF 59 / printed 51). "A printer interface board, hand-held printer and/or a special software program is required to run this menu. Entering this menu and selection/activation of the Icons without this equipment/software will not affect the game." The chapter describes the adjustments 52 QUICK PRINTOUT, 53 FULL PRINTOUT and 54 Nº OF COPIES PRINTED.

So the eight lines go to the plug of a printer board that the operator could add. No coil, lamp or other part of the game hangs on them.

## Which bit is on which pin

CPU Board Logic Diagram, sheet 2 of 4 (PDF 132 / printed 124): PIA 11B has PB0 on pin 9, PB1 on 8, PB2 on 7, PB3 on 5, PB4 on 4, PB5 on 3, PB6 on 2 and PB7 on 1, CA2 on 11 and CB2 on 10. This sheet is the general drawing of the board and not of this game: it names the pins SEG.A to SEG.G for the display board of earlier games and prints N.C. at pins 10 to 12. The game's own diagrams above decide what is connected.

## What the CPU ROMs write there

Every instruction that stores to `$2802`, port B of this PIA, in the CPU ROMs that were at hand:

| Drivers | Members | CRC32 | Start-up | Printer routine |
| --- | --- | --- | --- | --- |
| batmanf, bmf_sp, bmf_time | batnova.401 | 4e62df4e | CLR 44FA, STAB 45BC | STAA DE39 |
| bmf_at, bmf_be, bmf_ch, bmf_cn | batnovh, batnovb, batnovs, batnovc.401 | acba13d7, 21309873, 4999d5f9, 99936537 | CLR 44FA, STAB 45BC | STAA DE39 |
| bmf_de, bmf_fr, bmf_it, bmf_jp | batnovg, batnovf, batnovi, batnovj.401 | dd37e99a, 4baa793d, 7053ef9e, eef9bef0 | CLR 44FA, STAB 45BC | STAA DE39 |
| bmf_nl, bmf_no, bmf_sv, bmf_uk | batnovd, batnovn, batnovt, batnove.401 | 6ae4570c, 79dd48b4, 854029ab, 80f6e4af | CLR 44FA, STAB 45BC | STAA DE39 |
| batmanf1 | batcpua.102 | aafba427 | CLR 44EB, STAB 45AD | STAA DBFB |
| batmanf2 | batcpua.202 | 3e2fe40b | CLR 44EB, STAB 45AD | STAA DC82 |
| batmanf3 | batcpua.302 | 5ae7ce69 | CLR 44E9, STAB 45AB | STAA DCFF |

The CPU ROMs of `batmanf5`, `batmanf501`, `bmf_it2`, `bmf_it3` and `bmf_nl302` were not at hand.

The list also covers word stores that begin at `$2801` or `$2802` and pointers loaded with an address of this PIA; there are none.

The start-up stores clear the port and set its direction. The printer routine polls bit 6 of `$2801`, the flag that a transition on CA2 raises, before every character. When it never comes, the routine leaves without storing to the port.

## What PinMAME publishes

`s11.c` at revision 46e1a01a: `pia2b_w` (lines 392-409) publishes port B as public 37-44, bit 0 as 37, because the driver sets `S11_PRINTERLINE`. The PIA's set-up (line 733) names no CA2 input, and the driver sets only CA1 and CB1. So the printer routine never gets its flag and the eight lines stay 0.

On other games of this board some ROMs drive a coin meter through port B. The ROMs above have no store for it, and the diagram puts the meter on CB2. In a retained run of each of the 18 sets, coins on the four coin inputs and the start button move none of 37-44.
