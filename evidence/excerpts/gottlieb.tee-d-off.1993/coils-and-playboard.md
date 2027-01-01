# Coils, flash lamps, relays and playboard wiring

Source: *Tee'd Off* instruction manual, game #736, Premier Technology 1993 (Scribd document 597816623, 60 page pictures of 904 x 1169 pixels; each picture holds one or two printed pages). The names are the list "SOLENOID FUNCTIONS/LOCATIONS" of printed page 66 (picture 48). Pins, wires, transistors, fuses and coil numbers are those of the playboard schematic, drawing 29855, printed pages 55 and 56 (picture 41). The public address is the printed number plus one.

| SOL. | Public | Function | Driver pin | Wire | Transistor | Supply wire | Fuse | Coil or relay |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | POP BUMPER | A3J5-1 | 200 | Q1 | 011 | F15 1.0 A | A-17876 |
| 1 | 2 | LEFT KICKING RUBBER | A3J5-2 | 211 | Q2 | 044 | F16 1.5 A | A-5195 |
| 2 | 3 | RIGHT KICKING RUBBER | A3J5-3 | 222 | Q3 | 066 | F17 1.5 A | A-5195 |
| 3 | 4 | TOP KICKING RUBBER | A3J5-4 | 233 | Q4 | 077 | F18 1.0 A | A-17876 |
| 4 | 5 | HOLE | A3J5-5 | 244 | Q5 | 300 | F22 1/2 A | A-26450 |
| 5 | 6 | PLUNGER GATE | A3J5-6 | 255 | Q6 | 311 | F23 1/2 A | A-26451 |
| 6 | 7 | 5 BANK RESET | A3J5-7 | 266 | Q7 | 888 | F24 2.0 A | A-19300 |
| 7 | 8 | TOP UPKICKER | A3J5-8 | 277 | Q8 | 200 | F25 2.0 A | A-16570 |
| 8 | 9 | CENTER UPKICKER | A3J5-18 | 300 | Q9 | 211 | F26 1.0 A | A-17876 |
| 9 | 10 | BOTTOM UPKICKER | A3J5-17 | 311 | Q10 | 255 | F27 1/2 A | A-26450 |
| 10 | 11 | LEFT FLIPPER | A3J5-16 | 322 | Q11 | 444 |  |  |
| 11 | 12 | LEFT CENTER | A3J5-15 | 333 | Q12 | 444 |  |  |
| 12 | 13 | LEFT TOP DOME #67 | A3J5-14 | 344 | Q13 | 444 |  |  |
| 13 | 14 | CENTER MIDDLE #67 | A3J5-13 | 355 | Q14 | 444 |  |  |
| 14 | 15 | CENTER TOP #67 | A3J5-12 | 366 | Q15 | 444 |  |  |
| 15 | 16 | RIGHT TOP #1 (DOME) #67 | A3J5-11 | 377 | Q16 | 444 |  |  |
| 16 | 17 | RIGHT TOP #2 #67 | A3J6-17 | 100 | Q17 | 444 |  |  |
| 17 | 18 | RIGHT CENTER #67 | A3J6-16 | 111 | Q18 | 444 |  |  |
| 18 | 19 | RIGHT FLIPPER #67 | A3J6-15 | 122 | Q19 | 444 |  |  |
| 19 | 20 | LIGHTBOX #1, #67 (2) | A3J6-14 | 133 | Q20 | 555 |  |  |
| 20 | 21 | LIGHTBOX #2, #67 (2) | A3J6-13 | 144 | Q21 | 555 |  |  |
| 21 | 22 | LIGHTBOX #3, #67 (2) | A3J6-12 | 155 | Q22 | 555 |  |  |
| 22 | 23 | GOPHER #67 (2) | A3J6-11 | 166 | Q23 | 555 |  |  |
| 23 | 24 | L.B. GOPHER MOTOR RELAY (C) | A3J6-10 | 177 | Q24 |  |  | A-16890 |
| 24 | 25 | P.B. GOPHER MOTOR RELAY (B) | A3J6-1 | 500 | Q25 |  |  | A-16890 |
| 25 | 26 | LIGHTBOX INSERT ILLUM. RELAY (A) | A3J6-2 | 511 | Q26 |  |  | A-16890 |
| 26 | 27 | TICKET COIN/METER ENABLE | A3J6-3 | 522 | Q27 |  |  |  |
| 27 | 28 | BALL RELEASE | A3J6-4 | 533 | Q28 | 300 | F22 1/2 A | A-26451 |
| 28 | 29 | OUTHOLE | A3J6-5 | 544 | Q29 | 300 | F22 1/2 A | A-26451 |
| 29 | 30 | KNOCKER | A3J6-6 | 555 | Q30 | 288 |  | A-5195 |
| 30 | 31 | TILT RELAY (T) | A3J6-7 | 566 | Q31 |  |  | A-16890 |
| 31 | 32 | GAME OVER RELAY (Q) | A3J6-8 | 577 | Q32 |  |  | A-16890 |

- The coils run on +48 V DC, transformer plug A12J1 pins 5 and 14, wire 288. Solenoids 0 to 3 and the left flipper branch off wire 388 behind a normally open contact of relay Q; the bottom right and top right flipper off wire 188, also behind relay Q.
- Solenoids 7 to 9 are fed over the filter board A16: wire 222, a diode 1N5401 and 2200 µF.
- Solenoids 10 to 18 switch one #67 flash lamp each. Their common wire 444 comes over R1, .33 ohm 5 W, from +20 V DC, wire 588, plug A12J1 pins 6 and 15. Solenoids 19 to 22 switch two #67 lamps each in the lightbox on wire 555, over another R1. The list marks 19 to 21 with an asterisk: lamps mounted on the lightbox insert.
- Flippers: the cabinet buttons switch them, not the driver board. Bottom left A-25959, wire 022, A9J2-1, supply 233 over F19 2.5 A; bottom right A-25959, wire 033, A9J2-2, supply 244 over F21 2.5 A; top right A-27642, wire 055, A9J2-4, supply 266 over F20 1.5 A. Each has a normally closed end-of-stroke contact with 2.2 µF across it. Wires 022 and 033 also lead to the sensor board A15, whose outputs are switches 81 and 82.
- 50 V AC, plug A12J1 pins 7 and 16, wires 188 and 888, feeds two motors. "SPIN UNIT MOTOR (PB)": C5 2.2 µF 200 V, plug A9J10/P10, wire 488, through the normally open contact of relay B, with the varistor VR1. "GOPHER MOTOR (LB)": C6 2.2 µF, plug A9J5/P5, wire 388, through the normally open contact of relay C, with VR2.
- The sheet's notes: diodes 1N4004, lamps #44 unless specified.

Solenoid 4 is "TOP HOLE" in the program's own test and "HOLE" in the list.
