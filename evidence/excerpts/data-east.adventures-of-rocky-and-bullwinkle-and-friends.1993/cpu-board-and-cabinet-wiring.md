# The Adventures of Rocky and Bullwinkle and Friends (Data East 1993) - CPU jumpers, printer connector CN3 and the cabinet's wiring

`Data_East_1993_Adventures_of_Rocky_and_Bullwinkle_and_Friends_Full_Manual.pdf`, read from native-resolution (300 dpi) renders; the document has no text layer.

## CPU JUMPER TABLE (PDF 2)

| Game | CPU Version | ROM Location | Jumpers Installed | Jumpers Removed |
| --- | --- | --- | --- | --- |
| Rocky & Bullwinkle | Ver 3 | 5C | J1b,J3,J5,J5b,J6b,J7b,&J8 | J1a,J2,J4,J5a,J6a,&J7a |

The table's fourteen other rows are for other games and are left out. J8 is in the Installed column of every row.

## CPU Board Logic Diagram, sheet 2 (printed page 52, PDF 63 and 64)

- PIA `11B`, a 6821 selected at `2800`, has pin 9, `PA7`, on a line that `RA19-9`, 4.7K, pulls to +5. The jumper `J8` joins that line to ground.
- Port B of the same PIA leaves the board at CN3. The diagram heads the connector `CN3 TO CON. CN1 (MAS. DIS. BD)`:

| CN3 pin | Printed | PIA 11B |
| --- | --- | --- |
| 1 | (cut off at the fold) | PB7 |
| 2 | SEG. G (partly cut off) | PB6 |
| 3 | SEG. F | PB5 |
| 4 | SEG. E | PB4 |
| 5 | SEG. D | PB3 |
| 6 | KEY | |
| 7 | SEG. C | PB2 |
| 8 | SEG. B | PB1 |
| 9 | SEG. A | PB0 |
| 10 | N.C. | CB2 |
| 11 | N.C. | CA2 |
| 12 | N.C. | BLANKING (barred) |

The lines are the segment lines of an older alphanumeric display board, which this machine does not have.

## Backbox Wiring Diagram (printed page 45, PDF 49 and 50), CPU board

CN3 is bracketed `N.U. CN1` over pins 1 to 9. No pin has a wire or a wire colour, unlike the connectors in use on the same page.

| CN3 pin | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Printed | COMMA | G | F | E | D | KEY | C | B | A | CA2 | CB2 | BLANKING (barred) |

This page and the logic diagram print CA2 and CB2 the other way round.

| CN14 pin | Wire | Printed | To |
| --- | --- | --- | --- |
| 4 | BLU | FORWARD/REVERSE (REVERSE barred) | CABINET |
| 3 | GRN | STEP (barred) | CABINET |
| 2 | WHT | GND | CABINET |
| 1 | BLK-RED | MEM LOCK | CABINET |

## Cabinet Wiring Diagram (printed page 42, PDF 46)

| Switch | Contact | 1F/M4 | Wire | 1M/F | CPU |
| --- | --- | --- | --- | --- | --- |
| STEP | drawn open | 11 | GRN | 1 | CN14-3 |
| FOR / REV | drawn open | 12 | BLU | 2 | CN14-4 |
| (common of both) | | 10 | WHT | 3 | CN14-2 |
| MEMORY LOCK SWITCH | drawn open | | BLK-RED | 4 | CN14-1 |

Under `FOR / REV` the page prints `CLOSE ??????`: it does not say in which position of the button the contact is closed.

## CPU Board Logic Diagram, sheet 1 (printed page 51, PDF 61 and 62)

`CN14-4 UP/DOWN` and `CN14-3 ADVANCE` each have a 4.7K pull-up to +5 and each run through an LS02 NOR gate of `1F`, whose other input is the CPU's barred IRQ line, to PIA `11B`. A contact that closes to ground therefore makes the PIA's input change at every interrupt; an open one leaves it still.
