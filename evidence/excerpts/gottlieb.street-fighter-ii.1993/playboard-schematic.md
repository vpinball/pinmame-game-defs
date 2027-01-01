# Street Fighter II: Playboard Schematic Diagram 29576 (printed pages 55-56)

Source: Street Fighter II (Game #735) instruction manual, scan published as Scribd document 413307342, 68 page images. Image 51. Drawn 12-17-92.

| Solenoid | Transistor | Pin | Wire | Load | Coil or lamp | Supply wire | Fuse |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SOL.0 | Q1 | A3J5-1 | 200 | POP BUMPER | A-16570 | 300 | F15, 1-1/2 A |
| SOL.1 | Q2 | A3J5-2 | 211 | LEFT KICKING RUBBER | A-5195 | 311 | F16, 1-1/2 A |
| SOL.2 | Q3 | A3J5-3 | 222 | RIGHT KICKING RUBBER | A-5195 | 322 | F17, 1-1/2 A |
| SOL.3 | Q4 | A3J5-4 | 233 | BOTTOM LEFT UPKICKER | A-26450 | 888 | F21, 1 A |
| SOL.4 | Q5 | A3J5-5 | 244 | BOTTOM RIGHT UPKICKER | A-26450 | 888 | F21, 1 A |
| SOL.5 | Q6 | A3J5-6 | 255 | LEFT PLUNGER GATE | A-26451 | 044 | F23, 1/2 A |
| SOL.6 | Q7 | A3J5-7 | 266 | RIGHT PLUNGER GATE | A-26451 | 055 | F24, 1/2 A |
| SOL.7 | Q8 | A3J5-8 | 277 | LEFT STARGATE | A-27643 | 266 | F25, 1 A |
| SOL.8 | Q9 | A3J5-18 | 300 | RIGHT STARGATE | A-27643 | 266 | F25, 1 A |
| SOL.9 | Q10 | A3J5-17 | 311 | LEFT HOLE | A-26450 | 277 | F22, 1/2 A |
| SOL.10 | Q11 | A3J5-16 | 322 | RIGHT HOLE | A-26450 | 277 | F22, 1/2 A |
| SOL.11 | Q12 | A3J5-15 | 333 | wire ends open |  |  |  |
| SOL.12 | Q13 | A3J5-14 | 344 | wire ends open |  |  |  |
| SOL.13 | Q14 | A3J5-13 | 355 | CAR RESET | A-16890 | 277 | F22, 1/2 A |
| SOL.14 | Q15 | A3J5-12 | 366 | TOP LEFT, #67 | (1) 67 | 444 |  |
| SOL.15 | Q16 | A3J5-11 | 377 | LIGHTSTRIP, #67 | (1) 67 | 444 |  |
| SOL.16 | Q17 | A3J6-17 | 100 | LEFT BOTTOM, #67 | (1) 67 | 444 |  |
| SOL.17 | Q18 | A3J6-16 | 111 | LEFT RAMP, #67 | (1) 67 | 444 |  |
| SOL.18 | Q19 | A3J6-15 | 122 | LEFT FLIPPER, #67 | (1) 67 | 444 |  |
| SOL.19 | Q20 | A3J6-14 | 133 | RIGHT BOTTOM, #67 | (1) 67 | 444 |  |
| SOL.20 | Q21 | A3J6-13 | 144 | RIGHT CENTER, #67 | (1) 67 | 444 |  |
| SOL.21 | Q22 | A3J6-12 | 155 | RIGHT TOP, #67 | (1) 67 | 444 |  |
| SOL.22 | Q23 | A3J6-11 | 166 | RIGHT FLIPPER, #67 | (1) 67 | 444 |  |
| SOL.23 | Q24 | A3J6-10 | 177 | LOWER PLAYFIELD FLIPPER RELAY(S) | A-16890 | 588 |  |
| SOL.24 | Q25 | A3J6-1 | 500 | MOTOR RELAY (B) | A-16890 | 588 |  |
| SOL.25 | Q26 | A3J6-2 | 511 | LIGHTBOX INSERT ILLUM. RELAY (A) | A-16890 | 588 |  |
| SOL.26 | Q27 | A3J6-3 | 522 | TICKET COIN/METER ENABLE |  |  |  |
| SOL.27 | Q28 | A3J6-4 | 533 | BALL RELEASE | A-26451 | 277 | F22, 1/2 A |
| SOL.28 | Q29 | A3J6-5 | 544 | OUTHOLE | A-26451 | 277 | F22, 1/2 A |
| SOL.29 | Q30 | A3J6-6 | 555 | KNOCKER | A-5195 | 288 |  |
| SOL.30 | Q31 | A3J6-7 | 566 | TILT RELAY (T) | A-16890 | 588 |  |
| SOL.31 | Q32 | A3J6-8 | 577 | GAME OVER RELAY (Q) | A-16890 | 588 |  |

The names are those of the solenoid list. The coils are fed with +48 VDC (wire 288), the relays with +20 VDC (wire 588), the flashers with +20 VDC through R1, .33 ohm 5 W, on wire 444.

- LEFT STARGATE and RIGHT STARGATE: a normally closed contact, "ON L. GATE SW" and "ON R. GATE SW", with a 0.1 uF 500 V capacitor lies across a part of the winding.
- BOTTOM LEFT and BOTTOM RIGHT UPKICKER: F21 feeds them through the FILTER BD (A16): R1 24K, C1 2200 uF 100 V, D1 1N5401.
- CAR RESET and the LOW PB FLIPPER are in a dashed box marked LOWER PLAYBOARD, behind connector A9J13/P13.
- Motor: 50 VAC on wire 188 and a contact of relay B to the ROTATING FLIPPER MOTOR, wires 188 and 488, with a varistor VR1.
- G.I.: "(12)" LIGHTSTRIP ILLUMINATION through A9J10/P10 and "(15)" PLAYBOARD ILLUMINATION, 6 VAC on wire 088 through a normally closed contact of relay T to wire 788; common 000. A normally closed contact
  of relay A feeds wire 488 to the lightbox insert. "ALL LAMPS ARE TYPE #44" unless otherwise specified.
- The LIGHTSTRIP flasher (SOL.15) runs through the same connector A9J10/P10 as the lightstrip illumination.
- Relays A, Q and T are on the RELAY PANEL.
- KNOCKER (SOL.29, wire 555) and TKT/COIN MTR (SOL.26, wire 522) leave for the cabinet at A9J2-6 and A9J2-7.

Flippers, each with a normally closed contact at the end of its stroke and a 2.2 uF 200 V capacitor:

| Flipper | Coil | Cabinet wire | Supply wire | Fuse |
| --- | --- | --- | --- | --- |
| TOP L. | A-26646 | 044 | 200 | F18, 2.0 A |
| BOT L. | A-25959 | 022 | 211 | F19, 2.5 A |
| BOT R. | A-25959 | 033 | 222 | F20, 2.5 A |
| LOW PB | A-25959 | 055 | 244, and 233 behind a contact of relay S | F26, 2.5 A |

Two contacts of the game over relay Q feed F15 to F20 from +48 VDC, on wires 388 and 188.
