# Sega GoldenEye (1996), later manual revision: Aux. port, magnet processor and satellite motor relay

Source: Sega Pinball *GoldenEye* operations manual, `Sega_1996_Goldeneye_Manual_with_paginated_schematics.pdf`,
PDF page 102, printed page 90, Backbox I/O Power Driver Board Detailed Wiring Diagram; PDF page 105, printed page 93, Playfield Magnet
Processor / Driver Diagram; PDF page 126, printed page 114, I/O Power Driver Board Schematic (Sheet 4 of 5). Read from 300 dpi renders.

## I/O board connector J2 (PDF 102)

| Pin | Printed name and wire | Goes to |
| --- | --- | --- |
| 1 | OUTPUT 0 ORG/BRN | magnet driver and printer interface |
| 2 | OUTPUT 1 ORG/RED | magnet driver and printer interface |
| 3 | OUTPUT 2 ORG/BLK | printer interface |
| 4 | KEY | - |
| 5 | OUTPUT 3 ORG/YEL | printer interface |
| 6 | OUTPUT 4 ORG/GRN | printer interface |
| 7 | OUTPUT 5 ORG/BLU | printer interface |
| 8 | OUTPUT 6 ORG/VIO | printer interface |
| 9 | OUTPUT 7 ORG/GRY | printer interface |
| 10 | PRNTR ENABLE ORG/WHT | printer interface |

## I/O board connector J3 (PDF 102)

| Pin | Printed name and wire | Signal on PDF 126 | Goes to |
| --- | --- | --- | --- |
| 1 | PRNTR BUSY BRN | aux. input bit 0 | printer interface |
| 2-7 | N/U | aux. input bits 1-6 | - |
| 8 | KEY | - | - |
| 9 | PRNTR CLK BRN/WHT | BSTB | printer interface |
| 10 | PRNTR CNTL GRN/WHT | CSTB | printer interface |
| 11 | MAG CLK BLU/WHT | DSTB | ends short of the magnet driver |
| 12 | MAG CLR WHT/BRN/BLK | ESTB | magnet driver |

The printer interface is a box marked CABINET. On PDF 126 the strobes BSTB, CSTB, DSTB, ESTB and ASTB leave latch U206, whose bit 0 drives the
G.I. relay.

## Magnet processor board, "MAGNET PROCESSOR BOARD, 2X 520-5143-00" (PDF 105)

| Board pin | Printed signal | Comes from or goes to |
| --- | --- | --- |
| J1-1, J1-2 | +50V | power |
| J1-3, J1-4, J1-13 | GND. | ground |
| J1-5 | switch matrix column | GRN/ORN |
| J1-6 | KEY | - |
| J1-7 | FLP. SW. | WHT/GRY, switch matrix row |
| J1-8 | FLP. EN. | I/O board J2-2 |
| J1-9 | SAT SW. | WHT/VIO, switch matrix row |
| J1-10 | SAT. EN. | I/O board J2-1 |
| J1-11 | RESET | I/O board J3-12 |
| J1-12 | 9VAC | supply |
| J1-14 | +5V | supply |
| J2-3, J2-1 | BETWEEN-FLIPPERS MAGNET | magnet and ground |
| J3-1, J3-3 | SATELITE MAGNET | magnet and ground |

The board's processor is a PIC16C54. Nothing else of the I/O board's J2 or J3 reaches this board.

## Satellite motor relay (PDF 102)

SOL 21, VIO/GRN from J7-7, runs to the coil of a relay board printed "RELAY BOARD 520-5010-00", whose other coil end takes 20 VDC from J7-1. The
relay's N.O. contact carries BLK/YEL to J11 and its common carries WHT to the motor; N.C. is N/U. The motor's other wire is YEL/BLK to J10-10.

## Other lines of PDF 102

SOL 8 "Not Used (Optional)", Q8 "KNOCKER". The flash lamps read: FL 1 INSERT X 1, BOTTOM L & R X 2; FL 2 INSERT X 2, MAGNET X 1; FL 3 INSERT X 1, LOW LEFT
X 2; FL 4 INSERT X 2, SATTELITE X 2; FL 5 INSERT X 2, LOW RT X 2; FL 6 INSERT X 1; FL 7 INSERT X 1, BACK PANEL X 2 UP LEFT X 1; FL 8 INSERT X 1, BACK PANEL X 1
UP RT X 2.
