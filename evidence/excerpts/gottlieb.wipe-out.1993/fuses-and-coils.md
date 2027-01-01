# Wipe Out: playboard fuses, coils and two kinds of switch

Source: Wipe Out (Game #738) instruction manual, scan published as Scribd document 649634248, 84 page images.

"PLAYBOARD FUSES, COILS/COLORS/SLEEVES", image 29, printed page 25:

| Fuse | Rating | Usage | Coil / colour |
| --- | --- | --- | --- |
| F15 | 1-1/2 AMP SLO-BLO | TOP POP BUMPER (Q1) | 16570 (GREEN) |
| F16 | 1-1/2 AMP SLO-BLO | CENTER POP BUMPER (Q2) | 16570 (GREEN) |
| F17 | 1-1/2 AMP SLO-BLO | BOTTOM POP BUMPER (Q3) | 16570 (GREEN) |
| F18 | 1-1/2 AMP SLO-BLO | BOT. L. KICK RUBBER (Q4) | 5195 (WHITE) |
| F19 | 1-1/2 AMP SLO-BLO | BOT. R. KICK RUBBER (Q5) | 5195 (WHITE) |
| F20 | 1-1/2 AMP SLO-BLO | TOP KICKING RUBBER (Q6) | 5195 (WHITE) |
| F21 | 2-1/2 AMP SLO-BLO | LEFT FLIPPER | 25959 (RED) |
| F22 | 2-1/2 AMP SLO-BLO | RIGHT FLIPPER | 25959 (RED) |
| F23 | 1/2 AMP SLO-BLO | BALL RELEASE (Q28) | 26451 (YELLOW) |
| F23 |  | OUTHOLE (Q29) | 26451 (YELLOW) |
| F24 | 1-1/2 AMP SLO-BLO | SKI-LIFT GATE (Q7) | 27642 (YELLOW) |
| F25 | 1 AMP SLO-BLO | LEFT SLALOM (Q8) | 26450 (PINK) |
| F26 | 1 AMP SLO-BLO | RIGHT SLALOM (Q9) | 26450 (PINK) |
| F27 | 1-1/2 AMP SLO-BLO | 4 BANK RESET (Q11) | 16570 (GREEN) |
| F28 | 1/2 AMP SLO-BLO | STARTING GATE PLUNGER(Q13) | 26451 (YELLOW) |
| F29 | 1 AMP SLO-BLO | UPKICKER (Q10) | 17876 (TAN) |

"COIL CHART", image 30, the coils this game uses:

| Part | Where used | Ohms | Turns | Wire gauge |
| --- | --- | --- | --- | --- |
| A-5195 | GENERAL PURPOSE | 12.3 | 1305 | #26 |
| A-16570 | GENERAL PURPOSE | 15.5 | 1450 | #27 |
| A-17876 | GENERAL PURPOSE | 24 | 1750 | #28 |
| A-26450 | GENERAL PURPOSE | 42 | 2400 | #29 |
| A-26451 | GENERAL PURPOSE | 65.8 | 3000 | #30 |
| A-25959 | FLIPPER (NEW UNIT) | 3.85/202 | 720/3325 | #24/#33 |
| A-27642 | FLIPPER (NEW UNIT) | 9.1/203 | 950/3700 | #27/#33 |

Theory of operation, image 26, printed page 22:

- Optical interface: "As a ball passes between the opto transmitter and receiver, the light beam is broken. [...] Comparitor output pin 13 begins pulsing low and passes the strobes through Q1 to the return line to signal a closed switch."
- SMART SWITCH (Piezo Film Sensor): "This circuit then generates a momentary output which resembles that of contact points being closed. The switch design used in rollover and spot target applications generates an output signal as the beam which contains the
  piezo film returns to its rest position after it is actuated. The switch design used for pop bumpers generates an output signal as the beam is deflected".
