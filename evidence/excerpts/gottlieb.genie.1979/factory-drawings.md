# Gottlieb's drawings: three sheets of the Genie manual and the common System 1 boards

Three sheets, C-19273, C-19271 and C-19272, are Genie's own. A Pinside member posted the first two (post 7756324 of the "Genie
owners club" topic); the PinRepair guide (http://www.pinrepair.com/sys1/) reproduces all three as its examples. The others are
drawings of the boards every System 1 game shares, also from that guide. Those say nothing about which loads this game connects. The
whole manual came to hand later; `manual.md` has the rest of it. Transcribed by a curator, the common sheets on 2026-12-23, the others on 2027-01-01.

## Genie switch matrix, C-19273

`pinside_forum_7756324_09de4689c333.png`, page 17, title "SWITCH MATRIX", "USED ON GENIE #435SS", SHA-256
`f2fa13e824a9f0bc53f223379032f459d4d0ae9d48af1a14788d0b42af504a2e`. Complete sheet.

| Line | Pin | Wire |
| --- | --- | --- |
| return 0 | A1J7-12; A1J6-6 (so drawn) | 066 |
| return 1 | A1J7-13 | 100 |
| return 2 | A1J7-14 | 122 |
| return 3 | A1J7-17 | 133 |
| return 4 | A1J7-16 | 144 |
| return 5 | A1J7-15 | 155 |
| return 6 | A1J7-11 | 166 |
| return 7 | A1J7-10 | 366 |
| strobe 0 | A1J7-2; A1J6-8 | 011 |
| strobe 1 | A1J7-3; A1J6-4 | 022 |
| strobe 2 | A1J7-4; A1J6-5 | 033 |
| strobe 3 | A1J7-7; A1J6-6 | 044 |
| strobe 4 | A1J7-6 | 055 |

The cells. Every contact is drawn open, with a diode in series.

| Return | Strobe | Printed description | Cell wire |
| --- | --- | --- | --- |
| 0 | 0 | PLAY/TEST | 100 |
| 0 | 1 | #1 COIN CHUTE | 122 |
| 0 | 2 | #2 COIN CHUTE | 133 |
| 0 | 3 | REPLAY BUTTON | 144 |
| 1 | 0 | "A" ROLLOVER SW'S. (2) | 200 |
| 1 | 1 | "B" ROLLOVER SW'S. (2) | 211 |
| 1 | 3 | "C" ROLLOVER SW'S. (2) | 222 |
| 1 | 4 | "D" ROLLOVER SW'S. (2) | 233 |
| 2 | 0 | #1 YELLOW DROP TARGET | 377 |
| 2 | 1 | #2 YELLOW DROP TARGET | 477 |
| 2 | 3 | #3 YELLOW DROP TARGET | 577 |
| 2 | 4 | #4 YELLOW DROP TARGET | 677 |
| 3 | 0 | #1 RED DROP TARGET | 300 |
| 3 | 1 | #3 RED DROP TARGET | 311 |
| 3 | 3 | SPIN TARGET | 866 |
| 4 | 0 | "SPECIAL" TARGET | 077 |
| 4 | 1 | KICKOUT HOLE | 111 |
| 4 | 3 | BOTTOM POP BUMPER | 555 |
| 4 | 4 | LEFT "EXTRA BALL" TARGET | 333 |
| 5 | 0 | 10 POINT CONTACTS (10) | 033 |
| 5 | 1 | RIGHT "EXTRA BALL" TARGET | 766 |
| 5 | 3 | TOP ROLLOVER BUTTONS (3); TOP POP BUMPERS (2) | 177 |
| 5 | 4 | 3000 POINT ROLLOVERS (2) | 133 |
| 6 | 0 | #5 RED DROP TARGET | 344 |
| 6 | 1 | #7 RED DROP TARGET | 355 |
| 6 | 3 | 500 & ADD BONUS ROLLOVERS (3); CENTER TARGET | 122 |
| 6 | 4 | BOTTOM ROLLOVER BUTTONS (2) | 100 |
| 7 | 0 | #2 WHITE DROP TARGET | 244 |
| 7 | 1 | #4 WHITE DROP TARGET | 255 |
| 7 | 3 | OUTSIDE ROLLOVERS (3) | 066 |
| 7 | 4 | #6 WHITE DROP TARGET | 266 |

- Drawn without a name and with an empty wire box: 12, 22, 32, 42, 52, 62, 72, 34.
- The coin chutes, the play/test button and the replay button hang on A6J1/P1 (pins 1 to 5) and A1J6.
- Strobe 4, return 0 is the tilt: from strobe 4 through a contact of Q (wire 444) to wire 666, and from there through two
  contacts in parallel to return 0, "TILT PANEL SW.04" on A6J1-6 and "PLAYBOARD TILT SW.".
- Outside the matrix: A1J7-1 (wire 833) goes through "OUTHOLE SW." to A1J7-8 (wire 54). From the same point a contact of Q leads
  to wire 077, A6J5-13, and a contact of T to wire 177, A6J5-14.
- "NOTE: ALL DIODES ARE 1N270".
- The pin at return 0 in the J6 row reads A1J6-6, which the sheet also gives to strobe 3. The control board drawing has return 0
  at J6 pin 3, and so has the chart.

## Genie playboard solenoids, C-19271

`pinside_forum_7756324_39fc21db6b5a.png`, page 18, title "PLAYBOARD SOLENOIDS", "USED ON GENIE #435SS", SHA-256
`74ee60881b0f63e2ab79c91f836a8f939ec9a50b7e20ee876671d7b6e7367d4f`. Complete sheet.

| Coil | Driven from | Wire | Supply | Coil number |
| --- | --- | --- | --- | --- |
| 7 POS. TARGET BANK RESET (drawn twice, in parallel) | A3J4-2 | 311 | 277 through 2 AMP SLO-BLO, then 188 | A-18102 |
| 4 POS. TARGET BANK RESET | A3J4-4 | 300 | 277 through the same 2 AMP SLO-BLO, then 188 | A-18318 |
| KICKOUT HOLE | A3J4-5 | 266 | 277 | A-16570 |
| OUTHOLE | A3J4-6 | 200 | 277 | A-16570 |
| GAME OVER RELAY (Q) | A3J5-18 | 400 | 277 | A-16890 |
| TILT RELAY (T) | A3J5-19 | 411 | 277 | A-16890 |
| KICKING RUBBER | two contacts in parallel, each KICKING RUBBER SW. | [none] | 322 | A-5194 |
| TOP LEFT POP BUMPER | TOP LEFT POP PUMPER SW. (so printed) | [none] | 322 | A-1496 |
| TOP RIGHT POP BUMPER | TOP RIGHT POP BUMPER SW. | [none] | 322 | A-1496 |
| BOTTOM POP BUMPER | BOTTOM POP BUMPER SW. | [none] | 322 | A-5194 |
| TOP LEFT FLIPPER | ON BOTTOM LEFT FLIPPER SW. | 588 | 322 | A-17875 |
| TOP RIGHT FLIPPER | ON BOTTOM RIGHT FLIPPER SW. | 688 | 322 | A-17875 |
| BOTTOM LEFT FLIPPER | A6J5-4 | 344 | [the line itself] | A-17875 |
| BOTTOM RIGHT FLIPPER (drawn twice, in parallel) | A6J5-5 | 355 | [the line itself] | A-17875 |

- Supply 277 enters at A6J5-9. It passes a normally closed contact of T, wire 388 and a normally open contact of Q and becomes
  322, which also leaves for the bottom board at A6J5-2 and A6J5-3 and comes back from the flipper buttons as 344 and 355.
- The return of the seven coils right of the relay contacts is wire 54, A6J5-10. Each coil has a diode 1N4004.
- Each of the five flipper coils has a tap that a normally closed contact of its own connects to the supplied end: "ON TOP LEFT
  FLIPPER", "ON TOP RIGHT FLIPPER", "ON BOTTOM LEFT FLIPPER" and twice "ON BOTTOM RIGHT FLIPPER". These are the
  end-of-stroke contacts.
- The contacts "ON BOTTOM LEFT FLIPPER SW." and "ON BOTTOM RIGHT FLIPPER SW." that feed the top flippers are drawn open.

## Genie playboard illumination, C-19272

`genie1.gif`, title "PLAYBOARD ILLUMINATION", "USED ON GENIE #435SS". Complete sheet.

| Lamp | Pin | Wire | Printed description |
| --- | --- | --- | --- |
| L4 | A3J5-15 | 433 | SAME PLAYER SHOOTS AGAIN LIGHT |
| L6 | A3J5-14 | 466 | ADVANCE MULTIPLIER LIGHT |
| L5 | A3J5-13 | 455 | SPIN TARGET LIGHT |
| L7 | A3J5-12 | 500 | BOTTOM "D" ROLLOVER LIGHT |
| L8 | A3J5-11 | 511 | BOTTOM "C" ROLLOVER LIGHT |
| L10 | A3J5-10 | 533 | BOTTOM "B" ROLLOVER LIGHT |
| L9 | A3J5-9 | 522 | BOTTOM "A" ROLLOVER LIGHT |
| L11 | A3J5-8 | 544 | LEFT "EXTRA BALL" LIGHT |
| L12 | A3J5-7 | 566 | 5000 WHEN LIT LIGHT |
| L14 | A3J5-6 | 611 | TOP "D" ROLLOVER LIGHT |
| L13 | A3J5-5 | 600 | TOP "C" ROLLOVER LIGHT |
| L15 | A3J5-4 | 622 | TOP "B" ROLLOVER LIGHT |
| L16 | A3J5-3 | 633 | TOP "A" ROLLOVER LIGHT |
| L18 | A3J5-2 | 655 | SCORE BONUS WHEN LIT LIGHT |
| L17 | A3J5-1 | 644 | "SPECIAL" LIGHT |
| L19 | A3J3-20 | 700 | 5X BONUS LIGHT |
| L20 | A3J3-18 | 711 | 4X BONUS LIGHT |
| L22 | A3J3-17 | 733 | 3X BONUS LIGHT |
| L21 | A3J3-16 | 722 | 2X BONUS LIGHT |
| L23 | A3J3-15 | 744 | 1000 BONUS LIGHT |
| L24 | A3J3-14 | 755 | 2000 BONUS LIGHT |
| L26 | A3J3-13 | 811 | 4000 BONUS LIGHT |
| L25 | A3J3-12 | 800 | 3000 BONUS LIGHT |
| L27 | A3J3-11 | 822 | 5000 BONUS LIGHT |
| L28 | A3J3-9 | 833 | 6000 BONUS LIGHT |
| L30 | A3J3-8 | 855 | 8000 BONUS LIGHT |
| L29 | A3J3-7 | 844 | 7000 BONUS LIGHT |
| L31 | A3J3-6 | 111 | 9000 BONUS LIGHT |
| L32 | A3J3-5 | 333 | 10,000 BONUS LIGHT |
| L33 | A3J3-4 | 444 | 20,000 BONUS LIGHT |
| [blank] | A3J3-3 | [none] | NOT USED |
| [blank] | A3J3-2 | [none] | NOT USED |
| L36 | A3J3-1 | 777 | RIGHT "EXTRA BALL" LIGHT |

- Supply of the controlled lamps: wire 888, A6J4-6, goes straight to L4. Behind that branch a normally closed contact of T leads to
  wire 088, which feeds all the others.
- Two lines pass through: 433 of L4 also to A6J5-7, and 422 from A3J5-17 to A6J4-1.
- General illumination: wire 233, A6J5-1, goes to two pairs of contacts. Q: closed when pulled in 255 to A6J4-8, closed at rest
  366 to A6J5-6. T: closed when pulled in 822 to A6J5-8, closed at rest 288 to the playboard's lamps, drawn as "POP BUMPER LIGHTS
  (3)", "KICKOUT HOLE LIGHT" and "PLAYBOARD ILLUMINATION LIGHTS (36)" in parallel. Return 000, A6J4-7.
- Six ground lines, wire 54: A6J4-2 to A3J3-21, A6J4-3 to A3J5-16, A6J4-4 to A3J3-10, A6J4-5 to A3J3-19, A6J5-11 to A3J4-1, A6J5-12 to
  A3J4-7.
- Colour code: 0 Black, 1 Brown, 2 Red, 3 Orange, 4 Yellow, 5 Green, 6 Blue, 7 Purple, 8 Slate, 9 White.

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
SCHEMATIC", C-19410. Common System 1 drawings. C-19393 has the speaker and the sound board that this game uses.

- C-19393: the rectifier's 6 V DC (wire 888) leaves by two ways, A6P3-11 to the light box and A6P4-6 to the
  playfield. Its 25 V DC (wire 277) goes to the knocker, to A6P5-9 (playfield) and to A6P1-11 (coin lockout).
- C-19410, light box, fed with 6 V DC straight from A6J3-11: HIGH GAME TO DATE LIGHT on A6J3-2 (wire 422) and SHOOT
  AGAIN LIGHT (#455) on A6J3-3 (wire 433). No relay contact lies in this feed.
- C-19410, light box, 6.3 V AC, return A6J3-13: BALL IN PLAY LIGHT on A6J3-15 (255), GAME OVER LIGHT (#455) and
  MATCH LIGHT together on A6J3-1 (366), TILT LIGHT on A6J3-10 (822). The NAME & SCENE LIGHTS hang between A6J3-12
  (222) and A6J3-13.
- C-19393, 6.3 V AC of transformer C-19303: wire 266 feeds two fuses. "10 AMP", wire 233, goes to A6P1-7 (cabinet)
  and A6P5-1 (playfield); "12 AMP", wire 222, goes to A6P3-12 (light box). The return, wire 000, goes to A6P3-13,
  A6P4-7 (playfield) and A6P1-14 (cabinet). The chart gives the same two values.
- C-19410, cabinet: COIN CHUTE LIGHTS, two lamps between A6J1-7 (233) and A6J1-14 (000).
- Both sheets print the colour code: 0 black, 1 brown, 2 red, 3 orange, 4 yellow, 5 green, 6 blue, 7 purple, 8 slate;
  C-19410 adds 9 white.
- The legends' lines come from the playfield harness: A6P5-6 game over, A6P4-1 high game to date, A6P5-7 shoot
  again, A6P5-8 tilt, A6P4-8 ball in play.

## Multi-mode sound board, C-19389

`sound2.gif`, title "MULTI-MODE SOUND BOARD SCHEMATIC", "D. SCHEMATIC DIAGRAM". The type of board Genie carries; the sheet
names no game.

| Input of U2 | Line |
| --- | --- |
| PB0 | A7J1-5, "1000's" |
| PB1 | A7J1-4, "100's" |
| PB2 | A7J1-6, "10's" |
| PB3 | A7J1-7, "TILT" |
| PB6 | A7J1-3, "GAME OVER" |
| PB4 | switch S2, "ATTRACT MODE TUNE", to ground |
| PB7 | switch S1, "SOUND/TONES", to ground |

- S3, "TEST", a push button to ground at the NMI input of the processor U1.
- A volume control of 25 kilohms before the amplifier U8, whose output is A7J1-8.
