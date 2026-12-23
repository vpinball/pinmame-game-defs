# Devil's Dare: driver board outputs, lightbox and displays

Source and method: as in the switch matrix excerpt; printed page = viewer page - 3.

## Viewer pages 28 and 29, printed 25 and 26: A3 DRIVER BOARD, drawing E-20915

The latches drive transistor Q(n+1) from lamp state n. Collector connections read from the sheet:

| Transistor | connector pin | printed label |
| --- | --- | --- |
| Q1 | A3J3-A-bar | GAME OVER RELAY |
| Q2 | A3J3-B-bar | TILT RELAY |
| Q3 | A3J5-2 | COIN LOCKOUT |
| Q4 | A3J3-C-bar and A3J2-1 | L3, and L2 SHOOT AGAIN (LIGHTBOX) |
| Q5 | A3J2-2 | L4 |
| Q6 | A3J2-3 | L5 |
| Q7 | A3J2-5 | L6 |
| Q8 | A3J2-4 | L7 |
| Q9 | A3J2-10 | L8 |
| Q10 | A3J2-9 | SOUND 16 |
| Q11 | A3J2-7 | L11 |
| Q12 | A3J2-8 | L10 |
| Q13 | A3J3-25 | L12 |
| Q14 | A3J3-24 | L13 |
| Q15 | A3J3-22 | L14 |
| Q16 | A3J3-23 | L15 |
| Q17 | A3J3-13 | L16 |
| Q18 | A3J3-14 | L17 |
| Q19 | A3J3-16 | L18 |
| Q20 | A3J3-15 | L19 |
| Q21 | A3J3-21 | L20 |
| Q22 | A3J3-20 | L21 |
| Q23 | A3J3-18 | L22 |
| Q24 | A3J3-19 | L23 |
| Q25 | A3J3-9 | L24 |
| Q26 | A3J3-10 | L25 |
| Q27 | A3J3-12 | L26 |
| Q28 | A3J3-11 | L27 |
| Q29 | A3J3-Y | L28 |
| Q30 | A3J3-X | L29 |
| Q31 | A3J3-V | L30 |
| Q32 | A3J3-W | L31 |
| Q33 | A3J3-5 | L32 |
| Q34 | A3J3-6 | L33 |
| Q35 | A3J3-K | L34 |
| Q36 | A3J3-7 | L35 |
| Q37 | A3J4-1 | L36 |
| Q38 | A3J4-2 | L37 |
| Q39 | A3J4-4 | L38 |
| Q40 | A3J4-3 | L39 |
| Q41 | A3J3-4 | L40 |
| Q42 | A3J3-3 | L41 |
| Q43 | A3J3-T | L42 |
| Q44 | A3J3-2 | L43 |
| Q45 | A3J3-D | L44 |
| Q46 | A3J3-F | L45 |
| Q47 | A3J3-P | L46 |
| Q48 | A3J3-M | L47 |
| Q49 | A3J3-E | L48 (inverted output of the L44 latch) |
| Q50 | A3J3-H | L49 (inverted, L45) |
| Q51 | A3J3-R | L50 (inverted, L46) |
| Q52 | A3J3-N | L51 (inverted, L47) |

Solenoid drivers: SOL.1 Q60 A3J4-7; SOL.2 Q57/Q58 A3J4-13; SOL.3 Q54 A3J6-3; SOL.4 Q55 A3J6-2; SOL.5 Q61/Q62 A3J4-6; SOL.6 Q63/Q64 A3J4-12; SOL.7 Q56 A3J6-1; SOL.8 Q53 A3J5-8; SOL.9 Q59 A3J4-8.

Two label pairs differ between this general board sheet and the game's own sheets, on the same pins:

| Pin | driver board sheet | this game's sheet |
| --- | --- | --- |
| A3J2-4 | L7 | L6, #3 RIGHT BOTTOM TARGET, wire 533 |
| A3J2-5 | L6 | L7, #4 RIGHT BOTTOM TARGET, wire 522 |
| A3J2-7 | L11 | L10, HIGH GAME TO DATE LIGHT, wire 577 |
| A3J2-8 | L10 | L11, GAME OVER LIGHT, wire 566 |

L33 is the one other difference: this sheet puts it on A3J3-6, the playfield sheet on A3J3-G.

The self-test section agrees with the solenoid numbers but lists the ball save relay in Step 16 as "A3J6 PIN #3, Q54". The playfield sheet and Step 17 put it on pin 2, Q55, and the hole on pin 3, Q54. Step 17 lists solenoid 7 as "Not Used".

## Viewer pages 34 and 35, printed 31 and 32: LIGHTBOX SCHEMATIC DIAGRAM, GAME #670, drawing E-21855

| Load | lamp no. | wire | A10J4/A10P4 pin | from |
| --- | --- | --- | --- | --- |
| TILT LIGHT | - | 022 | 2 | SWITCHED 6.3V AC FROM "T" RELAY |
| MATCH LIGHT | - | 011 | 1 | SWITCHED 6.3V AC FROM "Q" RELAY |
| BALL IN PLAY LIGHT | - | 033 | 3 | SWITCHED 6.3V AC FROM "Q" RELAY |
| MULTI-BALL BONUS (2) | L13 | 111 | 10 | A3J3-24 |
| MULTI-MODE TIMER (2) | L14 | 122 | 11 | A3J3-22 |
| SHOOT AGAIN LIGHT | L3 | 588 | 8 | A3J2-1 |
| HIGH GAME TO DATE LIGHT | L10 | 577 | 7 | A3J2-7 |
| GAME OVER LIGHT | L11 | 566 | 6 | A3J2-8 |
| L9 (SOUND 16) | L9 | 555 | 5 | A3J2-9 |
| GND. | - | - | 9 | A3J2-6 |

The five controlled lamps L3, L10, L11, L13 and L14 share wire 255, +6V DC (SOURCE), from A12P4 pin 13, with no relay contact.

LIGHTBOX ILLUMINATION runs on 6.3V AC, wires 077 and 000, straight from A12P4 pins 11 and 12, with no relay contact. Note 3: NAME AND SCENE LAMPS ARE #44 OR #455 FLASHING.

Displays:

| Board | printed role | digit lines | segment lines |
| --- | --- | --- | --- |
| 1A14 (MA-238) | SCORE DISPLAY, seven digits | D1 to D6 and D16 | A group |
| 2A14 (MA-238) | SCORE DISPLAY, seven digits | D7 to D12 and D13 | A group |
| 3A14 (MA-238) | SCORE DISPLAY, seven digits | D1 to D6 and D16 | B group |
| 4A14 (MA-238) | SCORE DISPLAY, seven digits | D7 to D12 and D13 | B group |
| 1A5 (MA-115) | STATUS DISPLAY, four digits | D13 744, D14 755, D15 766, D16 777 | C group |
| 1A4 (MA-116) | BONUS DISPLAY, six digits | D1 400, D2 411, D3 422, D4 433, D5 444, D6 455 | C group |
| 2A4 (MA-116) | TIMER DISPLAY, six digits | D7 466, D8 477, D9 700, D10 711, D11 722, D12 733 | C group |

C group segments on all three small boards: a 800, b 811, c 822, d 833, e 844, f 855, g 866, h 877.

## Viewer page 57, printed 54: LIGHTBOX PARTS

Control Board MA-291; Game Prom 670; Master Driver Board MA-295; Sound/Speech Board MA-216; Sound Proms 670/S2 and 670/S1; Sound/Speech Power Supply MA-188; 7 Digit Display MA-238 (four drawn); 6 Digit Display MA-116 (two drawn, lower left and lower right); 4 Digit Display MA-115 (one drawn, lower centre); Power Supply MA-114; Reset Board MA-164. Note: LAMPS USED ARE #455 (10 EA) AND #44 (37 EA).

## Viewer page 55, printed 52: PLAYBOARD (UNDERSIDE) COMPONENTS

Three Pop Bumper Driver Boards A-19741; two Transistor and Bracket A-21618; Two Resistor Terminal Strip A-21634; six 7 Diode Terminal Strips A-21027; Fuse Strip 7 Position EL-1; B Relay MA-165; Q Relay MA-62; T Relay MA-63.
