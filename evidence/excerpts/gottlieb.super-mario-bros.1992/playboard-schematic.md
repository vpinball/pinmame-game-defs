# Super Mario Bros.: Playboard Schematic Diagram 28770 (printed pages 55-56)

Source: Super Mario Bros. (Game #733) instruction manual, scan published as Scribd document 675555709, 82 page images. Images 61 and 62. Drawn 03-23-92.

| Solenoid | Transistor | Pin | Wire | Load | Coil or lamp | Supply wire | Fuse |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SOL.0 | Q1 | A9J7-1 | 200 | LEFT POP BUMPER | A-16570 | 255 | F15, 1-1/2 A |
| SOL.1 | Q2 | A9J7-2 | 211 | TOP POP BUMPER | A-16570 | 266 | F16, 1-1/2 A |
| SOL.2 | Q3 | A9J7-3 | 222 | BOTTOM POP BUMPER | A-16570 | 277 | F17, 1-1/2 A |
| SOL.3 | Q4 | A9J7-4 | 233 | LEFT KICKING RUBBER | A-5195 | 300 | F18, 1-1/2 A |
| SOL.4 | Q5 | A9J7-5 | 244 | RIGHT KICKING RUBBER | A-5195 | 311 | F19, 1-1/2 A |
| SOL.5 | Q6 | A9J7-6 | 255 | 1 BANK RESET | A-26450 | 233 | F23, 1/2 A |
| SOL.6 | Q7 | A9J7-7 | 266 | #1 TRIP | A-26452 | 233 | F23, 1/2 A |
| SOL.7 | Q8 | A9J7-8 | 277 | KICKSAVE | A-19300 | 200 | F24, 2 A |
| SOL.8 | Q9 | A9J7-18 | 300 | SHOOTER | A-19300 | 200 | F24, 2 A |
| SOL.9 | Q10 | A9J7-17 | 311 | LEFT UPKICKER | A-26450 | 211 | F25, 1/2 A |
| SOL.10 | Q11 | A9J7-16 | 322 | RIGHT UPKICKER | A-17876 | 244 | F26, 1 A |
| SOL.11 | Q12 | A9J7-15 | 333 | UPKICKER (UPPER PB.) | A-17876 | 244 | F26, 1 A |
| SOL.12 | Q13 | A9J7-14 | 344 | #1, #67, (2) | (2) 67 | 188 |  |
| SOL.13 | Q14 | A9J7-13 | 355 | #2, #67, (2) | (2) 67 | 188 |  |
| SOL.14 | Q15 | A9J7-12 | 366 | #3, #67, (2) | (2) 67 | 188 |  |
| SOL.15 | Q16 | A9J7-11 | 377 | #4, #67, (2) | (2) 67 | 188 |  |
| SOL.16 | Q17 | A9J8-17 | 100 | LEFT RAMP, #67 | (1) 67 | 777 |  |
| SOL.17 | Q18 | A9J8-16 | 111 | RIGHT RAMP, #67 | (1) 67 | 777 |  |
| SOL.18 | Q19 | A9J8-15 | 122 | MARIO'S CAVE, #67, (2) | (2) 67 | 777 |  |
| SOL.19 | Q20 | A9J8-14 | 133 | CASTLE, #67, (2) | (2) 67 | 777 |  |
| SOL.20 | Q21 | A9J8-13 | 144 | BOTTOM LEFT, #67 | (1) 67 | 777 |  |
| SOL.21 | Q22 | A9J8-12 | 155 | LIGHTSTRIP #1, #67 | (1) 67 | 777 |  |
| SOL.22 | Q23 | A9J8-11 | 166 | LIGHTSTRIP #2, #67; UPPER PLAYBOARD, #67 | (2) 67 | 777 |  |
| SOL.23 | Q24 | A9J8-10 | 177 | LIGHTSTRIP #3, #67; BILLBOARD, #67 | (2) 67 | 777 |  |
| SOL.24 | Q25 | A9J8-1 | 500 | MOTOR RELAY (B) | A-16890 | 588 |  |
| SOL.25 | Q26 | A9J8-2 | 511 | LIGHTBOX INSERT ILLUM. RELAY (A) | A-16890 | 588 |  |
| SOL.26 | Q27 | A9J8-3 | 522 | TICKET/COIN METER ENABLE |  |  |  |
| SOL.27 | Q28 | A9J8-4 | 533 | BALL RELEASE | A-26451 | 233 | F23, 1/2 A |
| SOL.28 | Q29 | A9J8-5 | 544 | OUTHOLE | A-26451 | 233 | F23, 1/2 A |
| SOL.29 | Q30 | A9J8-6 | 555 | KNOCKER | A-5195 | 288 |  |
| SOL.30 | Q31 | A9J8-7 | 566 | TILT RELAY (T) | A-16890 | 588 |  |
| SOL.31 | Q32 | A9J8-8 | 577 | GAME OVER RELAY (Q) | A-16890 | 588 |  |

The names are those of the solenoid list. The coils are fed with +48 VDC (wire 288), the relays with +20 VDC (wire 588). R1 and R2, .33 ohm 5 W each, feed the #67 lamps from 588: R1 those of the lightbox insert on wire
188, R2 those of the playboard on wire 777.

- KICKSAVE, SHOOTER and the three upkickers take their current through the FILTER BD (A16), wire 222: R1 24K, C1 2200 uF 100 V, D1 1N5401.
- The UPKICKER of SOL.11, the TOP FLIPPER and one lamp each of the G.I. and of SOL.22 are in the UPPER PLAYBD; one lamp of SOL.23 is on the billboard.
- Motor: 50 VAC on wire 188 and a contact of relay B to the CASTLE MOTOR, with a varistor VR1.
- G.I.: "(10)" LIGHTSTRIP ILLUMINATION, "(1)" UPPER PLAYBOARD and "(15)" PLAYBOARD ILLUMINATION, 6 VAC on wire 088 through a normally closed contact of relay T to wire 788; common 000. A normally closed contact
  of relay A feeds wire 488 to the "(49)" lamps of the lightbox insert. "UNLESS OTHERWISE SPECIFIED ALL LAMPS ARE TYPE #44."
- KNOCKER (SOL.29, wire 555) and TICKET/COIN METER (SOL.26, wire 522) leave for the cabinet.

Flippers, each with a normally closed contact at the end of its stroke and a 2.2 uF 200 V capacitor:

| Flipper | Coil | Cabinet wire | Supply wire | Fuse |
| --- | --- | --- | --- | --- |
| BOT L. | A-25959 | 022 | 011 | F20, 2.5 A |
| BOT R. | A-25959 | 033 | 055 | F21, 2.5 A |
| TOP | A-27642 | 044 | 077 | F22, 1.5 A |

The fourth cabinet wire, 055 at A9J2-4, ends open. A contact of the game over relay Q feeds F15 to F22 from +48 VDC, on wire 388. The sensor board A15 taps wires 022 and 033.
