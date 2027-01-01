---
source: genesis-5786643-03.jpg, an owner's photograph of a double page of the factory manual
locator: Printed pages 27 and 28, section X, schematic "DRIVER BOARD (A3)", drawing E-20915, 12 December 1980, Premier Technology
method: Visual transcription from the photograph
---

# Genesis (game #705): driver board A3, E-20915

## Lamp drivers

Twelve SN74175N latches, Z1 to Z12, take data on LD1-LD4 (A3J1-7, -6, -4, -5) and one clock each, DS1 to DS12. Every output drives one transistor to ground. Z12 also brings out its four inverted outputs, which drive Q49 to Q52: L48, L49, L50 and L51 are always the reverse of L44, L45, L46 and L47.

| Output | Latch output | Transistor | Pin |
| --- | --- | --- | --- |
| L0 GAME OVER RELAY (PLAYFIELD) | Z1 Q1 | Q1 (MPS-U45) | A3J3-A-bar |
| L1 TILT RELAY (PLAYFIELD) | Z1 Q2 | Q2 (MPS-U45) | A3J3-B-bar |
| L2 | Z1 Q3 | Q3 (MPS-U45) | A3J5-2 |
| L3 SHOOT AGAIN (PLAYFIELD) | Z1 Q4 | Q4 (MPS-U45) | A3J3-C-bar and A3J2-1 |
| L4 SOUND 16 | Z2 Q1 | Q5 (MPS-A13) | A3J2-2 |
| L5 | Z2 Q2 | Q6 (MPS-A13) | A3J2-3 |
| L6 | Z2 Q3 | Q7 (MPS-A13) | A3J2-5 |
| L7 | Z2 Q4 | Q8 (MPS-A13) | A3J2-4 |
| L8 | Z3 Q1 | Q9 (MPS-A13) | A3J2-10 |
| L9 | Z3 Q2 | Q10 (MPS-A13) | A3J2-9 |
| L10 | Z3 Q3 | Q11 (MPS-A13) | A3J2-7 |
| L11 | Z3 Q4 | Q12 (MPS-A13) | A3J2-8 |
| L12 | Z4 Q1 | Q13 (MPS-U45) | A3J3-25 |
| L13 | Z4 Q2 | Q14 (MPS-U45) | A3J3-24 |
| L14 | Z4 Q3 | Q15 (MPS-U45) | A3J3-22 |
| L15 | Z4 Q4 | Q16 (MPS-U45) | A3J3-23 |
| L16 | Z5 Q1 | Q17 (MPS-U45) | A3J3-13 |
| L17 | Z5 Q2 | Q18 (MPS-U45) | A3J3-14 |
| L18 | Z5 Q3 | Q19 (MPS-U45) | A3J3-16 |
| L19 | Z5 Q4 | Q20 (MPS-U45) | A3J3-15 |
| L20 | Z6 Q1 | Q21 (MPS-U45) | A3J3-21 |
| L21 | Z6 Q2 | Q22 (MPS-U45) | A3J3-20 |
| L22 | Z6 Q3 | Q23 (MPS-U45) | A3J3-18 |
| L23 | Z6 Q4 | Q24 (MPS-U45) | A3J3-19 |
| L24 | Z7 Q1 | Q25 (MPS-U45) | A3J3-9 |
| L25 | Z7 Q2 | Q26 (MPS-U45) | A3J3-10 |
| L26 | Z7 Q3 | Q27 (MPS-U45) | A3J3-12 |
| L27 | Z7 Q4 | Q28 (MPS-U45) | A3J3-11 |
| L28 | Z8 Q1 | Q29 (MPS-U45) | A3J3-Y |
| L29 | Z8 Q2 | Q30 (MPS-U45) | A3J3-X |
| L30 | Z8 Q3 | Q31 (MPS-U45) | A3J3-V |
| L31 | Z8 Q4 | Q32 (MPS-U45) | A3J3-W |
| L32 | Z9 Q1 | Q33 (MPS-A13) | A3J3-5 |
| L33 | Z9 Q2 | Q34 (MPS-A13) | A3J3-6 |
| L34 | Z9 Q3 | Q35 (MPS-A13) | A3J3-K |
| L35 | Z9 Q4 | Q36 (MPS-A13) | A3J3-7 |
| L36 | Z10 Q1 | Q37 (MPS-A13) | A3J4-1 |
| L37 | Z10 Q2 | Q38 (MPS-A13) | A3J4-2 |
| L38 | Z10 Q3 | Q39 (MPS-A13) | A3J4-4 |
| L39 | Z10 Q4 | Q40 (MPS-A13) | A3J4-3 |
| L40 | Z11 Q1 | Q41 (MPS-A13) | A3J3-4 |
| L41 | Z11 Q2 | Q42 (MPS-A13) | A3J3-3 |
| L42 | Z11 Q3 | Q43 (MPS-A13) | A3J3-T |
| L43 | Z11 Q4 | Q44 (MPS-A13) | A3J3-2 |
| L44 | Z12 Q1 | Q45 (MPS-U45) | A3J3-D |
| L45 | Z12 Q2 | Q46 (MPS-U45) | A3J3-F |
| L46 | Z12 Q3 | Q47 (MPS-U45) | A3J3-P |
| L47 | Z12 Q4 | Q48 (MPS-U45) | A3J3-M |
| L48 | Z12 Q1-bar | Q49 (MPS-U45) | A3J3-E |
| L49 | Z12 Q2-bar | Q50 (MPS-U45) | A3J3-H |
| L50 | Z12 Q3-bar | Q51 (MPS-U45) | A3J3-R |
| L51 | Z12 Q4-bar | Q52 (MPS-U45) | A3J3-N |

## Solenoid drivers

| Output | From the control board | Transistor | Pin |
| --- | --- | --- | --- |
| Solenoid 1 | A3J1-S through CR6 1N4148 | Q60 (2N6043) | A3J4-7 |
| Solenoid 2 | A3J1-X through R53 | Q57 (MPS-U45) driving Q58 (2N3055) | A3J4-13 |
| Solenoid 3 | A3J1-24 over a jumper | Q54 (MPS-U45) | A3J6-3 |
| Solenoid 4 | A3J1-23 over a jumper | Q55 (MPS-U45) | A3J6-2 |
| Solenoid 5 | A3J1-R through R56 | Q61 (MPS-U45) driving Q62 (2N3055) | A3J4-6 |
| Solenoid 6 | A3J1-U through R59 | Q63 (MPS-U45) driving Q64 (2N3055) | A3J4-12 |
| Solenoid 7 | A3J1-22 over a jumper | Q56 (MPS-U45) | A3J6-1 |
| Solenoid 8 | A3J1-21 through CR1 1N4148 | Q53 (2N6043) | A3J5-8 |
| Solenoid 9 | A3J1-T through CR5 1N4148 | Q59 (2N6043) | A3J4-8 |

Solenoid grounds: A3J5-3 (8), A3J6-4 (3, 4 and 7), A3J4-10 (2), -9 (1 and 9), -14 (5), -11 (6).

## Sound

Z13, an SN7404N, inverts four lines from A3J1 (B-bar, A-bar, Z, Y) to SOUND 1, 2, 4 and 8 on A3J5-6, -5, -1 and -7.

Notes printed: 1. Resistors are 1000 ohm, 5 %, 1/4 W. 2. Capacitors are .01 uF, 20 %, 50 V. 3. Integrated circuits are SN74175N. 4. Jumper wires replaced diodes CR2, CR3 and CR4 for System 80A and 80B games. 5. Transistor types MPS-U45 and NDS-U45 are interchangeable.
