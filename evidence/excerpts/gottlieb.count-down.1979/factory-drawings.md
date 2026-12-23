# Gottlieb's own drawings, as reproduced by the PinRepair guide

The guide (http://www.pinrepair.com/sys1/) reproduces a few factory drawings, which it credits as "From actual
Gottlieb documents". They are the only factory prints available for this game. Retained and transcribed
2026-12-23.

## Count-Down playfield coils

`s15875_1.jpg`, captioned by the guide "Schematic on Countdown for its two under-the-playfield 2N5875
transistors". A part of the game's playfield schematic; the sheet is cut off at the right, so the supply of
the two 2 A fuses is not visible.

| Driver pin | Wire | Load | Common side |
| --- | --- | --- | --- |
| A3J4-5 | 266 | HOLE | 277 |
| A3J4-6 | 200 | OUTHOLE | 277 |
| A3J5-18 | 400 | GAME OVER RELAY (Q) | 277 |
| A3J5-19 | 411 | TILT RELAY (T) | 277 |
| A3J4-2 | 311 | RED TARGET BANK RESET | BL+BLK, 2 AMP SLO-BLO FUSE |
| A3J4-4 | 300 | GREEN TARGET BANK RESET | BL+BLK, the same fuse |
| A3J5-2 | 655 | BLUE TARGET BANK RESET, through a #2N5875 TRANSISTOR | BL+BLK, the same fuse |
| A3J5-1 | 644 | YELLOW TARGET BANK RESET, through a #2N5875 TRANSISTOR | BR+BLK, its own 2 AMP SLO-BLO FUSE |

- Line 277 comes in at A6J5-9 and feeds the first four loads directly. Behind them it goes on through a
  normally closed contact of T to a wire marked 066.
- The transistors' emitters go to the coils (wire 288 blue, 222 yellow), their collectors to ground.
- Every coil has a 1N4004 diode.

| Part no. | COILS USED |
| --- | --- |
| A-1496 | POP BUMPER COIL |
| A-17875 | FLIPPER COILS |
| A-16570 | OUTHOLE COIL |
| A-18318 | TARGET BANK RESET COILS |
| A-16570 | HOLE COIL |
| A-16890 | GAME OVER RELAY COIL (Q) |
| A-16890 | TILT RELAY COIL (T) |

## Master driver board

`driver2.gif`, "SCHEMATIC DIAGRAM- MASTER DRIVER", PB00-X111, issue 2, revised 5-78. The same board serves
every System 1 game.

| Output | Transistor | Type | Pin |
| --- | --- | --- | --- |
| L1 | Q1 | MPS-U45 | J5-18 |
| L2 | Q2 | MPS-U45 | J5-19 |
| L3 | Q3 | MPS-U45 | J5-17 |
| L4 | Q4 | MPS-U45 | J5-15 |
| L5 | Q5 | MPS-A13 | J5-13 |
| L6 | Q6 | MPS-A13 | J5-14 |
| L7 | Q7 | MPS-A13 | J5-12 |
| L8 | Q8 | MPS-A13 | J5-11 |
| L9 | Q9 | MPS-A13 | J5-9 |
| L10 | Q10 | MPS-A13 | J5-10 |
| L11 | Q11 | MPS-A13 | J5-8 |
| L12 | Q12 | MPS-A13 | J5-7 |
| L13 | Q13 | MPS-A13 | J5-5 |
| L14 | Q14 | MPS-A13 | J5-6 |
| L15 | Q15 | MPS-A13 | J5-4 |
| L16 | Q16 | MPS-A13 | J5-3 |
| L17 | Q17 | MPS-A13 | J5-1 |
| L18 | Q18 | MPS-A13 | J5-2 |
| L19 | Q19 | MPS-A13 | J3-20 |
| L20 | Q20 | MPS-A13 | J3-18 |
| L21 | Q21 | MPS-A13 | J3-16 |
| L22 | Q22 | MPS-A13 | J3-17 |
| L23 | Q23 | MPS-A13 | J3-15 |
| L24 | Q24 | MPS-A13 | J3-14 |
| L25 | Q33 | MPS-A13 | J3-12 |
| L26 | Q34 | MPS-A13 | J3-13 |
| L27 | Q35 | MPS-A13 | J3-11 |
| L28 | Q36 | MPS-A13 | J3-9 |
| L29 | Q37 | MPS-A13 | J3-7 |
| L30 | Q38 | MPS-A13 | J3-8 |
| L31 | Q39 | MPS-A13 | J3-6 |
| L32 | Q40 | MPS-A13 | J3-5 |
| L33 | Q41 | MPS-A13 | J3-4 |
| L34 | Q42 | MPS-A13 | J3-3 |
| L35 | Q43 | MPS-A13 | J3-2 |
| L36 | Q44 | MPS-A13 | J3-1 |
| KNOCKER | Q25 | 2N6043 | J2-1 |
| TENS CHIME | Q26 | 2N6043 | J2-2 |
| HUNDREDS CHIME | Q27 | 2N6043 | J2-3 |
| THOUSANDS CHIME | Q28 | 2N6043 | J2-4 |
| OUTHOLE | Q32 | 2N6043 | J4-6 |
| SOLENOID #6 | Q31 | 2N6043 | J4-5 |
| SOLENOID #7 | Q30 | 2N6043 | J4-4 |
| SOLENOID #8 | Q29 - Q45 | MPS-U45 - 2N3055 | J4-2 |

Its note 2 gives MPS-A13 for every transistor without a printed type.

## Control board, switch matrix

`cpu3.gif`, "SCHEMATIC DIAGRAM- CONTROL BOARD", PB00-X101, issue 1, revised 2-1-78, page 2 of 3. The same
board serves every System 1 game. J6 also has pin 1 GND and pin 9 SPARE, J7 also pin 8 GND.

| Line | J6 | J7 |
| --- | --- | --- |
| S0 | 8 | 2 |
| S1 | 4 | 3 |
| S2 | 5 | 4 |
| S3 | 6 | 7 |
| S4 | 7 | 6 |
| NOT USED (sixth strobe) | - | 5 |
| R0 | 3 | 12 |
| R1 | - | 13 |
| R2 | - | 14 |
| R3 | - | 17 |
| R4 | - | 16 |
| R5 | - | 15 |
| R6 | - | 11 |
| R7 | - | 10 |

## Control board, direct inputs and option switches

`cpu4.gif`, the same drawing, page 3 of 3.

| Input of U3 | Drawn to |
| --- | --- |
| IN-9 | nothing |
| IN-10 | RESET SW25, a push button to ground |
| IN-11 | J7-1, OUTHOLE SW INPUT |
| IN-12 | J6-2, SLAM SW INPUT |

- Lamp data strobes: DS1 to DS9 go to J5; DS10 (J4-8) and DS11 (J4-9) are marked "NOT USED".
- "ADJUSTABLE PARAMETER MATRIX", inputs IN-1 to IN-8 in order: DS0 reads S4, S3, S2, S1, S8, S7, S6, S5;
  DS1 reads S9 to S16; DS2 reads S17 to S24.

## Relay contacts

- `s1coils2.gif`, coils the CPU does not control: +24 V reaches the playfield at A6J5 and passes a normally
  closed contact of T and then a normally open contact of Q. Behind both hang the bumper and kicking-rubber
  switches and, back through A6J5, the two flipper buttons.
- `s1lamps.gif`, lamps the CPU controls: +6 V DC passes A6J4 and a normally closed contact of T before it
  reaches the lamps, "1 OF 36".
