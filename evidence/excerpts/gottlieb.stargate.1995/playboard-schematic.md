# Stargate: Playboard Schematic Diagram, 30699, and Motor Interface Board (printed pages 55-56)

Source: Stargate operation manual, scan `SG Manual.pdf` (77 PDF pages, no text layer). PDF page 52. "USED ON #742", drawn 01-24-95. "ALL DIODES ARE TYPE 1N4004." The numbers are wire
colours (printed page 24). Names follow the Solenoid Assignments list. The coil numbers carry the drawing's prefix "A-". The two
motor numbers, 31104 and 31103, are not on this drawing; they come from the assembly pages (excerpt glider-and-pyramid).

| Solenoid | Transistor | Driver board pin | Wire | Load | Coil | Supply wire | Fuse |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SOL.0 | Q1 | A3J5-1 | 200 | BOTTOM POP BUMPER | A-16570 | 300 | F15, 1-1/2 A |
| SOL.1 | Q2 | A3J5-2 | 211 | TOP POP BUMPER | A-16570 | 311 | F16, 1-1/2 A |
| SOL.2 | Q3 | A3J5-3 | 222 | LEFT KICKING RUBBER | A-5195 | 322 | F17, 1-1/2 A |
| SOL.3 | Q4 | A3J5-4 | 233 | RIGHT KICKING RUBBER | A-5195 | 333 | F18, 1-1/2 A |
| SOL.4 | Q5 | A3J5-5 | 244 | LEFT KICKING TARGET | A-5195 | 344 | F19, 1-1/2 A |
| SOL.5 | Q6 | A3J5-6 | 255 | CENTER KICKING TARGET | A-5195 | 355 | F20, 1-1/2 A |
| SOL.6 | Q7 | A3J5-7 | 266 | RIGHT KICKING TARGET | A-5195 | 366 | F21, 1-1/2 A |
| SOL.7 | Q8 | A3J5-8 | 277 | LOWER LEFT KICKER | A-19300 | 377 | F25, 2 A |
| SOL.8 | Q9 | A3J5-18 | 300 | SHOOTER LANE KICKER | A-19300 | 011 | F26, 2 A |
| SOL.9 | Q10 | A3J5-17 | 311 | TOP LEFT UPKICKER | A-16570 | 022 | F27, 1-1/2 A |
| SOL.10 | Q11 | A3J5-16 | 322 | TOP CENTER UPKICKER | A-17876 | 033 | F28, 1 A |
| SOL.11 | Q12 | A3J5-15 | 333 | TOP RIGHT UPKICKER | A-17876 | 044 | F29, 1 A |
| SOL.12 | Q13 | A3J5-14 | 344 | LOWER LEFT BALL GATE | A-31272 | 200 | F30, 1/2 A |
| SOL.13 | Q14 | A3J5-13 | 355 | LEFT PIVOT TARGET | A-31272 | 211 | F31, 1/2 A |
| SOL.14 | Q15 | A3J5-12 | 366 | RIGHT PIVOT TARGET | A-31272 | 233 | F32, 1/2 A |
| SOL.15 | Q16 | A3J5-11 | 377 | PYRAMID UNIT | A-31272 | 244 | F33, 1/2 A |
| SOL.16 | Q17 | A3J6-17 | 100 | 3 BANK TARGET RESET | A-26926 | 266 | F35, 1 A |
| SOL.17 | Q18 | A3J6-16 | 111 | 2 BANK TARGET RESET | A-26450 | 255 | F34, 1/2 A |
| SOL.18 | Q19 | A3J6-15 | 122 | ROLLOVER TARGET RESET | A-26450 | 255 | F34, 1/2 A |
| SOL.19 | Q20 | A3J6-14 | 133 | ROLLOVER TARGET TRIP | A-26452 | 255 | F34, 1/2 A |
| SOL.21 | Q22 | A3J6-12 | 155 | ROPE LIGHTS |  |  |  |
| SOL.22 | Q23 | A3J6-11 | 166 | (LEFT & RIGHT) GLIDER MOTOR | motor |  |  |
| SOL.23 | Q24 | A3J6-10 | 177 | (FORWARD) GLIDER MOTOR | motor |  |  |
| SOL.25 | Q26 | A3J6-2 | 511 | LIGHTBOX ILLUM. RELAY (A) | A-16890 | 588 |  |
| SOL.26 | Q27 | A3J6-3 | 522 | TICKET/COIN METER ENABLE |  |  |  |
| SOL.27 | Q28 | A3J6-4 | 533 | BALL RELEASE | A-26451 | 255 | F34, 1/2 A |
| SOL.28 | Q29 | A3J6-5 | 544 | OUTHOLE | A-26451 | 255 | F34, 1/2 A |
| SOL.29 | Q30 | A3J6-6 | 555 | KNOCKER |  |  |  |
| SOL.30 | Q31 | A3J6-7 | 566 | TILT RELAY (T) | A-16890 | 588 |  |
| SOL.31 | Q32 | A3J6-8 | 577 | GAME OVER RELAY (Q) | A-16890 | 588 |  |

SOL.20 (Q21, A3J6-13, wire 144) and SOL.24 (Q25, A3J6-1, wire 500) end open. The coils are fed with +48 VDC on wires 288, the
three relays with +20 VDC on wire 588.

- Coils 31272 (ball gate, both pivot targets, pyramid) have a tapped winding. A normally closed switch, printed "ON GATE SW", "ON
  L.PIVOT SW", "ON R.PIVOT SW" and "ON PYRAMID SW", joins the tap to the supply. The sensor board 2A15 J1 taps the gate switch (pin
  4, wire 711; pin 7, wire 200) and the pyramid switch (pin 3, wire 733; pin 8, wire 244). The pivot switches go nowhere else.
- Motors: SOL.22 drives the "(LEFT & RIGHT) GLIDER MOTOR" through interface board 1A28 and wires 144 and 777; SOL.23 drives the
  "(FORWARD) GLIDER MOTOR" through connector A9J16/P16, interface board 2A28 and wires 155 and 777. The supply is +20 VDC.
- Rope lights: wire 155 leaves for the lightbox at A9J5-13.
- Ticket meter (SOL.26) and knocker (SOL.29) leave for the cabinet at A9J2-7 and A9J2-6.
- "(16) 44 PLAYBD ILLUMINATION": 6 VAC on wire 088 passes a normally closed contact of the tilt relay T to wire 788, the sixteen
  lamps and the common wire 000. A normally closed contact of relay A does the same for the lightbox (wires 066 and 488).
- Flashers, one #67 lamp each, between a lightbox wire and wire 444, which is fed from +20 VDC through R1, .33 ohm 5 W:

| Flasher | A9J5 pin | Wire |
| --- | --- | --- |
| REBELLION | 7 | 600 |
| TOP LEFT | 8 | 611 |
| LEFT STARGATE | 9 | 622 |
| RIGHT STARGATE | 10 | 633 |
| TOP RIGHT | 11 | 644 |
| BOTTOM RIGHT | 12 | 655 |

  LEFT STARGATE runs through connector A9J21/P21, RIGHT STARGATE through A9J22/P22.
- Flippers, all A-25959, each with a normally closed end-of-stroke switch and a 2.2 uF 200 V capacitor:

| Flipper | Cabinet wire and pin | Supply wire | Fuse |
| --- | --- | --- | --- |
| BOT L. | 022, A9J2-1 | 055 | F22, 2.5 A |
| BOT R. | 033, A9J2-2 | 066 | F23, 2.5 A |
| TOP R. | 055, A9J2-4 | 077 | F24, 2.5 A |

  Wire 044 at A9J2-3 ends open. Two contacts of the game over relay Q feed F22 (wire 388) and F23 and F24 (wire 188) from 288. The
  same relay contact on 388 feeds F15 to F21, the pop bumpers, kicking rubbers and kicking targets. The sensor board 1A15 J1 taps
  wires 022 (pin 4) and 033 (pin 3).

Motor Interface Board (A28), MA-2026: input header P1, output header P2, a TIP120 transistor Q1 across the output, diodes D1 and
D2, capacitor C1, resistor R1 and two ferrite beads.
