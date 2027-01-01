# Wipe Out: Playboard Schematic Diagram 30100 (printed pages 55-56)

Source: Wipe Out (Game #738) instruction manual, scan published as Scribd document 649634248, 84 page images. Images 61 and 62. Drawn 09-15-93.

| Solenoid | Transistor | Pin | Wire | Load | Coil or lamp | Supply wire | Fuse |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SOL.0 | Q1 | A3J5-1 | 200 | TOP POP BUMPER | A-16570 | 011 | F15, 1-1/2 A |
| SOL.1 | Q2 | A3J5-2 | 211 | CENTER POP BUMPER | A-16570 | 022 | F16, 1-1/2 A |
| SOL.2 | Q3 | A3J5-3 | 222 | BOTTOM POP BUMPER | A-16570 | 033 | F17, 1-1/2 A |
| SOL.3 | Q4 | A3J5-4 | 233 | BOTTOM LEFT KICKING RUBBER | A-5195 | 044 | F18, 1-1/2 A |
| SOL.4 | Q5 | A3J5-5 | 244 | BOTTOM RIGHT KICKING RUBBER | A-5195 | 055 | F19, 1-1/2 A |
| SOL.5 | Q6 | A3J5-6 | 255 | TOP KICKING RUBBER | A-5195 | 066 | F20, 1-1/2 A |
| SOL.6 | Q7 | A3J5-7 | 266 | SKI-LIFT GATE | A-27642 | 211 | F24, 1-1/2 A |
| SOL.7 | Q8 | A3J5-8 | 277 | LEFT SLALOM | A-26450 | 233 | F25, 1 A |
| SOL.8 | Q9 | A3J5-18 | 300 | RIGHT SLALOM | A-26450 | 244 | F26, 1 A |
| SOL.9 | Q10 | A3J5-17 | 311 | UPKICKER | A-17876 | 488 | F29, 1 A |
| SOL.10 | Q11 | A3J5-16 | 322 | 4 BANK RESET | A-16570 | 255 | F27, 1-1/2 A |
| SOL.11 | Q12 | A3J5-15 | 333 | wire ends open |  |  |  |
| SOL.12 | Q13 | A3J5-14 | 344 | STARTING GATE PLUNGER | A-26451 | 277 | F28, 1/2 A |
| SOL.13 | Q14 | A3J5-13 | 355 | TOP POP BUMPER | (1) 44 | 700 |  |
| SOL.14 | Q15 | A3J5-12 | 366 | CENTER POP BUMPER | (1) 44 | 711 |  |
| SOL.15 | Q16 | A3J5-11 | 377 | BOTTOM POP BUMPER | (1) 44 | 722 |  |
| SOL.16 | Q17 | A3J6-17 | 100 | LEFT BOTTOM | (1) 67 | 444 |  |
| SOL.17 | Q18 | A3J6-16 | 111 | LEFT CENTER DOME | (1) 67 | 444 |  |
| SOL.18 | Q19 | A3J6-15 | 122 | LEFT TOP DOME | (1) 67 | 444 |  |
| SOL.19 | Q20 | A3J6-14 | 133 | RIGHT TOP DOME | (1) 67 | 444 |  |
| SOL.20 | Q21 | A3J6-13 | 144 | RIGHT CENTER DOME | (1) 67 | 444 |  |
| SOL.21 | Q22 | A3J6-12 | 155 | RIGHT BOTTOM | (1) 67 | 444 |  |
| SOL.22 | Q23 | A3J6-11 | 166 | #1 | (3) 904 | 555 |  |
| SOL.23 | Q24 | A3J6-10 | 177 | #2 | (3) 904 | 555 |  |
| SOL.24 | Q25 | A3J6-1 | 500 | SKI-LIFT MOTOR RELAY (B) |  | 588 |  |
| SOL.25 | Q26 | A3J6-2 | 511 | LB INSERT ILLUM RELAY (A) | A-16890 | 588 |  |
| SOL.26 | Q27 | A3J6-3 | 522 | TKT/COIN MTR |  |  |  |
| SOL.27 | Q28 | A3J6-4 | 533 | BALL RELEASE | A-26451 | 200 | F23, 1/2 A |
| SOL.28 | Q29 | A3J6-5 | 544 | OUTHOLE | A-26451 | 200 | F23, 1/2 A |
| SOL.29 | Q30 | A3J6-6 | 555 | KNOCKER | A-5195 | 288 |  |
| SOL.30 | Q31 | A3J6-7 | 566 | TILT RELAY (T) | A-16890 | 588 |  |
| SOL.31 | Q32 | A3J6-8 | 577 | GAME OVER RELAY (Q) | A-16890 | 588 |  |

The names are those of this sheet; "#1" and "#2" stand in a box LIGHTBOX INSERT. The coils are fed with +48 VDC (wire 288), the relays with +20 VDC (wire 588). R1 and R2, .33 ohm 5 W each, feed the #67 lamps on wire 444 and the #904 lamps on wire 555 from 588. The
type of SOL.24's relay coil is not printed.

- SOL.13 to SOL.15: each #44 lamp is fed from 588 through a 33 ohm 5 W resistor, and a second 33 ohm resistor leads from the driver's wire to ground.
- SOL.6 SKI-LIFT GATE: a coil with two windings, a normally closed contact ON GATE SW and C5 0.1 uF.
- SOL.9 UPKICKER takes its current through the FILTER BOARD (A16), wire 222: R1 24K/4W, C1 2200 uF 100 V, D1 1N5401.
- SKI-LIFT MOTOR: 50 VAC on wire 188 and a contact of relay B on wire 388, with a varistor VR1.
- G.I.: "(21) 44" PLAYBD ILLUMINATION and "(3) 44" SLALOM PLAYBD ILLUMINATION, 6 VAC on wire 088 through a normally closed contact of relay T to wire 788; common 000. A normally closed contact of relay A feeds wire 488 to the "(41) 555" lamps of LIGHTBOX
  INSERT ILLUMINATION.
- KNOCKER (SOL.29, wire 555) and TKT/COIN MTR (SOL.26, wire 522) leave for the cabinet.

Flippers, each with a normally closed contact at the end of its stroke and a 2.2 uF 200 V capacitor:

| Flipper | Coil | Cabinet wire | Supply wire | Fuse |
| --- | --- | --- | --- | --- |
| BOT L. | A-25959 | 022 | 077 | F21, 2.5 A |
| BOT R. | A-25959 | 033 | 088 | F22, 2.5 A |

Two contacts of the game over relay Q feed F15 to F22 from +48 VDC, on wires 388 and 188. The sensor board A15 taps wires 022 and 033.
