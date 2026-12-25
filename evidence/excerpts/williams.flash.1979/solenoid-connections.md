# Flash solenoid connections

Williams Flash instruction manual, March 1979, PDF and printed page 29, Figure 12, joined with the connector charts of pages 32 to 36 by wire color. The figure prints one box per solenoid, not a table. It notes that the numbers in brackets are the driver transistors.

| No. | Function | Coil wire | Connections | Driver transistor | Part |
| --- | --- | --- | --- | --- | --- |
| 01 | Ball Release | GRY-BRN | 2P11-4, 8P3-17 | Q15 | SA-23-900-DC |
| 02 | 5-Bank 1-3 (Top) Reset | GRY-RED | 2P11-5, 8P3-18 | Q17 | SA3-23-900-DC |
| 03 | 5-Bank 4, 5 (Bottom) Reset | GRY-ORN | 2P11-7, 8P3-19 | Q19 | SA3-23-900-DC |
| 04 | 3-Bank Reset | GRY-YEL | 2P11-8, 8P3-20 | Q21 | SA3-23-900-DC |
| 05 | Eject Hole | GRY-GRN | 2P11-9, 8P3-21 | Q23 | SG-23-900-DC |
| 06 | "FLASH" Lights | GRY-BLU | 2P11-3, 8P3-22 | Q25 | -- |
| 07 | Not Used | GRY-VIO | 2P11-2, 8P3-23 | Q27 | -- |
| 08 | Not Used | GRY-BLK | 2P11-1, 8P3-24 | Q29 | -- |
| 09 | Sol. 9 Sound | BRN-BLK | 2P9-9, 7P1-11, 10P3-3 | Q31 | -- |
| 10 | Sol. 10 Sound | BRN-RED | 2P9-7, 7P1-12, 10P3-2 | Q33 | -- |
| 11 | Sol. 11 Sound | BRN-ORN | 2P9-1, 7P1-13, 10P3-5 | Q35 | -- |
| 12 | Sol. 12 Sound | BRN-YEL | 2P9-2, 7P1-14, 10P3-4 | Q37 | -- |
| 13 | Sol. 13 Sound | BRN-GRN | 2P9-3, 7P1-15, 10P3-7 | Q39 | -- |
| 14 | Credit Knocker | BRN-BLU | 2P9-4, 7P1-16 | Q41 | SA2-23-900-DC |
| 15 | Not Used | BRN-VIO | 2P9-5, 7P1-17 | Q43 | -- |
| 16 | Coin Lockout | BRN-GRY | 2P9-6, 7P1-18, 7P2-4 | Q45 | SM-35-4000-DC |

The special solenoids each have a switch wire and a coil wire. They stand in this order in the figure:

| No. | Function | Switch wire | Coil wire | Driver transistor | Part | Coil connections | Switch connections |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 18 | Left Jet Bumper | ORN-BRN | BLU-BRN | Q2 | SG-23-900-DC | 2P12-7, 8P3-11 | 2P13-5, 8P3-5 |
| 17 | Right Jet Bumper | ORN-RED | BLU-RED | Q4 | SG-23-900-DC | 2P12-4, 8P3-12 | 2P13-3, 8P3-6 |
| 19 | Jet Bumper | ORN-BLK | BLU-ORN | Q6 | SG-23-900-DC | 2P12-3, 8P3-13 | 2P13-2, 8P3-7 |
| 20 | Right Kicker | ORN-YEL | BLU-YEL | Q8 | SG-23-900-DC | 2P12-6, 8P3-14 | 2P13-4, 8P3-8 |
| 21 | Left Kicker | ORN-GRN | BLU-GRN | Q10 | SG-23-900-DC | 2P12-8, 8P3-15 | 2P13-8, 8P3-9 |
| 22 | Not Used | ORN-BLU | BLU-BLK | Q12 | -- | 2P12-9 | 2P13-9 |

| Flipper | Enable wire | Coil wire | Part | Connections |
| --- | --- | --- | --- | --- |
| Right | ORN-VIO | BLU-VIO | SFL-20-300/30-800-DC | 2P12-1, 7P1-7 enable; 7P1-8, 8P3-3 coil |
| Upper | -- | BLK-BLU | SFL-20-300/30-800-DC | none printed |
| Left | ORN-GRY | BLU-GRY | SFL-20-300/30-800-DC | 2P12-2, 7P1-9 enable; 7P1-10, 8P3-4 coil |

- The box of 19 reads only "Jet Bumper"; the connector charts and the handbook write "Lower Jet Bumper". The part of 18 is printed "SG23-900-DC" there, and the box of 2 carries a stray "900" behind "Reset".
- "Typical wiring": a special switch closes its orange wire to BLK (GRD), and every coil hangs between its own wire and RED (B+), with a diode across it.
- The operators handbook 16P-486-102, Table 3, lists the same numbers and functions: 17 Right Jet Bumper, 18 Left Jet Bumper, 19 Lower Jet Bumper, 20 Right Kicker, 21 Left Kicker, and 7, 8, 15, 22 Not Used. A footnote to 6 says: "Flash" lamps glow dimly as part of normal operation.
