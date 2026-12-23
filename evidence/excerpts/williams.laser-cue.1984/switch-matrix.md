# Laser Cue — Switch-Matrix Table

Instruction manual `16-520-103`, PDF page 11 / printed `-11-`, lower table. Each cell prints its own number, `(column - 1) * 8 + row`.

| ROW | 1 GRN-BRN 2J2-9 | 2 GRN-RED 2J2-8 | 3 GRN-ORN 2J2-7 | 4 GRN-YEL 2J2-6 | 5 GRN-BLK 2J2-5 | 6 GRN-BLU 2J2-3 | 7 GRN-VIO 2J2-2 | 8 GRN-GRY 2J2-1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WHT-BRN 2J3-9 | PLUMB-BOB TILT 1 | OUTHOLE 9 | UPPER-LEFT JET 17 | C 25 | 1 33 | LEFT KICKER 41 | NOT USED 49 | NOT USED 57 |
| WHT-RED 2J3-8 | BALL-ROLL TILT 2 | FLIPPER RETURN 10 | UPPER-RIGHT JET 18 | U 26 | 2 34 | LOWER-RIGHT 10PT 42 | NOT USED 50 | NOT USED 58 |
| WHT-ORN 2J3-7 | CREDIT BUTTON 3 | LEFT SPECIAL 11 | LOWER JET 19 | E 27 | 3 35 | LANE CHANGE 43 | NOT USED 51 | NOT USED 59 |
| WHT-YEL 2J3-6 | LEFT COIN 4 | RIGHT SPECIAL 12 | B 20 | P 28 | 4 36 | NOT USED 44 | NOT USED 52 | NOT USED 60 |
| WHT-GRN 2J3-5 | CENTER COIN 5 | NOT USED 13 | A 21 | O 29 | 5 37 | NOT USED 45 | NOT USED 53 | NOT USED 61 |
| WHT-BLU 2J3-4 | RIGHT COIN 6 | NOT USED 14 | L 22 | O 30 | 6 38 | NOT USED 46 | NOT USED 54 | NOT USED 62 |
| WHT-VIO 2J3-3 | SLAM TILT 7 | RIGHT 50-PT 15 | L 23 | L 31 | 7 39 | NOT USED 47 | NOT USED 55 | NOT USED 63 |
| WHT-GRY 2J3-1 | HIGH-SCORE RESET 8 | UPPER-RIGHT 50-PT 16 | SPINNER 24 | PLAYFIELD TILT 32 | 8 40 | NOT USED 48 | NOT USED 56 | NOT USED 64 |

Cells 4 and 6 print LEFT COIN and RIGHT COIN. The L-2 ROM's own audits count switch 6 as the left chute (Bookkeeping function 01) and switch 4 as the right chute (function 03); see the coin-audit run.
