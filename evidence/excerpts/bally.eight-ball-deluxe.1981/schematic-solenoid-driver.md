# Eight Ball Deluxe - solenoid driver and solenoid expander

Transcribed from `Bally_1981_Eight_Ball_Deluxe_Installation_And_General_Game_Operating_Instructions_Model_1220_with_schematics_OCR_searchable.pdf`, PDF page 46 (sheet W-1183-32c, #1220) and PDF page 50 (sheet W-1251 b, solenoid expander AS-2518-66).

## Momentary solenoids

U2, a one-of-sixteen decoder on PB0-PB3; output `n` is public coil `n + 1`. Output 15 is OPEN.

| Decoder output | Public coil | Transistor | Pin | Printed function |
| --- | --- | --- | --- | --- |
| 0 | 1 | Q2 | A3J2-4 | BOTTOM THUMPER BUMPER |
| 1 | 2 | Q1 | A3J2-9 | RIGHT THUMPER BUMPER |
| 2 | 3 | Q5 | A3J2-10 | LEFT THUMPER BUMPER |
| 3 | 4 | Q6 | A3J2-11 | LEFT SLINGSHOT |
| 4 | 5 | Q7 | A3J2-12 | RIGHT SLINGSHOT |
| 5 | 6 | Q3 | A3J2-5 | KNOCKER |
| 6 | 7 | Q4 | A3J1-5 | SINGLE DROP TAR. RESET |
| 7 | 8 | Q8 | A3J5-10 | 7 DROP TARGET RESET OR SAUCER |
| 8 | 9 | Q13 | A3J5-12 | 1,9 DROP TARGET OR OUTHOLE KICKER |
| 9 | 10 | Q14 | A3J5-11 | 2,10 DROP TARGET OR 4 DROP TAR. RESET |
| 10 | 11 | Q9 | A3J5-9 | 3,11 DROP TARGET |
| 11 | 12 | Q10 | A3J5-15 | 4,12 DROP TARGET |
| 12 | 13 | Q12 | A3J5-13 | 5,13 DROP TARGET |
| 13 | 14 | Q11 | A3J5-14 | 6,14 DROP TARGET |
| 14 | 15 | Q16 | A3J5-8 | 7,15 DROP TARGET |

Second pins of the same transistors: A3J1-3 (Q2) N/U, A3J1-2 (Q1) N/U, A3J2-6 (Q16) N/U, A3J3-7 (Q16) and A3J3-4 (Q3) without a name.

## Continuous solenoids

| Line | Public coil | Transistor | Pin | Printed function |
| --- | --- | --- | --- | --- |
| PB4 CONT. 2 | 17 | Q17 | A3J5-7 | N/U |
| PB5 CONT. 4 COIN LOCK OUT | 18 | Q19 | A3J2-8 | COIN LOCKOUT |
| PB6 CONT. 1 FLIPPER DISABLE | 19 | Q15 | on the board: relay K1 | FLIPPER ENABLE RLY. |
| PB7 CONT. 3 | 20 | Q18 | A3J2-15, A3J5-3, A3J3-9 | N/U |

K1 has two contacts: A3J2-2 (TO LEFT FLIPPER BUTTON) to A3J1-8 (TO LEFT FLIPPER COIL), and A3J2-1 (TO RIGHT FLIPPER BUTTON) to A3J1-9 (TO RIGHT FLIPPER COIL).

## Solenoid expander

A lamp driver SCR pulls J1-2 (LAMP DRIVER SCR) low. The lamp of an MOC 3011 between J1-1 (SWITCHED ILL BUSS, through R1, 330 ohm) and J1-2 then turns on the triac that grounds the relay coil K1, which is fed from J1-9 (+43 VDC); J1-3 is GND. The relay's common contact is jumpered to J1-9. It is drawn resting on the contact to J1-7; the other contact goes to J1-5. A #44 lamp is drawn between the switched illumination bus and the SCR.
