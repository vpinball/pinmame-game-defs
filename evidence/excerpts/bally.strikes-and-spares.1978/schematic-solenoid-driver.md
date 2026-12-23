# Strikes and Spares - A3 solenoid driver and voltage regulator, sheet W-1183-8c

Transcribed from `Bally_1978_Strikes_and_Spares_Schematic_Diagram_paginated_but_not_split_into_halves.pdf`, PDF page 3 (sheet "W-1183-8c", "SOLENOID DRIVER VOLTAGE REGULATOR SCHEMATIC", "STRIKES & SPARES", 1135-E), read from native-resolution crops of the scan. The regulator half is left out.

## Momentary solenoids

J4 pins 6, 5, 4 and 3 (PB0-PB3) feed U2, "74L154 BINARY TO ONE OF SIXTEEN DECODER"; J4 pin 7 is "CB2 LOW WHEN SELECTED". PinMAME's public address is the decoder output plus one.

| Decoder output | Transistor | Printed load | Connector pins | Public address |
| --- | --- | --- | --- | --- |
| 0 | Q2 | *(blank)* | J2-4, J1-3 | 1 |
| 1 | Q1 | 10 CHIME | J2-9 (and J1-2) | 2 |
| 2 | Q5 | 100 CHIME | J2-10 | 3 |
| 3 | Q6 | 1000 CHIME | J2-11 | 4 |
| 4 | Q7 | EXTRA CHIME | J2-12 | 5 |
| 5 | Q3 | KNOCKER | J3-4 (and J2-5) | 6 |
| 6 | Q4 | OUTHOLE | J1-5 | 7 |
| 7 | Q8 | SAUCER | J5-10 | 8 |
| 8 | Q13 | LT BUMPER | J5-12 | 9 |
| 9 | Q14 | RT BUMPER | J5-11 | 10 |
| 10 | Q9 | BOTTOM BUMPER | J5-9 | 11 |
| 11 | Q10 | LT SLING SHOT | J5-15 | 12 |
| 12 | Q12 | *(blank)* | J5-13 | 13 |
| 13 | Q11 | RT SLING SHOT | J5-14 | 14 |
| 14 | Q16 | *(blank)* | J5-8, J2-6, J3-7 | 15 |
| 1111-15 | - | OPEN | - | - |

## Continuous solenoids

| J4 pin | Line | Transistor | Printed load | Connector pins | Public address |
| --- | --- | --- | --- | --- | --- |
| 11 | PB4 CONT. 2 | Q17 | N/U | J5-7 | 17 |
| 9 | COIN LOCK OUT PB5 CONT. 4 | Q19 | COIN LO. | J2-8 | 18 |
| 8 | FLIPPER DISABLE PB6 CONT. 1 | Q15 | K1 FLIPPER ENABLE RLY., diode CR20 | on the board; 43 VDC from J3-5, "TO A2J3-9" | 19 |
| 10 | PB7 CONT. 3 | Q18 | N/U | J5-3, J2-15, J3-9 | 20 |

K1's two contacts: J2-2 "LEFT FLIPPER SW." (TO LEFT FLIPPER BUTTON) to J1-8 "TO LEFT FLIPPER COIL", and J2-1 "RIGHT FLIPPER SW." (TO RIGHT FLIPPER BUTTON) to J1-9 "TO RIGHT FLIPPER COIL".

Notes on the sheet: "J1-KK156-9 PIN KEY PIN 7", "J2-KK156-15PIN KEY PIN 3", "J3-KK100-25PIN KEY PIN 2", "J4-KK100-12PIN KEY PIN 2", "J5-KK156-15PIN KEY PIN 6". "CONNECTOR CODE: C ROUTE TO CABINET CONN, B ROUTE TO BLACKBOX CONN, P ROUTE TO PLAYFIELD CONN" (the sheet's spelling).
