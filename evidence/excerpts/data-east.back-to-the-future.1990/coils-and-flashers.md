# Back to the Future (Data East 1990): coils, flash lamps and flippers

Source: the manual of 60 pages from IPDB (SHA-256 `fe34e05b…`, recorded with the manual's source). Read from renders of the pages. A PDF page is the printed page plus 4. Coil tests and location drawing on PDF page 30 (printed 26), coil wiring on 31 (27) and 44 (40), special coils on 45 (41), CPU sheet 3 on 51 (47), flipper board on 59 (55).

## Drives 1 to 8

One transistor serves two loads. Each line from the CPU board goes to the power board (PPB), where two diodes split it. The `L` side is a group of flash lamps with a resistor, the `R` side a coil.

| Drive | Transistor | Control wire | CPU connector | L connector | L wire | L name | L bulbs | R connector | R wire | R coil | R coil type |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Q46 | GRY-BRN | CN11-1 | J9-5 | VIO-BRN | Green ramp entrance | (4) No.906 | J2-9 | BLK-BRN | Outhole | 23-840 |
| 2 | Q45 | GRY-RED | CN11-3 | J9-6 | VIO-RED | Yellow ramp entrance | (4) No.906 | J2-8 | BLK-RED | Ball trough eject | 23-840 |
| 3 | Q44 | GRY-ORN | CN11-4 | J9-7 | VIO-ORN | Red ramp entrance | (4) No.906 | J2-7 | BLK-ORN | Ball lock | 23-840 |
| 4 | Q43 | GRY-YEL | CN11-5 | J9-8 | VIO-YEL | Ball lock flash / lighting insert | (4) No.89 | J2-6 | BLK-YEL | Playfield eject | 23-840 |
| 5 | Q42 | GRY-GRN | CN11-6 | J9-9 | VIO-GRN | Top left Mini Mars / BTTF insert | (4) No.89 | J2-5 | WHT-GRN | VUK | 23-800 |
| 6 | Q41 | GRY-BLU | CN11-7 | J9-10 | VIO-BLU | Top left VUK flash lamps | (4) No.89 | J2-4 | BLK-BLU | Drop target reset | 23-800 |
| 7 | Q40 | GRY-VIO | CN11-8 | J9-11 | VIO-BLK | Center ramp / top left insert | (4) No.89 | J2-2 | - | - | - |
| 8 | Q39 | GRY-BLK | CN11-9 | J9-12 | VIO-GRY | Clocktower Mini Mars / top right insert | (4) No.89 | J2-1 | WHT-GRY | Knocker | 23-800 |

The names follow one of the two coil pages where they differ. PDF page 31 prints `TROUGH`, `PLAYER FIELD EJECT`, `BALL LOCK FLASH/LIGHTING INSERT` and `MCFLY FLASH`; page 44 prints `BALL TROUGH EJECT`, `PLAYFIELD EJECT`, `BALL LOCK & LIGHTENING INSERT` and `MARTY MCFLY FLASH`, and `GREEN FLASH AT RAMP ENTRANCE` and so on for drives 1 to 3.

The flash lamps take +32 V from J6-3 on BRN. The coils take +32 V from J6-4 and 5 on ORN, except two that take +50 V from J7-6 and 7 on YEL-VIO: J2-5 leads over J8-1 to transistor Q5, a TIP36C on the power board, and from J8-2 on BLK-GRN to the VUK; J2-1 leads over J8-3 to Q4, another TIP36C, and from J8-4 on BLK-GRY to the knocker. **Nothing is connected to the R side of drive 7**: PDF page 31 draws no such branch, 44 ends the diode at J2-2 without a wire.

Relay K1 on the power board, drive 10, has two poles. At rest it gives the power to the BRN wires, the flash lamps; when it pulls, to the ORN and the YEL-VIO wires, the coils.

Back box wiring, PDF page 43, names the same lines at J9 and J2. It calls J9-3 `DOC TARGET FLASH`, the one that the two coil pages call `MIDDLE RIGHT RAMP (MINI) MARS`.

## Flash lamps of their own drives

| Drive | Transistor | Control wire | CPU connector | PPB connector | Name |
| --- | --- | --- | --- | --- | --- |
| 9 | Q30 | BRN-BLK | CN12-1 | J9-13 | Right ramp flasher |
| 12 | Q27 | BRN-YEL | CN12-5 | J9-14 | Top right ramp Mini Mars |
| 13 | Q26 | BRN-GRN | CN12-6 | J9-15 | Spinner flasher |
| 14 | Q25 | BRN-BLU | CN12-7 | J9-1 | Marty McFly flash |
| 15 | Q24 | BRN-VIO | CN12-8 | J9-2 | Doc flash |
| 16 | Q23 | BRN-GRY | CN12-9 | J9-3 | Middle right ramp Mini Mars |

Each has (4) No.89 and a resistor on the power board, and takes +32 V from the power supply, CN3-6 and CN3-7, on RED. The wire does not change its colour at the power board.

## Relays

| Drive | Transistor | Control wire | CPU connector | Relay |
| --- | --- | --- | --- | --- |
| 10 | Q29 | BLK-RED | CN12-2 | Left/right coil relay K1 on the power board, J6-9; +32 V on J6-7 RED-WHT |
| 11 | Q28 | BRN-ORN | CN12-4 | General illumination relay on the power supply, CN7-1 and CN7-3 RED; K1 on PDF page 31, RY1 on 44 |

CPU sheet 3 prints CN12-3 for drive 10; both wiring pages print pin 2.

## Special coils

| Drive | Transistor | Wire | CPU connector | Coil | Table number | Table wire | Coil type |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SP1 | Q8 | BLU-ORN | CN19-3 | Right thumper bumper | 18 | BLU-ORN | 23-800 |
| SP2 | Q9 | BLU-RED | CN19-4 | Center thumper bumper | 19 | BLU-ORN | 23-800 |
| SP3 | Q10 | BLU-YEL | CN19-6 | Left slingshot | 20 | BLU-ORN | 23-800 |
| SP4 | Q11 | BLU-BRN | CN19-7 | Left thumper bumper | 21 | BLU-ORN | 23-800 |
| SP5 | Q12 | BLU-GRN | CN19-8 | Right slingshot | 22 | BLU-ORN | 23-800 |

Drive, transistor, wire and coil are those of the wiring diagram, PDF page 45. `Table` is the table `CPU Controlled Auxillary Solenoids` on PDF page 30, which agrees on coils, pins and transistors but prints the wire BLU-ORN in every row; the back box wiring has the five wires of the diagram. The table has a sixth row, 23 `NOT USED`, CN19-9, Q13, and the back box wiring marks that pin `N.C.` All coils take their power from the power supply, CN3-6, on RED.

The location drawing beside the table prints other numbers: 17 at the left bumper, 18 at the center one, 19 at the right one, 20 at the left slingshot and 21 at the right one. These are the addresses of the ROM's coil test.

## Where the CPU drives the special coils

CPU sheet 3, `CPU BOARD 3 OF 4 REV.B`. Six lines of the PIAs, each with a pull-up of 4.7K, go through a 7407 buffer and the array RA24 to one input of a NOR gate each. The other input of all six gates is the common enable. The gate's output reaches the transistor through a 2N4401. The sheet has no connector for a trigger switch. Back box wiring: the nine pins of CN18, the special switch inputs, are marked `N.U.`

| Drive | Source | Transistor | CPU connector |
| --- | --- | --- | --- |
| SP1 | PIA 8H pin 19 (CB2) | Q8 | CN19-3 |
| SP2 | PIA 9B pin 19 (CB2) | Q9 | CN19-4 |
| SP3 | PIA 11D pin 39 (CA2) | Q10 | CN19-6 |
| SP4 | PIA 8H pin 39 (CA2) | Q11 | CN19-7 |
| SP5 | PIA 11D pin 19 (CB2) | Q12 | CN19-8 |
| SP6 | PIA 9B pin 39 (CA2) | Q13 | CN19-9 |

## Flippers

| Flipper | Table coil type | Wiring coil type | Coil supply | Coil ground | Button ground |
| --- | --- | --- | --- | --- | --- |
| Left Flipper | 23-900 | 22-900 | Flipper board CN2-1, 2 GRY-YEL | CPU CN19-2 ORN-GRY | CN1-9 BLU-GRY |
| Right Flipper | 23-900 | 22-900 | Flipper board CN2-4, 5 BLU-YEL | CPU CN19-1 ORN-VIO | CN1-1 BLU-VIO |

For the right coil's supply the table on PDF page 30 prints `BLK-WHT CN1-1`, which is the board's power input; the two drawings of PDF page 59 agree on CN2-4, 5 BLU-YEL.

The flipper board has one circuit for each side: a one-shot timer gives the coil 50 VDC (BLK-WHT, PPB J7-1 and J7-5), and 8 VAC (GRY and GRY-GRN, power supply CN1-11 and 10) holds it `As long as the flipper button is activated`. The board also closes the matrix contacts: CN1-4 is switch drive 2, CN1-5 return 7 and CN1-3 return 8, which are switches 15 and 16. There is no end-of-stroke switch on any of these pages.

## Location drawing

On the board:

- 1A, 2A and 3A: from rear to front 3A, 2A, 1A, 3A, 2A, 1A at the left ramp and again at the right ramp.
- 4A at the left edge in front of the lock's cutout.
- 6A twice in the rear left corner, 9 twice in the rear right corner.
- 13 at the round window in front of the spinner. 14 twice at the left large window, 15 twice at the right one.
- 17, 18 and 19 at the left, center and right bumper; 20 and 21 at the slingshots.
- 1B at the outhole, 2B at the right end of the trough, 3B at the lock's cutout, 4B at the hole in the right rear, 5B at the hole in the left rear, 6B behind the drop targets.

In the box above the board, the back panel: 6A twice at the left end, 9 twice at the right end.

`Backbox Flash lamps`: 4A, 5A, 7A, 8A, 12, 13 and 16 three times each, 14 and 15 twice each.

5A, 7A, 8A, 12 and 16 have four bulbs in the wiring, three of them in the back box, and no number on the board or on the back panel.
