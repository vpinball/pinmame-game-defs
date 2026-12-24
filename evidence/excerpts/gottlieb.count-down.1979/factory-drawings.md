# Gottlieb's own drawings, as reproduced by the PinRepair guide

The guide (http://www.pinrepair.com/sys1/) reproduces a few factory drawings, which it credits as "From actual
Gottlieb documents". They are the only factory prints available for this game. Retained and transcribed
2026-12-23; the bottom board and the light box 2026-12-24.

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

## Bottom board

`bottom1.gif`, "BOTTOM BOARD SCHEMATIC, SOLID STATE", C-19393. A drawing for System 1 in general. "54" is the ground wire. Left
out here: the mains side with its fuse, filter, switch and outlet; the transformer taps and the alternative transformers;
the ground lines (54) to the light box, the playfield and A3J2-5; and the supply lines to the power supply A2, the sound board A7
and the displays with their fuses (1 AMP SLO-BLO, ¼ AMP SLO-BLO).

| Source | Wire | Goes to |
| --- | --- | --- |
| 25 V AC, 5 AMP SLO-BLO, bridge VK438, 25 V DC | 277 | knocker, A6P5-9 (playfield), A6P1-11 (cabinet) |
| 8 V AC, 5 AMP SLO-BLO, bridge VL038, 6 V DC | 888 | A6P3-11 (light box), A6P4-6 (playfield) |
| 6.3 V AC (266), 10 AMP | 233 | A6P1-7 (cabinet), A6P5-1 (playfield) |
| 6.3 V AC (266), 12 AMP | 222 | A6P3-12 (light box) |
| 6.3 V AC, return | 000 | A6P3-13 (light box), A6P4-7 (playfield), A6P1-14 (cabinet) |
| A1J6-8, through a diode 1N270 | 011, 100 | A6P1-2 |
| A1J6-4, through a diode 1N270 | 022, 122 | A6P1-3 |
| A1J6-5, through a diode 1N270 | 033, 133 | A6P1-4 |
| A1J6-6, through a diode 1N270 | 044, 144 | A6P1-5 |
| A1J6-3 | 066 | A6P1-1 |
| A1J6-2 | 300 | A6P1-8 |
| A1J6-1, grounded here | 54 | A6P1-12 |
| A6P5-13, A6P5-14 (playfield) | 077, 177 | sound board A7J1-3, A7J1-7 |
| A6P5-2 (playfield) | 322 | A6P1-9 (cabinet) |
| A6P5-4 (playfield) | 344 | A6P1-10 (cabinet) |
| ground | 54 | A6P1-15 (cabinet) |
| A7J1-8 (sound board) | 066 | speaker, whose other side is grounded |
| A3J2-1 | 211 | knocker, with a diode 1N4004 across its coil |
| A3J2-2, A3J2-3, A3J2-4 | 311, 244, 255 | sound board A7J1-6, A7J1-4, A7J1-5 |
| A6P5-3 (playfield), RIGHT FLIPPER SW. | 322, 355 | A6P5-5 (playfield) |

- The sources differ on the two lighting fuses. Playfield (233): 10 A here and in the chart, 7½ A on the card in the
  sample game's cabinet. Light box (222): 12 A here, 10 A in the chart and on the card. The card is transcribed with the
  playfield photographs.
- No line on this sheet goes to A6P1-6.

## Light box and cabinet

`bottom2.gif`, "BOTTOM BOARD & LIGHT BOX SCHEMATIC", C-19410, also for System 1 in general.

| Pin | Wire | Light box |
| --- | --- | --- |
| A6J3-15 | 255 | BALL IN PLAY LIGHT |
| A6J3-1 | 366 | GAME OVER LIGHT (#455) and MATCH LIGHT |
| A6J3-10 | 822 | TILT LIGHT |
| A6J3-13 | 000 | 6.3 V AC RETURN of these four and of the NAME & SCENE LIGHTS |
| A6J3-12 | 222 | 6.3 V AC, NAME & SCENE LIGHTS |
| A6J3-2 | 422 | HIGH GAME TO DATE LIGHT |
| A6J3-3 | 433 | SHOOT AGAIN LIGHT (#455) |
| A6J3-11 | 888 | 6 V DC, common side of the last two |

| Pin | Wire | Cabinet |
| --- | --- | --- |
| A6J1-1 | 066 | RETURN ZERO, common side of the next five |
| A6J1-2 | 100 | PLAY/TEST SW. (00) |
| A6J1-3 | 122 | #1 COIN CHUTE SW. (01) |
| A6J1-4 | 133 | #2 COIN CHUTE SW. (02) |
| A6J1-5 | 144 | REPLAY BUTTON SW. (03) |
| A6J1-6 | 155 | TILT SW. (04) |
| A6J1-7, A6J1-14 | 233, 000 | COIN CHUTE LIGHTS, two lamps |
| A6J1-8, A6J1-12 | 300, 54 | ANTI-CHEAT SW. and BALL ROLL ASSEMBLY SW., both normally closed, in series, joined by wire 311 |
| A6J1-9, A6J1-10 | 322, 344 | LEFT FLIPPER SW. |
| A6J1-11, A6J1-15 | 277, 54 | COIN LOCKOUT, A-16890, straight to ground, with a diode 1N4004 across the coil |

- Left out here: the display supply lines A6J3-4 to A6J3-9 (522, 533, 544, 566, 600, 611) and the light box's ground,
  A6J3-14 (54).
- The legends' lines come from the playfield harness: A6P5-6 game over, A6P4-1 high game to date, A6P5-7 shoot
  again, A6P5-8 tilt, A6P4-8 ball in play.
- Wire 322 is therefore the switched 24 V that the playfield sends to both flipper buttons. Count-Down's chart gives
  the same wire as the supply of the pop bumper and of the four bank resets.
- Every line that these sheets share with Count-Down's chart has the same wire number: 211, 222, 233, 244, 255, 277, 311,
  322, 344, 355, 366, 422, 433 and 822.
- Colour code on both sheets: 0 black, 1 brown, 2 red, 3 orange, 4 yellow, 5 green, 6 blue, 7 purple, 8 slate;
  C-19410 adds 9 white.
