# Vector displays

Sources: manual PDF page 45, W-1255-4 revision b, PANEL FEATURE DISPLAY; page 25 (printed 20), parts list; page 8 (printed 4), rules; the picture lit-display of [the register](photo-register.md).

Page 25 lists four display drivers AS-2518-58, seven digits wide, and two AS-2518-21, six digits wide. Four show the players' scores and one the credits and the ball in play, all behind the back glass. The sixth, 6A1, is the panel feature display in the middle of the playfield.

## PANEL FEATURE DISPLAY 6A1, plug J1 (page 45)

| J1 pin | wire | to |
| --- | --- | --- |
| 1 | 10 | A3J3-8 |
| 2 |  | N/U |
| 3 |  | N/U |
| 4 | 80 | A4J1-1 |
| 5 | 20 | A4J1-2 |
| 6 | 30 | A4J1-3 |
| 7 | 40 | A4J1-4 |
| 8 | 50 | A4J1-5 |
| 9 | 58 | A4J1-6 |
| 10 | 70 | A4J1-10 |
| 11 |  | N/U |
| 12 |  | N/U |
| 13 | 60 | A3J3-20 |
| 14 |  | KEY |
| 15 | 36 | A4J4-8 |
| 16 | 54 | A4J1-28 |
| 17 | 38 | A4J1-27 |
| 18 | 25 | A4J1-26 |
| 19 | 51 | A4J1-25 |
| 20 | 45 | A3J3-17 |

The glass shows six digits through two windows of the playfield. Lamp 26, VECTOR SCAN SPEED YOUR FLIP, stands in front of the left three digits and lamp 42, VECTOR SCAN TO DATE FASTEST FLIP, in front of the right three. Lamp 58 is BONUS SCORE. PinMAME gives the two halves as two areas of three digits, from segment 42 and from segment 45 ([driver source](driver-source.md)).
