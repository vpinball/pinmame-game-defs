# Eight Ball - A3 solenoid driver: momentary outputs, continuous outputs and the flipper enable relay

Transcribed from `Bally_1977_Eight_Ball_Schematic_Diagram_paginated_but_not_split_into_halves.pdf`, PDF page 3, the "SOLENOID DRIVER VOLTAGE REGULATOR SCHEMATIC", part no. W-1183-3c, game 1118-E, "REG & SOLENOID DRIVE ASSEMBLY A3", read from the 300 ppi scan. Transcribed here: the momentary solenoid bank select, every momentary output, the continuous outputs, the flipper circuit and the notes. The two voltage regulators are not. "N/U" is printed with a handwritten U on several pins.

## Momentary solenoid bank select

U2 is a "74L154 BINARY TO ONE OF SIXTEEN DECODER". Connector J4 (code letter B) brings PB0 to pin 23 (A), PB1 to 22 (B), PB2 to 21 (C), PB3 to 20 (D) and CB2, "LOW WHEN SELECTED", to 19 (G2); J4 pins 6, 5, 4, 3 and 7 in that order.

## Momentary driver stages

Each decoder output runs through its resistor to a CA3081 array transistor and a diode to the base of its driver, whose collector is the output. The routes to the connector pins were followed line by line.

| U2 output | U2 pin | resistor | array | diode | driver | collector reaches |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | R57 | U1 | CR2 | Q2 (printed "SE9302 (X15)") | J2-4 (N/U), J1-3 (N/U) |
| 1 | 2 | R58 | U1 | CR1 | Q1 | J2-9 (CHIME 10), J1-2 (N/U) |
| 2 | 3 | R59 | U1 | CR5 | Q5 | J2-10 (CHIME 100) |
| 3 | 4 | R60 | U1 | CR6 | Q6 | J2-11 (CHIME 1000) |
| 4 | 5 | R61 | U1 | CR7 | Q7 | J2-12 (CHIME EXTRA) |
| 5 | 6 | R62 | U1 | CR3 | Q3 | J2-5 (N/U), J3-4 (KNOCKER) |
| 6 | 7 | R63 | U1 | CR4 | Q4 | J1-5 (OUT HOLE KICKER) |
| 7 | 8 | R64 | U3 | CR8 | Q8 | J5-10 (SIDE RETURN KICKER) |
| 8 | 9 | R65 | U3 | CR13 | Q13 | J5-12 (LEFT BUMPER) |
| 9 | 10 | R66 | U3 | CR14 | Q14 | J5-11 (RIGHT BUMPER) |
| 10 | 11 | R67 | U3 | CR9 | Q9 | J5-9 (BOTTOM BUMPER) |
| 11 | 13 | R68 | U3 | CR10 | Q10 | J5-15 (LEFT SLINGSHOT) |
| 12 | 14 | R69 | U3 | CR12 | Q12 | J5-13 (N/U) |
| 13 | 15 | R70 | U3 | CR11 | Q11 | J5-14 (RIGHT SLINGSHOT) |
| 14 | 16 | R71 | U4 | CR16 | Q16 | J5-8 (N/U), J2-6 (N/U), J3-7 (N/U) |
| 15 | 17 | *(blank)* | *(blank)* | *(blank)* | *(blank)* | printed "OPEN" |

## Continuous solenoid drivers

| A3 J4 pin | sheet label | PIA line | driver | output |
| --- | --- | --- | --- | --- |
| 8 | FLIPPER DISABLE | PB6, CONT. 1 | U4, CR15, Q15 SE9302 | the K1 coil (pins 8 and 7), "FLIPPER ENABLE RLY.", fed from 43 VDC, with CR20 across it |
| 11 | *(no label)* | PB4, CONT. 2 | U4, CR17, Q17 SE9302 | J5-7, N/U |
| 10 | *(no label)* | PB7, CONT. 3 | U4, CR18, Q18 SE9302 | J2-15, J5-3 and J3-9, each N/U |
| 9 | COIN LOCK OUT | PB5, CONT. 4 | U4, CR19, Q19 SE9302 | J2-8, "COIN LD." |

## Flipper circuit

| connector | sheet label |
| --- | --- |
| J2 pin 2 (C) | K1 contact 6, "LEFT FLIPPER SW.", "TO LEFT FLIPPER BUTTON" |
| J2 pin 1 (C) | K1 contact 5, "RIGHT FLIPPER SW.", "TO RIGHT FLIPPER BUTTON" |
| J1 pin 8 (P) | K1 contact 4, "TO LEFT FLIPPER COIL" |
| J1 pin 9 (P) | K1 contact 3, "TO RIGHT FLIPPER COIL" |
| J3 pin 5 (B) | the relay's 43 VDC feed, "TO A2J3-8" |

A dashed line joins the two contacts to the K1 coil. Each button reaches its flipper coil only through K1. The back box diagram connects A3J3-5 to A2J3-9, not to the A2J3-8 printed here.

## Notes printed on the sheet

> 1. E-710, LAMBDA - LAS 1405 / NATIONAL - LM323 K / FAIRCHILD - 78H05KC
> 2. J1-KK156-9PIN KEY PIN 7 / J2-KK156-15PIN KEY PIN 3 / J3-KK100-25PIN KEY PIN 2 / J4-KK100-12PIN KEY PIN 2 / J5-KK156-15PIN KEY PIN 6
> 3 PREFIX ALL REFERENCE DESIGNATIONS WITH "A3".
> 4 "U1","4","3" PINS 5 AND 15 ARE GROUNDED.
> 5 VOLTAGES SHOWN ARE FOR A GAME-UP CONDITION.
> 6. "U1","U3" AND "U4" ARE CA3081.
> 7. \* INDICATES 'AID' TEST POINT

"CONNECTOR CODE": C - ROUTE TO CABINET CONN; B - ROUTE TO BLACKBOX CONN; P - ROUTE TO PLAYFIELD CONN.
