# Operation, bookkeeping, self test and option switches

The Amazing Spider-Man instruction manual, D. Gottlieb & Co., 1980, as 36 page images on Scribd (document 442605106). The digests of all
images are in the retained `pages.manifest.json`, SHA-256 `0b07a1577423d02f5051f1c921271f3fabde7040c871ac6311d4043f904d34d7`. Transcribed 2027-01-01.
Page images 03 to 07, printed pages 1 to 5. The running text is given in short, tables in full.

## Game operation (printed pages 1 to 3)

- At power-up a relay pulses after a five-second delay.
- After the outhole kicks the ball the score display of the player who is up flashes until he scores.
- One extra ball per ball in play.
- Additional players can be added while the first ball is in play.
- Tilt: a plumb-bob tilt on the left side of the cabinet near the front door, and a tilt switch under the playfield with one free-floating
  weighted blade.
- Slam: normally closed switches on the front door and at the ball roll. When one opens, the game is over for all players and the
  switch matrix is inactive for three seconds.

## Coin and credit switches

S1 to S4 set the left coin chute, S5 to S8 the right one, S9 to S12 the center one. For games made for Germany S5 to S8 set the center and S9 to S12 the
right chute. The four columns are the switches of a chute in order.

| 1 | 2 | 3 | 4 | Coins/credits |
| --- | --- | --- | --- | --- |
| OFF | OFF | OFF | OFF | 1/1 [print damaged] |
| OFF | OFF | OFF | ON | 1/2 |
| OFF | OFF | ON | OFF | 1/3 |
| OFF | OFF | ON | ON | 1/4 |
| OFF | ON | OFF | OFF | 1/5 |
| OFF | ON | OFF | ON | 1/6 |
| OFF | ON | ON | OFF | 1/7 |
| OFF | ON | ON | ON | 1/8 |
| ON | OFF | OFF | OFF | 1/9 |
| ON | OFF | OFF | ON | 2/1* |
| ON | OFF | ON | OFF | 2/2* |
| ON | OFF | ON | ON | 2/3* |
| ON | ON | OFF | OFF | 2/4* |
| ON | ON | OFF | ON | 2/5* |
| ON | ON | ON | OFF | 1/1 and 2/3 |
| ON | ON | ON | ON | 3/1* |

*No credits until the last coin.

## Game option switches

| Switch | ON | OFF |
| --- | --- | --- |
| S13 | nine credits added to the center chute | no effect |
| S14 | left and right chute the same | separate |
| S15, S16 | maximum credits: OFF OFF 8, OFF ON 10, ON OFF 15, ON ON 25 | [blank] |
| S17 | 3 balls | 5 balls |
| S18 | match feature | no match |
| S19 | one replay per player per game | no limit |
| S20 | novelty: SPECIAL and EXTRA BALL award 50,000 points, special with five knocks; high score, high game and match awards disabled; overrides S21 | normal |
| S21 | extra ball mode; high game and match awards disabled | replay mode |
| S22 | special awards an extra ball | special awards a replay |
| S23, S24 | high game to date: OFF OFF not displayed, no award; OFF ON displayed, no award; ON OFF two replays; ON ON three replays | [blank] |
| S25 | sound when scoring | none |
| S26 | replay button tune | none |
| S27 | coin switch tune | none |
| S28 | credits displayed | not displayed |
| S29 | tilt ends the ball in play only | tilt ends the game |
| S30 | attract features | none |
| S31, S32 | not used | [blank] |

Sound board: S1 OFF sounds, ON tones. S2 OFF no attract mode tune, ON a tune every six minutes. S3 is a test button, which plays a short tune if
S1 and S2 stand opposite.

## Bookkeeping and self test (printed pages 4 and 5)

The play/test button steps through these. The replay button resets a step. Without a press the machine leaves them after 60 seconds.

| Step | Shows |
| --- | --- |
| 00 | none |
| 01 | coins, left chute |
| 02 | coins, right chute |
| 03 | coins, center chute |
| 04 | total plays |
| 05 | replays |
| 06 | game percentage |
| 07 | extra balls |
| 08 | tilts |
| 09 | slams |
| 10 | times the high game to date was incremented |
| 11 to 13 | first to third high score level, advanced by 10,000 |
| 14 | high game to date |
| 15 | average game time, minutes at player 1, seconds at player 2 |
| 16 | lamp test, entered with the replay button in step 00: relays and coin lockout pulsed, then the lamps in sequence |
| 17 | solenoid test |
| 18 | switch test: shows the number of a closed switch, 99 when none is closed |
| 19 | display test |
| 20 | memory test |

## Solenoid assignment (printed page 5)

| Number | Solenoid |
| --- | --- |
| 1 | #2 hole kicker |
| 2 | #1 & #3 hole kickers |
| 3 | left coin chute counter* |
| 4 | right coin chute counter* |
| 5 | left target bank reset |
| 6 | right target bank reset |
| 7 | center coin chute counter* |
| 8 | knocker |
| 9 | outhole |

*Optional, not pulsed in the test. In games for Germany 4 is the center and 7 the right chute counter. Counters are wired by the operator to
solder lugs; the wire RED-BLACK-BLACK (200) supplies +12 VDC.
