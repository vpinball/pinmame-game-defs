# Laser Cue — Bookkeeping and Game-Adjustment Tables

Instruction manual `16-520-103`, PDF page 4 / printed `-4-` (Bookkeeping Table), PDF pages 6-7 / printed `-6-` and `-7-` (Game-Adjustment Table and notes). The Pricing Table on printed `-7-` is not transcribed.

## Bookkeeping Table (Test 04)

| FUNCTION | PLAYER-1 DISPLAY | PLAYER-2 DISPLAY |
| --- | --- | --- |
| 00 | Game Identification (2520 1) | -- |
| 01 | Coins, Left chute (closet to coin door hinge) [printed `closet`] | -- |
| 02 | Coin, center chute | -- |
| 03 | Coin, right chute | -- |
| 04 | Total Paid Credits | -- |
| 05 | Special Credits | -- |
| 06 | Replay Score Credits | -- |
| 07 | Match Credits | -- |
| 08 | Total Credits | Free Credits |
| 09 | Total Extra Balls | -- |
| 10 | Ball Time in Minutes | -- |
| 11 | Total Balls Played | -- |
| 12 | Current High-Score-To-Date | -- |
| 13 | Backup High-Score-To-Date | High-Score-To-Date Credits Awarded |
| 14 | Replay-Level 1 Score | Times exceeded |
| 15 | Replay-Level 2 Score | Times exceeded |
| 16 | Replay-Level 3 Score | Times exceeded |
| 17 | Replay-Level 4 Score | Times exceeded |

## Game-Adjustment Table

| FUNCTION | DESCRIPTION | FACTORY SETTING (note 1) |
| --- | --- | --- |
| 13 | BACKUP HIGH-SCORE-TO-DATE (HSTD CREDITS AWARDED-FUNCTION #40) | 2,500,000 |
| 14 | FIRST REPLAY-SCORE (AWARDS 1 CREDIT) | 800,000 |
| 15 | SECOND REPLAY-SCORE (NONE) | 00 |
| 16 | THIRD REPLAY-SCORE (NONE) | 00 |
| 17 | FOURTH REPLAY-SCORE (NONE) | 00 |
| 18 | MAXIMUM CREDITS | 30 |
| 19 | STANDARD AND CUSTOM PRICING-CONTROL (STANDARD) | 01/02 |
| 20 | LEFT COIN-SLOT MULTIPLIER | 01/09 |
| 21 | CENTER COIN-SLOT MULTIPLIER | 04/45 |
| 22 | RIGHT COIN-SLOT MULTIPLIER | 01/18 |
| 23 | COIN UNITS REQUIRED FOR CREDIT | 01/05 |
| 24 | COIN-UNITS BONUS-POINT | 00/45 |
| 25 | MINIMUM COIN-UNITS | 00 |
| 26 | MATCH : (MATCH ON = 00), MATCH OFF = 01) | 00 |
| 27 | SPECIAL : (AWARDS CREDIT = 00), AWARDS EXTRA BALL = 01, AWARDS POINTS = 02 | 00 |
| 28 | REPLAY : (AWARDS CREDIT = 00), AWARDS EXTRA BALL = 01 | 00 |
| 29 | MAXIMUM PLUMB-TILTS (INCLUDING WARNINGS) | 03 |
| 30 | NUMBER OF BALLS (INCLUDING BONUS BALL) | 03 |
| 31 | GAME-ADJUST #1: 01-08 RESETS TO X2-X3-X4-X5-X7-X10-X15-X20 on next ball. | 04 |
| 32 | GAME ADJUST #2: 00 DISABLES SPECIAL AWARDS; 01 AWARDS SPECIAL ON X10 ONLY; 02 ON X15 ONLY; 03 ON X20 ONLY; 10 DISABLES SPECIAL, ENABLES DOUBLE BALL; 11 AWARDS SPECIAL ON X10 - ALSO DOUBLE BALL ON 1ST RACK ONLY; 12 ON X15 - ALSO DOUBLE BALL ON 1ST RACK ONLY; 13 ON X20 - ALSO DOUBLE BALL ON 1ST RACK ONLY | 11 |
| 33 | GAME-ADJUST #3 FOR EXTRA-BALL TIME (25 SEC.): 00-25 ADDS TO MINIMUM 15 SECONDS WHICH ALLOWS 15 - 40 SEC. EXTRA-BALL TIME | 10 |
| 34 | GAME-ADJUST #4 FOR RESETTING BACK DROP-TARGETS: 00 RESET BACK UP TO #1, #9 BALL-TARGET; 01 RESET BACK UP TO #2, #10 BALL-TARGET; 02 RESET BACK UP TO #3, #11 BALL-TARGET | 02 |
| 35 | GAME-ADJUST #5 MEMORY ON SPECIAL OR EXTRA-BALL LAMPS: 00 NO MEMORY ON EITHER; 01 MEMORY ON EXTRA-BALL LAMP ONLY; 10 MEMORY ON SPECIAL LAMPS ONLY; 11 MEMORY ON BOTH SPECIAL & EXTRA-BALL | 01 |
| 36 | GAME-ADJUST #6 BACKGROUND SOUND: 01 YES; 00 NO | 01 |
| 37 | GAME ADJUST #7: 2ND BACKUP HIGH-SCORE-TO-DATE (2,100,000) | 21 |
| 38 | GAME-ADJUST #8: 3RD BACKUP HIGH-SCORE-TO-DATE (1,700,000) | 17 |
| 39 | GAME-ADJUST #9: 4TH BACKUP HIGH-SCORE-TO-DATE (1,300,000) | 13 |
| 40 | HIGH-SCORE-TO-DATE-CREDITS (HS CREDITS) | 04 |
| 41 | MAXIMUM EXTRA-BALLS AT ANY TIME | 07 |
| 42-49 | NOT USED | |
| 50 | SPECIAL FUNCTION: 15 AUTO-CYCLE MODE; 35 ZERO BOOKKEEPING TOTALS; 45 RESTORE FACTORY SETTINGS & ZERO BOOKKEEPING TOTALS | |

NOTES

1. The second factory-setting value is with jumper W25 on the CPU Board removed.
2. Functions 13 through 17 and 37 through 39 may be set to any multiple of 100,000 points. Setting function 40 to zero with function 13 set to any score but zero permits the High-Score-To-Date feature to operate but no credits are awarded.
3. Setting functions 14 through 17 (replay scores) to zero disables the replay-score point.
