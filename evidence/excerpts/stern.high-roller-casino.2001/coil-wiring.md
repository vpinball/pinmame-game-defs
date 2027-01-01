# High Roller Casino — Backbox I/O Power Driver Board Wiring

Transcribed from `Stern_2001_High_Roller_Casino_Manual.pdf` (Stern *High Roller Casino* game manual, 170-page PDF with a text layer), PDF page 105 (printed page 91); PDF page 35 (printed page 21) shows the same drawing. Only what differs from the coil chart or adds to it is written down here.

- Q8, BRN-GRY J8-P9, goes through a #906 bulb X1 to the line `ORG 20V DC` together with Q21 (#906 X1), Q30 (#906 X1), Q31 (#89 X2) and Q32 (#906 X1). The coil chart gives Q8 the line YEL-VIO, 50v.
- The stepper motor (SPI 041-5062-01, "Haydon Nº 36864-12 ??") has two windings with centre taps on WHT. Their supply is `FROM GRY-RED Power Out +12v DC`, J16-P3; the coil chart prints 20v DC for the same pin. Wires at the motor: RED, BLK, GRN, BLU. Four 1N4004 diodes are on terminal strips.
- The optional coin meter takes `RED Power Out +5v DC` from J16-P8; the coil chart prints J16-P7.
- The roulette motor (SPI 041-5078-00) lies between BRN J7-P1 (+20v DC) and BRN-VIO (Q7).
- Magnet 24-780 on BLU-GRN (Q13), fed by VIO-YEL from J10-P3 through fuse F20 (3A Slo-Blo).
- Q14 23-1100 over GRY-YEL, Q15 22-900 over GRY-YEL and Q16 22-1080 over BLU-YEL have a 3A Slo-Blo fuse each under the playfield, fed by RED-YEL J10-P1/P2, +50v DC.
- Solenoid expander, "For UK USE ONLY (Skill Shots: Left & Right Up/Down Posts, and Center Up/Down Post)": J3 pin 11 BLU-WHT to CN1-4, pin 10 GRN-WHT to CN1-2, pin 9 BRN-WHT to CN1-1; CN2-5 WHT 26-1200 AUX 1 (Left Up/Down Post), CN2-4 RED 23-1100 AUX 2 (Center), CN2-3 ORG 26-1200 AUX 3 (Right), CN2-1 GND; supply BRN J7-P1, +20v DC.
- Q1 to Q16 are STP20N10L (110-0106-00), Q17 to Q32 TIP122 (110-0067-00).
