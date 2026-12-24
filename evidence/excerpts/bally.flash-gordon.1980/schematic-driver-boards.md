# Flash Gordon - lamp driver A5 and solenoid driver A3 circuits

Transcribed from `Flash Gordon Bally 1981 English Manual.pdf`: PDF pages 60 and 61, `A5 LAMP DRIVER SCHEMATIC`, W-1182-30, `FLASH GORDON`, `1215`, and pages 62 and 63, solenoid driver and voltage regulator `A3`, W-1183-30. The sheets carry the decoders, the transistors and the pins; the functions they print beside the pins are those of `lamp-driver-a5-connectors.md` and `solenoid-driver-a3-connectors.md`.

## Lamp driver A5

Each decoder U1-U4 is an MC14514CP, `BINARY TO ONE OF SIXTEEN`; output 15 of each is not connected. The last column is the public PinMAME lamp address, which is not printed: 16 x decoder + output + 1, as `src/wpc/by35.c` builds it.

| Decoder | Output | SCR | Pins | Public |
| --- | --- | --- | --- | --- |
| U1 | 0 | Q14 | J1-18 | 1 |
| U1 | 1 | Q12 | J1-19 | 2 |
| U1 | 2 | Q13 | J1-17 | 3 |
| U1 | 3 | Q8 | J1-23 | 4 |
| U1 | 4 | Q9 | J1-14 | 5 |
| U1 | 5 | Q10 | J1-15 | 6 |
| U1 | 6 | Q11 | J1-16 | 7 |
| U1 | 7 | Q4 | J1-28 | 8 |
| U1 | 8 | Q1 | J1-24 | 9 |
| U1 | 9 | Q2 | J1-25 | 10 |
| U1 | 10 | Q3 | J1-26 (N/U), J2-21 | 11 |
| U1 | 11 | Q7 | J1-27, J2-13 (N/U) | 12 |
| U1 | 12 | Q16 | J2-22 | 13 |
| U1 | 13 | Q5 | J2-16 | 14 |
| U1 | 14 | Q6 | J2-14 | 15 |
| U2 | 0 | Q29 | J1-1 | 17 |
| U2 | 1 | Q27 | J1-9 | 18 |
| U2 | 2 | Q28 | J1-8 | 19 |
| U2 | 3 | Q35 | J1-3 | 20 |
| U2 | 4 | Q34 | J1-2 | 21 |
| U2 | 5 | Q22 | J1-10 | 22 |
| U2 | 6 | Q26 | J1-7 | 23 |
| U2 | 7 | Q25 | J1-6 | 24 |
| U2 | 8 | Q24 | J1-5 | 25 |
| U2 | 9 | Q17 | J1-11 | 26 |
| U2 | 10 | Q23 | J1-4 (N/U), J2-8 | 27 |
| U2 | 11 | Q21 | J1-12, J2-12 (N/U) | 28 |
| U2 | 12 | Q15 | J2-23 | 29 |
| U2 | 13 | Q18 | J2-20 | 30 |
| U2 | 14 | Q19 | J2-15 | 31 |
| U3 | 0 | Q36 | J3-26 | 33 |
| U3 | 1 | Q38 | J3-25 | 34 |
| U3 | 2 | Q44 | J3-19 | 35 |
| U3 | 3 | Q49 | J3-17 | 36 |
| U3 | 4 | Q48 | J3-16 | 37 |
| U3 | 5 | Q37 | J3-23 | 38 |
| U3 | 6 | Q32 | J3-27 | 39 |
| U3 | 7 | Q20 | J1-13 | 40 |
| U3 | 8 | Q42 | J3-21 | 41 |
| U3 | 9 | Q41 | J3-20 | 42 |
| U3 | 10 | Q40 | J3-22, J2-9 (N/U) | 43 |
| U3 | 11 | Q39 | J3-24, J2-4 (N/U) | 44 |
| U3 | 12 | Q33 | J2-11 | 45 |
| U3 | 13 | Q30 | J2-6 | 46 |
| U3 | 14 | Q31 | J2-2 | 47 |
| U4 | 0 | Q57 | J3-1 | 49 |
| U4 | 1 | Q50 | J3-12 | 50 |
| U4 | 2 | Q51 | J3-15 | 51 |
| U4 | 3 | Q54 | J3-11 | 52 |
| U4 | 4 | Q55 | J3-9 | 53 |
| U4 | 5 | Q60 | J3-3 | 54 |
| U4 | 6 | Q59 | J3-4 | 55 |
| U4 | 7 | Q58 | J3-2 | 56 |
| U4 | 8 | Q56 | J3-10 | 57 |
| U4 | 9 | Q46 | J3-18 | 58 |
| U4 | 10 | Q52 | J3-13, J2-5 (N/U) | 59 |
| U4 | 11 | Q53 | J3-14, J2-3 (N/U) | 60 |
| U4 | 12 | Q47 | J2-10 | 61 |
| U4 | 13 | Q43 | J2-7 | 62 |
| U4 | 14 | Q45 | J2-1 | 63 |

J1-23 is printed `1K SUPER BONUS` here and on the playfield sheet, against `1K MINI BONUS` on the back box sheet.

## Solenoid driver A3

| Transistor | Pins | Function |
| --- | --- | --- |
| Q1 | J1-2; J2-9 (N/U) | 3 drop target reset |
| Q2 | J1-3; J2-4 (N/U) | 4 drop target reset |
| Q3 | J2-5; J3-4 | Knocker |
| Q4 | J1-5 | Outhole kicker |
| Q5 | J2-10 | In line drop target reset |
| Q6 | J2-11 | Saucer kick down |
| Q7 | J2-12 | N/U |
| Q8 | J5-10 | Saucer kick up |
| Q9 | J5-9 | Right thumper bumper |
| Q10 | J5-15 | Single drop target pull down |
| Q11 | J5-14 | Left slingshot |
| Q12 | J5-13 | Top thumper bumper |
| Q13 | J5-12 | Single drop target reset |
| Q14 | J5-11 | Left thumper bumper |
| Q15 | relay K1 on the board | Flipper enable |
| Q16 | J5-8; J2-6 (N/U); J3-7 | Right slingshot |
| Q17 | J5-7 | N/U |
| Q18 | J2-15, J5-3, J3-9 | N/U |
| Q19 | J2-8 | Coin lockout |

Relay K1 has two contacts: 4-6 between the left flipper switch (J2-2) and J1-8, and 3-5 between the right flipper switch (J2-1) and J1-9.
