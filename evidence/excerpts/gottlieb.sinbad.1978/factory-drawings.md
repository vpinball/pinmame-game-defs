# Gottlieb's drawings of the common System 1 boards, as reproduced by the PinRepair guide

The guide (http://www.pinrepair.com/sys1/) reproduces a few factory drawings. None is a sheet of the Sinbad manual,
which is not publicly available; they belong to the boards every System 1 game shares, and say nothing about
which loads this game connects. Transcribed 2026-12-23.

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

## Bottom board and light box

`bottom1.gif`, "BOTTOM BOARD SCHEMATIC, SOLID STATE", C-19393, and `bottom2.gif`, "BOTTOM BOARD & LIGHT BOX
SCHEMATIC", C-19410. Common System 1 drawings: C-19393 also has a speaker and a sound board, which this game
lacks.

- C-19393: the rectifier's 6 V DC (wire 888) leaves by two ways, A6P3-11 to the light box and A6P4-6 to the
  playfield. Its 25 V DC (wire 277) goes to the knocker, to A6P5-9 (playfield) and to A6P1-11 (coin lockout).
- C-19410, light box, fed with 6 V DC straight from A6J3-11: HIGH GAME TO DATE LIGHT on A6J3-2 (wire 422) and SHOOT
  AGAIN LIGHT (#455) on A6J3-3 (wire 433). No relay contact lies in this feed.
- C-19410, light box, 6.3 V AC, return A6J3-13: BALL IN PLAY LIGHT on A6J3-15 (255), GAME OVER LIGHT (#455) and
  MATCH LIGHT together on A6J3-1 (366), TILT LIGHT on A6J3-10 (822). The NAME & SCENE LIGHTS hang between A6J3-12
  (222) and A6J3-13.
- C-19393, 6.3 V AC of transformer C-19303: wire 266 feeds two fuses. "10 AMP", wire 233, goes to A6P1-7 (cabinet)
  and A6P5-1 (playfield); "12 AMP", wire 222, goes to A6P3-12 (light box). The return, wire 000, goes to A6P3-13,
  A6P4-7 (playfield) and A6P1-14 (cabinet). The chart gives 7½ A for the first and 10 A for the second.
- C-19410, cabinet: COIN CHUTE LIGHTS, two lamps between A6J1-7 (233) and A6J1-14 (000).
- Both sheets print the colour code: 0 black, 1 brown, 2 red, 3 orange, 4 yellow, 5 green, 6 blue, 7 purple, 8 slate;
  C-19410 adds 9 white.
- The legends' lines come from the playfield harness: A6P5-6 game over, A6P4-1 high game to date, A6P5-7 shoot
  again, A6P5-8 tilt, A6P4-8 ball in play.
