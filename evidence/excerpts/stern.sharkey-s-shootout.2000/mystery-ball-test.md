# Sharkey's Shootout — Mystery Ball Test

Transcribed from `manual.pdf` (Stern *Sharkey's Shootout* game manual, 156-page scan), PDF page 38, printed page 24, and PDF pages 136 and 137 (printed pages 122 and 123) for the opto board.
- Pull the interlock switch out to run the test with the coin door open.
- Two tests: `PULSE` pulses the motor and moves the ball in steps; `RUN` cycles the motor to the next correct position and
  stops. The display draws the four optos and names the sign facing the player. Between two signs no box is filled.
- The Mystery Ball has eight signs and is read by four optos on board 520-5194-00. The motor turns the cam clockwise.
- An opto closes when the motor cam's flag bracket passes through it and is open while its beam is clear.
- PDF page 136 names switch 33 as OP1, 34 as OP2, 35 as OP3 and 36 as OP4. PDF page 137 shows OP1 at the top of the board's component
  side, OP2 left, OP3 at the bottom and OP4 right.

Positions in the order the test runs through them, with the closed optos:

| Sign | Closed optos |
| --- | --- |
| Hurry Up | 33 |
| Post Save | 33, 36 |
| Extra Ball | 36 |
| Multiball | 35, 36 |
| Mystery | 35 |
| Jackpot | 34, 35 |
| Prize Money | 34 |
| Mystery Millions | 33, 34 |
