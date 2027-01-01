# Baby Pac-Man option switches and adjustments

Source: manual PDF pages 7 and 9 to 12 (printed 3 and 5 to 8). The switches S1 to S32 are on the MPU module A4.

## Credits per coin (page 5)

Left coin chute: S5 S4 S3 S2 S1. Right coin chute: S13 S12 S11 S10 S9. 1 is ON, 0 is OFF.

| 5 4 3 2 1 / 13 12 11 10 9 | credits / coins |
| --- | --- |
| 00000 | 1/1 |
| 00001 | 2/1 |
| 00010 | 3/1 |
| 00011 | 4/1 |
| 00100 | 5/1 |
| 00101 | 6/1 |
| 00110 | 7/1 |
| 00111 | 8/1 |
| 01000 | 9/1 |
| 01001 | 12/1 |
| 01010 | 14/1 |
| 01011 | 1/2* |
| 01100 | 2/2* |
| 01101 | 3/2* |
| 01110 | 4/2* |
| 01111 | 5/2* |
| 10000 | 6/2* |
| 10001 | 7/2* |
| 10010 | 8/2* |
| 10011 | 9/2* |
| 10100 | 12/2* |
| 10101 | 14/2* |
| 10110 | 1/1st coin, 2/2nd coin (3/2) |
| 10111 | 0/1st*, 1/2nd, 1/3rd, 1/4th (3/4) |
| 11000 | 0/1st*, 1/2nd, 0/3rd**, 2/4th (3/4) |
| 11001 | 1/1st, 1/2nd, 1/3rd, 2/4th (5/4) |
| 11010 | 1/1st, 2/2nd, 1/3rd, 3/4th (7/4) |
| 11011 | 1/1st, 2/2nd, 2/3rd, 2/4th (7/4) |
| 11100 | 0***, 0***, 1/3rd (1/3) |
| 11101 | 0**, 0**, 0**, 1/4th (1/4) |
| 11110 | 0****, 0****, 0****, 0****, 1/5th (1/5) |
| 11111 | 0***, 0***, 1/3rd, 0****, 1/5th (2/5) |

Footnotes: * none until the 2nd coin, ** none until the 4th coin, *** none until the 3rd coin, **** none until the 5th coin is dropped.

PinMAME's names for the two groups are the other way round. In the run `baby-pac-man-coin-options`, with S1 and S10 on, a coin at the left contact 10 gave 2 credits and one at the right contact 9 gave 3. So S1 to S5 belong to the left chute, as printed.

## Features (pages 6, 7 and 4)

| switch | ON | OFF | recommended |
| --- | --- | --- | --- |
| S6 | Any center arrows on will come on for next Pac-Man. | Any lites on will not come on for next Pac-Man. | OFF |
| S7 | At start of game cherry will show on maze. | No cherry at start of maze. | ON |
| S8 | At start of game tunnel gates will be open. | Gates not open at start of maze. | ON |
| S14 | After 3 ball ejects and no score ball is still in play. | After 3 ball ejects and no score the maze will lite. | ON |
| S15 | Any energizers on will come on for next Pac-Man. | Any energizers on will not come on for next Pac-Man. | ON |
| S16 | Playfield will operate only. For trouble shooting only. | Playfield will operate with video. | OFF |
| S22 | S23 chooses 4 or 5 mazes per special. | Completing 3 mazes awards 1 special. | ON |
| S23 | With S22 on: completing 5 mazes awards 1 special. | With S22 on: completing 4 mazes awards 1 special. | OFF |
| S24 | Any arrows on will stay on for next ball in outhole. | Any arrows on will go out for next ball in outhole. | OFF |
| S27 | Credits displayed. | Credits not displayed. |  |
| S30 | Free play. |  |  |
| S31, S32 | see below | see below | both OFF |

| Pac-Men per game | S32 | S31 |
| --- | --- | --- |
| 5 | OFF | ON |
| 4 | ON | OFF |
| 3 | OFF | OFF |
| 2 | ON | ON |

"The maximum credits accepted by the machine is 9."

These pages print no function for S17 to S21, S25, S26, S28 and S29.

## Modes set with the self-test button (page 6)

| specials mode | award |
| --- | --- |
| 03 | replay |
| 02 | play again |
| 01 | novelty (points) |
| 00 | no award |

| high score mode | award |
| --- | --- |
| 00 | no award |
| 01 | scores 50,000 |
| 02 | lites play again |
| 03 | lites play again |

## Test and bookkeeping pages (page 3)

"The operator will find a test button mounted on the coin door next to the volume control." Each press goes one page on: communications, lamps test, solenoid test, sound test, switch test, high scores (player 2 start moves the arrow), coin credits, total plays, high score beats, left coin chute coins, right coin chute coins, game minutes, total specials, service credits, high score mode, special mode, slam test. "Pressing 17 times exits test mode".

"The right coin chute switch clears displayed bookkeeping function to 0." Holding the player 1 start button increases a value; with the test button pressed meanwhile it decreases.
