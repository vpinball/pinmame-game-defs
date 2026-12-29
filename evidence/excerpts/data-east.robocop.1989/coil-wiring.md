# RoboCop coil wiring through the PPB board

Source: PDF page 38, read from a render. The page draws the CPU board's drivers, the PPB board, and the coils and flash lamps behind it.

## CPU to PPB board

| Driver | Transistor | CPU pin | Wire | PPB pin | Branches on the PPB board |
| --- | --- | --- | --- | --- | --- |
| 1 | Q46 | CN11-1 | GRY-BRN | J1-1 | 1L through R1 and D-9; 1R through D-1 |
| 2 | Q45 | CN11-3 | GRY-RED | J1-2 | 2L through R2 and D-10; 2R through D-2 |
| 3 | Q44 | CN11-4 | GRY-ORN | J1-3 | 3L through R3 and D-11; 3R through D-3 |
| 4 | Q43 | CN11-5 | GRY-YEL | J1-4 | 4L through R4 and D12; 4R through D4 |
| 5 | Q42 | CN11-6 | GRY-GRN | J1-5 | 5L through R5 and D13; 5R through D5 |
| 6 | Q41 | CN11-7 | GRY-BLU | J1-6 | 6L through R6 and D14; 6R through D6 |
| 7 | Q40 | CN11-8 | GRY-VIO | J1-7 | 7L through R7 and D15; a second branch through D7 |
| 8 | Q39 | CN11-9 | GRY-BLK | J1-8 | 8L through R8 and D16; a second branch through D8 |
| 9 | Q30 | CN12-1 | BRN-BLK | J1-9 | R9 |
| 10 | Q29 | CN12-2 | BLK-RED | J6-9 | relay K1 on the PPB board |
| 11 | Q28 | CN12-4 | BRN-ORN | (power supply board CN7-1) | RY1 GENERAL ILLUMINATION RELAY, SOL. 11 |
| 12 | Q27 | CN12-5 | BRN-YEL | J1-10 | R10 |
| 13 | Q26 | CN12-6 | BRN-GRN | J1-12 | R11 |
| 14 | Q25 | CN12-7 | BRN-BLU | J1-13 | R12 |
| 15 | Q24 | CN12-8 | BRN-VIO | J1-14 | R13 |
| 16 | Q23 | CN12-9 | WHT-GRY | J8-1 | Q5 TIP36C, output J8-2 |

## PPB connector J2, the coils of side R

| J2 pin | Wire | Coil |
| --- | --- | --- |
| 9 | BLK-BRN | OUTHOLE 1R 23-840 |
| 8 | BLK-RED | TROGH 2R 23-840 (printed so) |
| 7 | BLK-ORN | MIDDLE EJECT 3R 27-1300 |
| 6 | (none printed) | BALL GUIDE EJECT 4R 27-1300 |
| 5 | BLK-YEL | RIGHT EJECT 5R 27-1300 |
| 4 | BLK-BLU | VERTICAL UP KICKER 6R 23-800 |
| 2 | (no wire drawn) | the branch of driver 7 through D7 ends at this pin |
| 1 | (no wire drawn) | the branch of driver 8 through D8 ends at this pin |

The six coils share ORN from +32 VR. The laser kick (LASER KICK 16, 23-800) hangs between J8-2, BRN-GRY, and +50 V, VIO-YEL.

## PPB connector J9, the flash lamps

| J9 pin | Printed above it | Wire | Lamps | Bulbs |
| --- | --- | --- | --- | --- |
| 5 | 1L | VIO-BRN | JACKPOT FLASH | (3) NO.89, (1) NO.906 |
| 6 | 2L | VIO-RED | SPECIAL FLASH | (1) NO.906 |
| 7 | 3L | VIO-ORN | ED209 1MEG | (2) NO.89, (1) NO.906 |
| 8 | 4L | VIO-YEL | JONES FLASH | (1) NO.89, (1) NO.906 |
| 9 | 5L | VIO-GRN | BODD FLASH | (1) NO.89, (1) NO.906 |
| 10 | 6L | VIO-BLU | EMIL FLASH | (1) NO.89, (1) NO.906 |
| 11 | 7L | VIO-BLK | LEFT MIDDLE | (3) NO.89, (1) NO.906 |
| 12 | 8L | VIO-GRY | TOP LEFT | (1) NO.906 |
| 13 | 9 | BRN-BLK | MIDDLE BLUE | (2) NO.89, (2) NO.906 |
| 14 | 12 | BRN-YEL | MIDDLE RED | (2) NO.89, (2) NO.906 |
| 15 | 13 | BRN-GRN | RIGHT BLUE | (2) NO.89, (2) NO.906 |
| 1 | 14 | BRN-BLU | RAMP RED | (1) NO.89, (3) NO.906 |
| 2 | 15 | BRN-VIO | RAMP BLUE | (1) NO.89, (3) NO.906 |
| 3 | 16 | (no wire) | (none) | (none) |

The lamps of side L and of driver 9 share BRN, +32 VL; those of drivers 12 to 15 are fed from +32 V.
