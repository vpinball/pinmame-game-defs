# Schematics

The Amazing Spider-Man instruction manual, D. Gottlieb & Co., 1980, as 36 page images on Scribd (document 442605106). The digests of all
images are in the retained `pages.manifest.json`, SHA-256 `0b07a1577423d02f5051f1c921271f3fabde7040c871ac6311d4043f904d34d7`. Transcribed 2027-01-01.
Wires have the factory's color numbers: 0 black, 1 brown, 2 red, 3 orange, 4 yellow, 5 green, 6 blue, 7 purple, 8 slate, 9 white.

## Switch matrix, C-19823

Page image 21, printed page 23. The first digit of a switch is its strobe, the second its return. Diodes 1N-270. The sheet draws all positions of returns 0 to 6 with a contact;
where no wire number and no name stand, they are blank here.

| Strobe | Pin | Wire |
| --- | --- | --- |
| 0 | A1J6-1 | 400 |
| 1 | A1J6-2 | 411 |
| 2 | A1J6-3 | 422 |
| 3 | A1J6-4 | 433 |
| 4 | A1J6-5 | 444 |
| 5 | A1J6-6 | 455 |
| 6 | A1J6-7 | 466 |
| 7 | A1J6-8 | 477 |

| Return | Pin | Wire |
| --- | --- | --- |
| 0 | A1J6-10 | 600 |
| 1 | A1J6-11 | 611 |
| 2 | A1J6-12 | 622 |
| 3 | A1J6-13 | 633 |
| 4 | A1J6-14 | 644 |
| 5 | A1J6-15 | 655 |
| 6 | A1J6-16 | 666 |
| 7 | A1J6-17 | 677 |

| Switch | Own wire | Name |
| --- | --- | --- |
| 00 | 488 | #1 RIGHT DROP TARGET |
| 01 | 244 | #1 LEFT DROP TARGET |
| 02 | 133 | #1 HOLE |
| 03 | [blank] | [blank] |
| 04 | [blank] | [blank] |
| 05 | [blank] | [blank] |
| 06 | [blank] | [blank] |
| 10 | 633 | #2 RIGHT DROP TARGET |
| 11 | 277 | #2 LEFT DROP TARGET |
| 12 | 155 | #2 HOLE |
| 13 | [blank] | [blank] |
| 14 | [blank] | [blank] |
| 15 | [blank] | [blank] |
| 16 | [blank] | [blank] |
| 20 | 644 | #3 RIGHT DROP TARGET |
| 21 | 288 | #3 LEFT DROP TARGET |
| 22 | 177 | #3 HOLE |
| 23 | [blank] | [blank] |
| 24 | [blank] | [blank] |
| 25 | [blank] | [blank] |
| 26 | [blank] | [blank] |
| 30 | 655 | #4 RIGHT DROP TARGET |
| 31 | 055 | "A" ROLLOVERS (2) |
| 32 | 022 | 10 POINT CONTACTS (4) |
| 33 | [blank] | [blank] |
| 34 | [blank] | [blank] |
| 35 | [blank] | [blank] |
| 36 | [blank] | [blank] |
| 40 | 666 | #5 RIGHT DROP TARGET |
| 41 | 044 | "B" ROLLOVERS (2) |
| 42 | 033 | 50 POINT CONTACTS (8) |
| 43 | [blank] | [blank] |
| 44 | [blank] | [blank] |
| 45 | [blank] | [blank] |
| 46 | [blank] | [blank] |
| 50 | 144 | ROLLOVER BUTTON |
| 51 | 000 | RIGHT RETURN & LEFT OUTSIDE ROLLOVER |
| 52 | [blank] | [blank] |
| 53 | [blank] | [blank] |
| 54 | [blank] | [blank] |
| 55 | [blank] | [blank] |
| 56 | [blank] | [blank] |
| 60 | 866 | SPIN TARGET |
| 61 | 011 | LEFT RETURN & RIGHT OUTSIDE ROLLOVER |
| 62 | [blank] | [blank] |
| 63 | [blank] | [blank] |
| 64 | [blank] | [blank] |
| 65 | [blank] | [blank] |
| 66 | [blank] | [blank] |
| 70 | 166 | TOP TARGET |
| 71 | 066 | SIDE TARGET |
| 72 | 888 | POP BUMPERS (2) |
| 73 | [blank] | [blank] |
| 74 | [blank] | [blank] |
| 75 | [blank] | [blank] |
| 76 | [blank] | [blank] |
| 57 | 355 | TILT SWITCH 57, on return 7 |
| 67 | 844 | OUTHOLE SWITCH 67, on return 7 |

## Playboard solenoids, C-19824

Page image 22, printed page 24. Supply +24 VDC at A7J5-6, wire 222. All coils have a 1N4004 diode.

| Solenoid | Name | Coil | Driven from | Wire | Supply |
| --- | --- | --- | --- | --- | --- |
| 1 | #2 HOLE KICKER | A-16570 | A3J4-7 | 266 | 222 |
| 2 | #1 & #3 HOLE KICKERS | A-16570 (each) | A3J4-13 | 200 | 222 |
| 5 | LEFT TARGET BANK RESET | A-18102 | A3J4-6 | 211 | 477, behind a 1 A slo-blo fuse on 222 |
| 6 | RIGHT TARGET BANK RESET | A-17891 | A3J4-12 | 233 | 188, behind a 2 A slo-blo fuse on 222 |
| 9 | OUTHOLE | A-16570 | A3J4-8 | 244 | 222 |
| [blank] | GAME OVER RELAY (Q) | A-16890 | A3J3-A-bar | 288 | 222 |
| [blank] | TILT RELAY (T) | A-16890 | A3J3-B-bar | 277 | 222 |

The supply 222 passes a normally closed contact of the tilt relay (to wire 888), then a normally open contact of the game over relay (to wire 388),
and goes from there to A7J5-7 and A7J5-8 and to these coils, which no transistor drives:

| Name | Coil | Closed by |
| --- | --- | --- |
| LEFT KICKING RUBBER | A-1496 | two contacts in parallel |
| RIGHT KICKING RUBBER | A-1496 | one contact |
| LEFT FLIPPERS (2) | A-17875 (each) | wire 055, A7J5-9, the left flipper switch |
| RIGHT FLIPPERS (2) | A-17875 (each) | wire 044, A7J5-10, the right flipper switch |

Each flipper coil has a normally closed contact on the flipper, ON LEFT FLIPPER SW. and ON RIGHT FLIPPER SW., which bridges its second winding. Ground is wire 54, A7J5-5.

Pop bumpers, each with a driver board of its own:

| Name | Coil | Switch wire | Coil wires | Fuse |
| --- | --- | --- | --- | --- |
| LEFT POP BUMPER | A-1496 | 077 | 188 to the board, 466 to the fuse | 2 A |
| RIGHT POP BUMPER | A-1496 | 011 | 488 to the board, 111 to the fuse | 2 A |

The coils are fed behind the relay contacts as well. The boards take +5 VDC from wire 688 (A1J6-18), ground from A7J4-5 and A7J4-6, and their switches close to wire 9 (A1J6-9).

## Playboard illumination, C-19825

Page image 23, printed page 25. +6 VDC at A7J5-1, wire 255. L3 is fed ahead of the tilt relay's normally closed contact T, all other lamps behind it, wire 088.

| Lamp | Wire | Pin | Name |
| --- | --- | --- | --- |
| L3 | 588 | A3J3-C-bar | SHOOT AGAIN |
| L12 | 100 | A3J3-25 | #1 HOLE |
| L13 | 111 | A3J3-24 | #2 HOLE |
| L14 | 122 | A3J3-22 | #3 HOLE |
| L15 | 133 | A3J3-23 | #1 RIGHT DROP TARGET |
| L16 | 144 | A3J3-13 | #2 RIGHT DROP TARGET |
| L17 | 155 | A3J3-14 | #3 RIGHT DROP TARGET |
| L18 | 166 | A3J3-16 | #4 RIGHT DROP TARGET |
| L19 | 177 | A3J3-15 | #5 RIGHT DROP TARGET |
| L20 | 300 | A3J3-21 | #1 TOP TARGET (MULTI-BONUS) |
| L21 | 311 | A3J3-20 | #2 TOP TARGET (ADV. MULTIPLIER) |
| L22 | 322 | A3J3-18 | #3 TOP TARGET (SPECIAL) |
| L23 | 333 | A3J3-19 | SPECIAL |
| L24 | 344 | A3J3-9 | ADVANCE MULTIPLIER |
| L25 | 355 | A3J3-10 | MULTI-BONUS (3) |
| L26 | 366 | A3J3-12 | RIGHT EXTRA BALL |
| L27 | 377 | A3J3-11 | LEFT EXTRA BALL |
| L28 | 500 | A3J3-Y | SPIN TARGET |
| L29 | 511 | A3J3-X | 2X |
| L30 | 522 | A3J3-V | 3X |
| L31 | 533 | A3J3-W | 4X |
| L32 | 544 | A3J3-5 | 5X |
| L33 | 555 | A3J3-6 | 1000 |
| L34 | 566 | A3J3-K | 2000 |
| L35 | 577 | A3J3-7 | 3000 |
| L36 | 700 | A3J4-1 | 4000 |
| L37 | 711 | A3J4-2 | 5000 |
| L38 | 722 | A3J4-4 | 6000 |
| L39 | 733 | A3J4-3 | 7000 |
| L40 | 744 | A3J3-4 | 8000 |
| L41 | 755 | A3J3-3 | 9000 |
| L42 | 766 | A3J3-T | 10,000 |
| L43 | 777 | A3J3-2 | 20,000 |
| L44 | 800 | A3J3-D | SCORE BONUS |
| L45 | 811 | A3J3-F | RIGHT RETURN AND LEFT OUTSIDE ROLLOVERS |
| L46 | 822 | A3J3-P | LEFT RETURN AND RIGHT OUTSIDE ROLLOVERS |
| L47 | 833 | A3J3-M | POP BUMPERS (2) |
| L48 | 844 | A3J3-E | NOT USED |
| L49 | 855 | A3J3-H | "A" ROLLOVERS (2) |
| L50 | 866 | A3J3-R | "B" ROLLOVERS (2) |
| L51 | 877 | A3J3-N | ROLLOVER BUTTON |

6.3 VAC at A7J5-11, wire 066:

| Name | Wire | Pin | Contact |
| --- | --- | --- | --- |
| BALL IN PLAY LIGHT | 033 | A7P6-3 | Q normally open |
| MATCH LIGHT | 011 | A7P6-1 | Q normally closed |
| TILT LIGHT | 022 | A7P6-2 | T normally open |
| PLAYBOARD ILLUMINATION (23) | 788 | [blank] | T normally closed |
| HOLE LIGHT (3) | 788 | [blank] | T normally closed, in parallel with the playboard illumination |

6.3 VAC return at A7J5-12, wire 000. "LAMPS L32-L43 ARE DRIVEN BY MPS.A13'S. ALL OTHER LAMP DRIVERS ARE MPS U45'S."

## Front door, cabinet and light box, C-19690

Page image 20, printed page 22.

| Part | Wires | Connection |
| --- | --- | --- |
| TILT SWITCH (cabinet) | 555, 677 | strobe 5, return 7 |
| PLAY/TEST SWITCH | 500, 677 | strobe 0, return 7 |
| LEFT COIN SWITCH | 511, 677 | strobe 1, return 7 |
| RIGHT COIN SWITCH | 522, 677 | strobe 2, return 7 |
| CENTER COIN SWITCH | 533, 677 | strobe 3, return 7 |
| REPLAY BUTTON | 544, 677 | strobe 4, return 7 |
| COIN CHUTE LIGHTS (3) | 066, 000 | A7-J2 |
| ANTI-CHEAT SWITCH and BALL ROLL SWITCH | 9, 800, 700 | normally closed, in series from ground to A1-J5 pin 10 |
| LEFT FLIPPER SWITCH | 388, 055 | A7-J2 |
| COIN LOCKOUT COIL (L2), A-16890 | 222, 877 | A7J2-6 |
| KNOCKER, A-5195 | 222, 888 | A3J5-8 |
| NAME AND SCENE LIGHTS | 077, 000 | A7-J3 |
| MATCH, TILT, BALL IN PLAY | 011, 022, 033 | A7-J6 |
| L4 to L7, 1st to 4th player | 500, 511, 522, 533 | A3J2-2, A3J2-3, A3J2-5, A3J2-4 |
| L10 GAME OVER | 566 | A3J2-8 |
| L11 HIGH GAME TO DATE | 577 | A3J2-7 |
| L13 SHOOT AGAIN | 588 | A3J2-1 |

Curator's note: three lamp numbers of this sheet differ from every other page. The list on printed page 6, the driver board schematic and the ROM have 10 for
the high game to date, 11 for game over and 3 for shoot again. The pins, wires and names agree everywhere.

## Bottom board, C-19686

Page image 19, printed page 21. Fuses: 1/4 A for 10 VAC and 60 VAC, 5 A slo-blo for 12 VAC, 25 VAC and 8 VAC, 7-1/2 A for 6.3 VAC wire 066, 12 A for 6.3 VAC wire 077, primary
5 A (2-1/2 A at 230 V). Right flipper switch: wires 044 and 388. Optional coin counters: A3J6-2 wire 644, A3J6-1 wire 633, A3J6-3 wire 655. Sound lines A3J5-6, 5, 1, 7 to
A6J1-8, 9, 11, 12.

## Driver board, PB03-D111

Page image 29, printed page 31, with the parts list of page image 18, printed page 16: 2N6043 at Q53, Q59, Q60; 2N3055 at Q58, Q62, Q64; MPS-U45 at Q1 to Q4, Q13 to Q32, Q45 to Q52, Q54 to Q57, Q61,
Q63; MPS-A13 at Q5 to Q12, Q33 to Q44. Lamps 44 to 47 hang on the true and 48 to 51 on the inverted outputs of one latch, Z12. The sheet prints lamp names only for Q1 to Q12; the lamp
numbers of the others follow from their latches and pins.

| Transistor | Load | Pin |
| --- | --- | --- |
| Q1 | L0 game over relay | J3-A-bar |
| Q2 | L1 tilt relay | J3-B-bar |
| Q3 | L2 coin lockout | J5-2 |
| Q4 | L3 shoot again | J3-C-bar and J2-1 |
| Q5 | L4 player 1 | J2-2 |
| Q6 | L5 player 2 | J2-3 |
| Q7 | L6 player 3 | J2-5 |
| Q8 | L7 player 4 | J2-4 |
| Q9 | L8 [blank] | J2-10 |
| Q10 | L9 [blank] | J2-9 |
| Q11 | L10 H.G.T.D. | J2-7 |
| Q12 | L11 GAME OVER | J2-8 |
| Q13 | L12 | J3-25 |
| Q14 | L13 | J3-24 |
| Q15 | L14 | J3-22 |
| Q16 | L15 | J3-23 |
| Q17 | L16 | J3-13 |
| Q18 | L17 | J3-14 |
| Q19 | L18 | J3-16 |
| Q20 | L19 | J3-15 |
| Q21 | L20 | J3-21 |
| Q22 | L21 | J3-20 |
| Q23 | L22 | J3-18 |
| Q24 | L23 | J3-19 |
| Q25 | L24 | J3-9 |
| Q26 | L25 | J3-10 |
| Q27 | L26 | J3-12 |
| Q28 | L27 | J3-11 |
| Q29 | L28 | J3-Y |
| Q30 | L29 | J3-X |
| Q31 | L30 | J3-V |
| Q32 | L31 | J3-W |
| Q33 | L32 | J3-5 |
| Q34 | L33 | J3-6 |
| Q35 | L34 | J3-K |
| Q36 | L35 | J3-7 |
| Q37 | L36 | J4-1 |
| Q38 | L37 | J4-2 |
| Q39 | L38 | J4-4 |
| Q40 | L39 | J4-3 |
| Q41 | L40 | J3-4 |
| Q42 | L41 | J3-3 |
| Q43 | L42 | J3-T |
| Q44 | L43 | J3-2 |
| Q45 | L44 | J3-D |
| Q46 | L45 | J3-F |
| Q47 | L46 | J3-P |
| Q48 | L47 | J3-M |
| Q49 | L48 | J3-E |
| Q50 | L49 | J3-H |
| Q51 | L50 | J3-R |
| Q52 | L51 | J3-N |
| Q53 | Sol 8 knocker | J5-8 |
| Q54 | Sol 3, 1st CCC | J6-3 |
| Q55 | Sol 4, 2nd CCC | J6-2 |
| Q56 | Sol 7, 3rd CCC | J6-1 |
| Q57/Q58 | Sol 2 | J4-13 |
| Q59 | Sol 9 outhole | J4-8 |
| Q60 | Sol 1 | J4-7 |
| Q61/Q62 | Sol 5 | J4-6 |
| Q63/Q64 | Sol 6 | J4-12 |
