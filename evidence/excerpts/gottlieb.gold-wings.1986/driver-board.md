# Gold Wings master driver board A3

Source: Premier Technology, "Gold Wings" instruction manual, game #707, 59 scanned pages without a text layer. Printed pages 27 and 28 (PDF pages 33 and 34), DRIVER BOARD (A3), E-20915, 12-12-80.

Twelve latches SN74175N, Z1 to Z12, take the data lines LD1 to LD4 and the strobes DS1 to DS12 from the control board. Z12 drives L44 to L47 from its outputs and L48 to L51 from the inverted ones, so L48 to L51 are the opposites of L44 to L47.

| output | latch | transistor | pin |
| --- | --- | --- | --- |
| L0 | Z1 | Q1 (MPS-U45) | A3J3-A-bar |
| L1 | Z1 | Q2 (MPS-U45) | A3J3-B-bar |
| L2 | Z1 | Q3 (MPS-U45) | A3J5-2 |
| L3 | Z1 | Q4 (MPS-U45) | A3J3-C-bar and A3J2-1 |
| L4 | Z2 | Q5 (MPS-A13) | A3J2-2 |
| L5 | Z2 | Q6 (MPS-A13) | A3J2-3 |
| L6 | Z2 | Q7 (MPS-A13) | A3J2-5 |
| L7 | Z2 | Q8 (MPS-A13) | A3J2-4 |
| L8 | Z3 | Q9 (MPS-A13) | A3J2-10 |
| L9 | Z3 | Q10 (MPS-A13) | A3J2-9 |
| L10 | Z3 | Q11 (MPS-A13) | A3J2-7 |
| L11 | Z3 | Q12 (MPS-A13) | A3J2-8 |
| L12 | Z4 | Q13 (MPS-U45) | A3J3-25 |
| L13 | Z4 | Q14 (MPS-U45) | A3J3-24 |
| L14 | Z4 | Q15 (MPS-U45) | A3J3-22 |
| L15 | Z4 | Q16 (MPS-U45) | A3J3-23 |
| L16 | Z5 | Q17 (MPS-U45) | A3J3-13 |
| L17 | Z5 | Q18 (MPS-U45) | A3J3-14 |
| L18 | Z5 | Q19 (MPS-U45) | A3J3-16 |
| L19 | Z5 | Q20 (MPS-U45) | A3J3-15 |
| L20 | Z6 | Q21 (MPS-U45) | A3J3-21 |
| L21 | Z6 | Q22 (MPS-U45) | A3J3-20 |
| L22 | Z6 | Q23 (MPS-U45) | A3J3-18 |
| L23 | Z6 | Q24 (MPS-U45) | A3J3-19 |
| L24 | Z7 | Q25 (MPS-U45) | A3J3-9 |
| L25 | Z7 | Q26 (MPS-U45) | A3J3-10 |
| L26 | Z7 | Q27 (MPS-U45) | A3J3-12 |
| L27 | Z7 | Q28 (MPS-U45) | A3J3-11 |
| L28 | Z8 | Q29 (MPS-U45) | A3J3-Y |
| L29 | Z8 | Q30 (MPS-U45) | A3J3-X |
| L30 | Z8 | Q31 (MPS-U45) | A3J3-V |
| L31 | Z8 | Q32 (MPS-U45) | A3J3-W |
| L32 | Z9 | Q33 (MPS-A13) | A3J3-5 |
| L33 | Z9 | Q34 (MPS-A13) | A3J3-6 |
| L34 | Z9 | Q35 (MPS-A13) | A3J3-K |
| L35 | Z9 | Q36 (MPS-A13) | A3J3-7 |
| L36 | Z10 | Q37 (MPS-A13) | A3J4-1 |
| L37 | Z10 | Q38 (MPS-A13) | A3J4-2 |
| L38 | Z10 | Q39 (MPS-A13) | A3J4-4 |
| L39 | Z10 | Q40 (MPS-A13) | A3J4-3 |
| L40 | Z11 | Q41 (MPS-A13) | A3J3-4 |
| L41 | Z11 | Q42 (MPS-A13) | A3J3-3 |
| L42 | Z11 | Q43 (MPS-A13) | A3J3-T |
| L43 | Z11 | Q44 (MPS-A13) | A3J3-2 |
| L44 | Z12 | Q45 (MPS-U45) | A3J3-D |
| L45 | Z12 | Q46 (MPS-U45) | A3J3-F |
| L46 | Z12 | Q47 (MPS-U45) | A3J3-P |
| L47 | Z12 | Q48 (MPS-U45) | A3J3-M |
| L48 | Z12, inverted outputs | Q49 (MPS-U45) | A3J3-E |
| L49 | Z12, inverted outputs | Q50 (MPS-U45) | A3J3-H |
| L50 | Z12, inverted outputs | Q51 (MPS-U45) | A3J3-R |
| L51 | Z12, inverted outputs | Q52 (MPS-U45) | A3J3-N |

| output | transistors | pin |
| --- | --- | --- |
| SOLENOID 1 | Q60 (2N6043) | A3J4-7 |
| SOLENOID 2 | Q57 (MPS-U45) driving Q58 (2N3055) | A3J4-13 |
| SOLENOID 3 | Q54 (MPS-U45) | A3J6-3 |
| SOLENOID 4 | Q55 (MPS-U45) | A3J6-2 |
| SOLENOID 5 | Q61 (MPS-U45) driving Q62 (2N3055) | A3J4-6 |
| SOLENOID 6 | Q63 (MPS-U45) driving Q64 (2N3055) | A3J4-12 |
| SOLENOID 7 | Q56 (MPS-U45) | A3J6-1 |
| SOLENOID 8 | Q53 (2N6043) | A3J5-8 |
| SOLENOID 9 | Q59 (2N6043) | A3J4-8 |
| SOUND 1 | Z13 inverter | A3J5-6 |
| SOUND 2 | Z13 | A3J5-5 |
| SOUND 4 | Z13 | A3J5-1 |
| SOUND 8 | Z13 | A3J5-7 |

Grounds: A3J2-6, A3J3-Z, 17, U, S and C, A3J4-5 for the lamps; A3J5-3, A3J6-4, A3J4-10, 9, 14 and 11 for the solenoids. Note 4: jumper wires replaced diodes CR2, CR3 and CR4 for System 80A and 80B games. Note 5: transistor types MPS-U45 and NDS-U45 are interchangeable.
