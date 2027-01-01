# High Roller Casino — Opto, Dot Display and Expander Boards

Transcribed from `Stern_2001_High_Roller_Casino_Manual.pdf` (Stern *High Roller Casino* game manual, 170-page PDF with a text layer), PDF pages 144 to 152 (printed pages 130 to 138).

- **Roulette wheel 4-position OPTO board 520-5194-01 (PDF 144-145).** When the flag breaks the beam, the output transistor conducts, which the switch matrix sees as a closed switch. OP2 right (switch 41), OP1 top (42), OP3 left (43), OP4 bottom (44).
- **Slot machine 3-position OPTO boards 520-5195-00 (receiver) and 520-5196-00 (transmitter) (PDF 146-147).** With light on the receiver the switch is open, with the beam blocked it is closed. Receiver outputs: CN7-P8 WHT-RED (switch 34), CN7-P9 WHT-BRN (33), CN7-P7 WHT-ORG (35); common GRN-BLK CN5-P6.
- **Dot display (5x7) x3 board 520-5197-00 (PDF 148-149).** Three 5x7 dot blocks GMA8875C side by side, four 74ACT574 latches, one ULN2003.
- **Solenoid expander board 520-5192-00 (PDF 150-151).** CN1-1 BRN-WHT to J3-P9 drives Q1; CN1-2 GRN-WHT to J3-P10 drives Q2; CN1-4 BLU-WHT to J3-P11 drives Q3. CN2-5 WHT, Left Up/Down Post (Aux. 1), is the collector of Q1; CN2-4 RED, Center Up/Down Post (Aux. 2), of Q2; CN2-3 ORG, Right Up/Down Post (Aux. 3), of Q3. All TIP122. The coil chart and the wiring page connect Aux. 1 with J3-P11 and Aux. 3 with J3-P9.
- **Long-hop OPTO boards 520-5082-00 (transmitter) and 520-5083-01 (receiver) (PDF 152).** "Ball Lock under the Roulette Wheel", switch 32, GRN-YEL and WHT-GRY.
