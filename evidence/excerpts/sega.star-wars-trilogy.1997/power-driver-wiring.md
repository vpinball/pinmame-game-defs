# Star Wars Trilogy — Backbox I/O Power Driver Board Detailed Wiring Diagram

Read from `Sega_1997_Star_Wars_Trilogy_Manual.pdf` (IPDB 4054), PDF page 91, printed Section 5, Chapter 1 page 88, from a
300 dpi render. The page draws the I/O Power Driver Board 520-5137-01 with the driver, wire and load of every output of J6-J9,
the bridge supplies, the G.I. relay and the optional printer connectors J2 and J3. Wire colours keep the page's slash form.

## J6

| Pin | Driver label | Transistor | Wire | Load | Coil or bulb |
| --- | --- | --- | --- | --- | --- |
| 1 | Coil Magnet Slide | Q25 | BLK/BRN | COIL 24 (sic) | 23-800, on the BRN 20V DC line |
| 2 | Coil Tie Ftr. Shake | Q26 | BLK/RED | COIL 25 (sic) | 31-1500, on the BRN 20V DC line |
| 3 | Flash: Tie Ftr. X2 | Q27 | BLK/ORG | FLASH 3 | #89 X 2 |
| 4 | Flash: Rt. Ramp X1 | Q28 | BLK/YEL | FLASH 4 | #89 X 1 |
| 5 | Flash: Top VUK X1 | Q29 | BLK/GRN | FLASH 5 | #89 X 1 |
| 6 | Flash: Darth X4 | Q30 | BLK/BLU | FLASH 6 | #89 X 4 |
| 7 | Flash: Super JP X1 | Q31 | BLK/VIO | FLASH 7 | #89 X 1 |
| 8 | Flash: Pops X4 | Q32 | BLK/GRY | FLASH 8 | #89 X 4 |
| 10 | (supply) | | ORG | 20V DC, J6-P10 I/O BOARD | every bulb group |

## J7

| Pin | Driver label | Transistor | Wire | Load | Coil |
| --- | --- | --- | --- | --- | --- |
| 1 | (supply) | | BRN | 20V DC, J7-P1 I/O BOARD | |
| 2 | (Mini-Magnet) X-Wing Diverter | Q17 | VIO/BRN | COIL 17 | 31-1500 |
| 3 | X-Wing Motor Relay | Q18 | VIO/RED | COIL 18 | Relay Board (24V DC 10A DPDT) 520-5010-00 (located under P/F) |
| 4 | NOT USED | Q19 | (VIO/ORG) | COIL 19 | dashed box "NOT COIL AT THIS LOCATION" |
| 6 | (Drop Target) 4-Bank #1 (Top) Down | Q20 | VIO/YEL | COIL 20 | 32-1800 |
| 7 | (Drop Target) 4-Bank #2 Down | Q21 | VIO/GRN | COIL 21 | 32-1800 |
| 8 | (Drop Target) 4-Bank #3 Down | Q22 | VIO/BLU | COIL 22 | 32-1800 |
| 9 | (Drop Target) 4-Bank #4 (Bot) Down | Q23 | VIO/BLK | COIL 23 | 32-1800 |
| 10 | Optional Coin Meter | Q24 | (VIO/GRY) | COIL 24 | dashed box "COIL NOT USED (OPTIONAL)", CABINET; RED +5V DC from J16-P7 |

X-Wing motor: the relay board's N.O. contact takes BLK/ORG 24V AC from J11-P2 I/O BOARD, its COMM contact runs on WHT to the
"X-Wing Motor (Playfield)", and the motor returns on YEL/BLK 24V AC to J10-P10 I/O BOARD. The N.C. contact is marked N.U.

## J8

| Pin | Driver label | Transistor | Wire | Load | Coil |
| --- | --- | --- | --- | --- | --- |
| 1 | Trough Up-Kicker | Q1 | BRN/BLK | COIL 1 | 24-940 |
| 3 | Auto Launch | Q2 | BRN/RED | COIL 2 | 23-700 |
| 4 | 4-Bank Drop Target Reset | Q3 | BRN/ORG | COIL 3 | 24-940 |
| 5 | (Standard) Top VUK | Q4 | BRN/YEL | COIL 4 | 24-940 |
| 6 | X-Wing Cannon | Q5 | BRN/GRN | COIL 5 | 23-800 |
| 7 | (Super) Bottom VUK | Q6 | BRN/BLU | COIL 6 | 23-800 |
| 8 | (Magna-Diverter) Ramp Magnet | Q7 | BRN/VIO | COIL 7 | 22-650 (Magnet), BLK to a 3A Slo-Blo "located under playfield", then VIO/YEL 50V DC from J10-P3 I/O BOARD |
| 9 | European Token Dispenser | Q8 | (BRN/GRY) | COIL 8 | dashed box "COIL NOT USED (OPTIONAL)" |

Coils 1-6 and 9-14 share the YEL/VIO 50V DC line, J10-P4/5 I/O BOARD.

## J9

| Pin | Driver label | Transistor | Wire | Load | Coil |
| --- | --- | --- | --- | --- | --- |
| 1 | Top Turbo Bumper | Q9 | BLU/BRN | COIL 9 | 26-1200 |
| 2 | Left Turbo Bumper | Q10 | BLU/RED | COIL 10 | 26-1200 |
| 4 | Right Turbo Bumper | Q11 | BLU/ORG | COIL 11 | 26-1200 |
| 5 | Left Slingshot | Q12 | BLU/YEL | COIL 12 | 26-1200 |
| 6 | Right Slingshot | Q13 | BLU/GRN | COIL 13 | 26-1200 |
| 7 | Bottom Turbo Bumper | Q14 | BLU/BLK | COIL 14 | 26-1200 |
| 8 | Left Flipper (50v RED/YEL) | Q15 | ORG/GRY | COIL 15 | 22-1080, GRY/YEL to a 3A Slo-Blo, then RED/YEL 50V DC from J10-P1/2 |
| 9 | Right Flipper (50v RED/YEL) | Q16 | ORG/VIO | COIL 16 | 22-1080, BLU/YEL to a 3A Slo-Blo, then RED/YEL 50V DC from J10-P1/2 |

"Flipper Fuses located by assemblies."

## Bridges

- BRIDGE 1, 50V HIGH CURRENT COILS: F6 7A; F21 3A to the 50V DC HIGH POWER line; F20 3A to "Magnet" J10-P3.
- BRIDGE 2, 20V LOW CURRENT COILS: F7 5A, 20V DC LOW POWER.
- BRIDGE 20, CONTROLLED LAMPS: F22 8A, 18V DC to J13-P10.
