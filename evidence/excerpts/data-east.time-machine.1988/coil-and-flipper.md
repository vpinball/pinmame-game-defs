# Time Machine coil chart, location drawing, wiring and the switched coils

Source: the English manual of 64 pages from IPDB (SHA-256 `93b6594b…`, recorded with the manual's source). Read from renders of the pages. A PDF page is the printed page plus 6. Coil tests and location drawing on PDF page 32 (printed 26), coil wiring on 33 (27) and 38 (32), switched coils and flippers on 39 (33).

## Coil wiring (PDF page 33)

Circuits 1 to 4 drive a coil in the left and another in the right bank. The wire from the CPU board goes to the power board (PPB), and two diodes there split it. Circuits 5 to 8 have a device in the left bank only.

| Side | Circuit | Transistor | CPU output and wire | On the PPB | Wire to the device | Device | Type | Supply |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L | 01 | Q46 | CN11-1 GRY-BRN | J1-1, D-9 | J9-5 VIO-BRN | KLACKER | 29-900 | BRN, J6-3, +32 V |
| R | 01 | Q46 | CN11-1 GRY-BRN | J1-1, D-1 | J2-9 BLK-BRN | OUTHOLE | 23-840 | ORN, J6-4 and 5, +32 V |
| L | 02 | Q45 | CN11-3 GRY-RED | J1-2, D-10 | J9-6 VIO-RED | CHIME-1 | 27-1400 | BRN |
| R | 02 | Q45 | CN11-3 GRY-RED | J1-2, D-2 | J2-8 BLK-RED | TROUGH | 23-840 | ORN |
| L | 03 | Q44 | CN11-4 GRY-ORN | J1-3, D-11 | J9-7 VIO-ORN | CHIME-2 | 27-1400 | BRN |
| R | 03 | Q44 | CN11-4 GRY-ORN | J1-3, D-3 | J2-7 WHT-ORN to J8-1, transistor Q5, J8-2 BLK-ORN | SUPER VERTICAL UP KICKER | 23-800 | YEL-VIO, J7-6 and 7, +50 V |
| L | 04 | Q43 | CN11-5 GRY-YEL | J1-4, D-12 | J9-8 VIO-YEL | CHIME 3 | 27-1400 | BRN |
| R | 04 | Q43 | CN11-5 GRY-YEL | J1-4, D-4 | J2-6 BLK-YEL | BALL LOCK | 24-900 | ORN |
| L | 05 | Q42 | CN11-6 GRY-GRN | J1-5, R-5 | J9-9 VIO-GRN | FLASH NO.1 | NO.906 (4) | BRN, J6-1 and 2, +32 V |
| L | 06 | Q41 | CN11-7 GRY-BLU | J1-6, R-6 | J9-10 VIO-BLU | FLASH NO.2 | NO.906 (4) | BRN |
| L | 07 | Q40 | CN11-8 GRY-VIO | J1-7, R-7 | J9-11 VIO-BLK | FLASH NO.3 | NO.906 (4) | BRN |
| L | 08 | Q39 | CN11-9 GRY-BLK | J1-8, R-8 | J9-12 VIO-GRY | FLASH NO.4 | NO.906 (2), NO.89 (2) | BRN |
| | 09 | Q30 | CN12-1 BRN-BLK | J1-9, R-9 | J9-13 BRN-BLK | FLASH NO.5 | NO.906 (2), NO.89 (2) | RED, power supply CN13-6 |
| | 10 | Q29 | CN12-2 BLK-RED | J6-9, relay K1 | J6-7 RED-WHT | LEFT/RIGHT COIL RELAY | K1 | power supply CN13-5 |
| | 11 | Q28 | CN12-4 BRN-ORN | | | GENERAL ILLUM. RELAY | K1 | power supply CN7-1 and CN7-3 |
| | 12 | Q27 | CN12-5 BRN-YEL | J1-10, R-10 | J9-14 | FLASH NO.6 | NO.906 (2), NO.89 (2) | RED |
| | 13 | Q26 | CN12-6 BRN-GRN | J1-12, R-11 | J9-15 | FLASH NO.7 | NO.906 (2), NO.89 (2) | RED |
| | 14 | Q25 | CN12-7 BRN-BLU | J1-13, R-12 | J9-1 | FLASH NO.8 | NO.906 (2), NO.89 (2) | RED |
| | 15 | Q24 | CN12-8 BRN-VIO | J1-14, R-13 | J9-2 | FLASH NO.9 | NO.906 (2), NO.89 (2) | RED |
| | 16 | Q23 | CN12-9 WHT-GRY | J8-3, transistor Q4 | J8-4 BRN-GRY | LASER KICK | 23-800 | VIO-YEL, J7-2 and 3, +50 V |

**Nothing is connected to the right bank of circuits 05 to 08.** PDF page 33 draws no such branch. PDF page 38 (printed 32) draws the four diodes of the PPB and leads them to J2 pins 5, 4, 2 and 1, each marked `N.C.`, and the back box wiring (PDF page 37) marks SOL 5R, 6R, 7R and 8R `N.C.` at the same connector.

On PDF page 38 relay K1 has two poles: one puts +32 V on BRN (the left bank) at rest and on ORN (the right bank) when it pulls, the other puts +50 V on YEL-VIO, the supply of the Super VUK, when it pulls. The back box wiring leads the BRN supply of the klacker and the chimes, J6-3, to `CABINET` and the other two BRN wires to `PLAYFIELD`.

## Coil tests (PDF page 32)

The text speaks of sixteen regular drivers and of coil 10, which switches `+34 volts` between the left and the right set of drives 1 to 8, and says that this `effectively provides 23 regular coils`. It does not name the right set of 5 to 8.

The location drawing has circles at:

| Callout | Points at |
| --- | --- |
| 7L, 6L, 5L | the ten lamps of the centre ramp, which from the rear are 7L, 6L, 5L, 7L, 6L, 5L, 7L, 6L, 5L and 7L; 6L and 5L also at the large insert in the middle |
| 8L | the left hot dog insert; the dome in the left rear corner; the dome at the left edge |
| 9 | the right hot dog insert; the dome in the right rear corner; the dome at the right edge |
| 12, 13, 14, 15 | two round inserts of the board each, and two lamps each on the insert board behind the back glass, which is drawn beside the playfield |
| 16 | the foot of the left outlane |
| 1R, 2R | the outhole at the front edge; the end of the trough at the shooter lane |
| 3R, 4R | the Super VUK; the lock at the left edge |
| SP1, SP2, SP4 | the centre, the right and the left pop bumper |
| SP3, SP5 | the left and the right slingshot |

## The switched coils (PDF pages 32 and 39)

| Printed | Description | Coil wire, CPU output | Supply | Trigger wire, CPU input | Transistor | Type |
| --- | --- | --- | --- | --- | --- | --- |
| SP1 | RIGHT POP BUMPER | BLU-ORN, CN19-3 | RED, CN3-6 | ORN-BLK, CN18-2 | Q8 | 23-800 |
| SP2 | CENTER POP BUMPER | BLU-RED, CN19-4 | RED, CN3-6 | ORN-RED, CN18-3 | Q9 | 23-800 |
| SP3 | LEFT SLINGSHOT | BLU-YEL, CN19-6 | RED, CN3-6 | ORN-YEL, CN18-4 | Q10 | 23-800 |
| SP4 | LEFT POP BUMPER | BLU-BRN, CN19-7 | RED, CN3-6 | ORN-BRN, CN18-5 | Q11 | 23-800 |
| SP5 | RIGHT SLINGSHOT | BLU-GRN, CN19-8 | RED, CN3-6 | ORN-GRN, CN18-8 | Q12 | 23-800 |
| SP6 | NOT USED | CN19-9 | CN3-6 | CN18-9 | Q13 | |

The table of page 32 and the wiring of page 39 give SP1 to the right and SP2 to the centre pop bumper. Only the location drawing of page 32 has the two numbers the other way round, so it is the drawing that is wrong.

On page 39 each slingshot has two trigger contacts in parallel and each pop bumper one, all drawn open. Their common side is WHT, CN18-6, ground.

CPU sheet 3 (PDF page 45) draws the six transistors as SWITCHED SOL. DRV. 1 to 6: only the trigger input and the enable line reach their gates. The board is the one of Laser War (excerpt `evidence/excerpts/data-east.laser-war.1987/coil-chart.md`).

## Flippers (PDF pages 32 and 39)

| Side | Ground from the CPU relay | Cabinet button to the coil | Supply | Coil |
| --- | --- | --- | --- | --- |
| Left | ORN-BLU, CN19-2 (cabinet page: ORN-GRY) | BLU-GRY, plug 1M/F pin 24 | GRY-YEL, PPB J7-5 | 22-750/30-2600, 090-5011-00 |
| Right | ORN-RED, CN19-1 (cabinet page: ORN-VIO) | BLU-VIO, plug 1M/F pin 21 | BLK-WHT, PPB J7-1 and 2 | 22-750/30-2600, 090-5011-00 |

Page 39 draws an end-of-stroke contact in each coil circuit, closed at rest. It also draws an upper right flipper on WHT-BLK at plug pin 19. The cabinet page has no wire there and the parts list no such flipper: it is not fitted.

## Coil parts (PDF page 32)

| Quantity | Coil | Part |
| ---: | --- | --- |
| 7 | 23-800 | 090-5001-00 |
| 1 | 24-900 | 090-5002-00 |
| 2 | 23-840 | 090-5005-00 |
| 2 | 22-750/30-2600 | 090-5011-00 |
| 3 | 27-1400 | 090-5015-00 |

The parts table of the chime assembly (`500-5123-00`, PDF page 62) prints `SOLENOID-29-2000` for the same part 090-5015-00, three of them. The one of the clicker assembly (`515-5164-00`, PDF page 59) prints `COIL 24-9000`, 090-5002-00, where the coil wiring has 29-900 for the klacker.
