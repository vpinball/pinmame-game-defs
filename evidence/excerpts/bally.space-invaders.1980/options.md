# Space Invaders option switches

Source: the English manual with schematics on yellow pages, PDF pages 9 to 12 (printed 4A to 7) and 17 (printed 12). The thirty-two switches are on the MPU module A4 in the back box, in packages S1-8, S9-16, S17-24 and S25-32.

## Credits/Coin, chute 2 (PDF page 10)

| S20 | S19 | S18 | S17 | Credits/Coin |
| --- | --- | --- | --- | --- |
| OFF | OFF | OFF | OFF | Same as Coin Chute #1 Settings |
| OFF | OFF | OFF | ON | 1/1 Coin |
| OFF | OFF | ON | OFF | 2/1 Coin |
| OFF | OFF | ON | ON | 3/1 Coin |
| OFF | ON | OFF | OFF | 4/1 Coin |
| OFF | ON | OFF | ON | 5/1 Coin |
| OFF | ON | ON | OFF | 6/1 Coin |
| OFF | ON | ON | ON | 7/1 Coin |
| ON | OFF | OFF | OFF | 8/1 Coin |
| ON | OFF | OFF | ON | 9/1 Coin |
| ON | OFF | ON | OFF | 10/1 Coin |
| ON | OFF | ON | ON | 11/1 Coin |
| ON | ON | OFF | OFF | 12/1 Coin |
| ON | ON | OFF | ON | 13/1 Coin |
| ON | ON | ON | OFF | 14/1 Coin |
| ON | ON | ON | ON | 15/1 Coin |

## CREDITS/COIN ADJUSTMENTS, COIN CHUTE #1 (HINGE SIDE) OR #3 (PDF page 10)

| 5 / 13 | 4 / 12 | 3 / 11 | 2 / 10 | 1 / 9 | CREDITS/COIN |
| --- | --- | --- | --- | --- | --- |
| OFF | OFF | OFF | OFF | OFF | 3/2 COINS** |
| OFF | OFF | OFF | OFF | ON | 3/2 COINS** |
| OFF | OFF | OFF | ON | OFF | 1/COIN |
| OFF | OFF | OFF | ON | ON | 1/2 COINS* |
| OFF | OFF | ON | OFF | OFF | 2/COIN |
| OFF | OFF | ON | OFF | ON | 2/2 COINS* |
| OFF | OFF | ON | ON | OFF | 3/COIN |
| OFF | OFF | ON | ON | ON | 3/2 COINS* |
| OFF | ON | OFF | OFF | OFF | 4/COIN |
| OFF | ON | OFF | OFF | ON | 4/2 COINS* |
| OFF | ON | OFF | ON | OFF | 5/COIN |
| OFF | ON | OFF | ON | ON | 5/2 COINS* |
| OFF | ON | ON | OFF | OFF | 6/COIN |
| OFF | ON | ON | OFF | ON | 6/2 COINS* |
| OFF | ON | ON | ON | OFF | 7/COIN |
| OFF | ON | ON | ON | ON | 7/2 COINS* |
| ON | OFF | OFF | OFF | OFF | 8/COIN |
| ON | OFF | OFF | OFF | ON | 8/2 COINS* |
| ON | OFF | OFF | ON | OFF | 9/COIN |
| ON | OFF | OFF | ON | ON | 9/2 COINS* |
| ON | OFF | ON | OFF | OFF | 10/COIN |
| ON | OFF | ON | OFF | ON | 10/2 COINS* |
| ON | OFF | ON | ON | OFF | 11/COIN |
| ON | OFF | ON | ON | ON | 11/2 COINS* |
| ON | ON | OFF | OFF | OFF | 12/COIN |
| ON | ON | OFF | OFF | ON | 12/2 COINS* |
| ON | ON | OFF | ON | OFF | 13/COIN |
| ON | ON | OFF | ON | ON | 13/2 COINS* |
| ON | ON | ON | OFF | OFF | 14/COIN |
| ON | ON | ON | OFF | ON | 14/2 COINS* |
| ON | ON | ON | ON | OFF | 3/4 COINS*** |
| ON | ON | ON | ON | ON | 3/4 COINS*** |

> *No Credits until second coin is dropped.
> **One Credit for first coin. Two Credits for second coin provided that no scoring occured between 1st and 2nd coin drops. If scoring occured, second coin gives one credit.
> ***No Credit for first coin. One Credit for second coin. No Credit for 3rd coin and 2 Credits for 4th coin, provided that no scoring occured between 2nd and 4th coin. If scoring occured, 4th coin gives one credit.

## PDF page 11

| heading | setting | result |
| --- | --- | --- |
| MAXIMUM CREDITS | 26 OFF, 25 OFF | 10 |
|  | 26 OFF, 25 ON | 15 |
|  | 26 ON, 25 OFF | 25 |
|  | 26 ON, 25 ON | 40 |
| BALLS PER GAME | SWITCH 31 ON | 5 |
|  | SWITCH 31 OFF | 3 |
| MATCH FEATURE | SWITCH 28 ON | ON |
|  | SWITCH 28 OFF | OFF |
| CREDIT DISPLAY, CREDITS DISPLAYED | SWITCH 27 ON | YES |
|  | SWITCH 27 OFF | NO |
| HIGH SCORE FEATURE, AWARD | 7 ON, 6 ON | REPLAY |
|  | 7 ON, 6 OFF | EXTRA BALL |
|  | 7 OFF, 6 ON | NO AWARD |
| HIGH SCORE TO DATE OR OVER 1,000,000 SCORE FEATURE | 22 OFF, 21 OFF | No Award |
|  | 22 OFF, 21 ON | One Credit |
|  | 22 ON, 21 OFF | Two Credits |
|  | 22 ON, 21 ON (underlined, recommended) | Three Credits |

## PDF page 9, J. SPECIAL REPLAY/X-BALL/NOVELTY MODES

|  | 6 ON, 7 ON | 6 OFF, 7 ON | 6 ON, 7 OFF |
| --- | --- | --- | --- |
| [mode] | REPLAY | X-BALL | NOVELTY |
| Outlane special | REPLAY | X-BALL* | 50,000 |
| Drop target special | REPLAY | X-BALL* | 50,000 |
| 5 Invader special | REPLAY | X-BALL* | 50,000 |
| Left or right hoop special | REPLAY | X-BALL* | 50,000 |
| Left or right extra ball lane | X-BALL | X-BALL** | 25,000 |
| Scoring thresholds | REPLAY | X-BALL** | NO AWARD |

> *50,000 if Same Player Shoot Again is lit.
> **25,000 if Same Player Shoot Again is lit.

Both switches off is not listed. In the ROM's runs, made with both off, the lit extra ball lane scored 25,000 and the specials of the hoop, the red invaders and the drop targets gave nothing. The playfield has no outlane special lamp.

## PDF page 12, SOUND OPTION

| setting | printed |
| --- | --- |
| SW. 29, 30 ON | Playfield switches associated noises with background. |
| SW. 29 ON, SW. 30 OFF | Playfield switches associated noises without background. |
| SW. 29, 30 OFF | Most scoring will have a chime effect. |
| SW. 29 OFF, SW. 30 ON | Most all scoring will have a noise effect. |

## PDF page 12, GAME FEATURE OPTIONS

| heading | setting | effect |
| --- | --- | --- |
| Flipper button sound adjustment | SW. 8 ON | Energizing flippers makes a blast noise. |
|  | SW. 8 OFF | Blast noise is OFF. |
| Thumper Bumpers 100 or 1000 score adjustment | Liberal, SW. 14 ON | Thumpers score 1000. |
|  | Conservative, SW. 14 OFF | Thumpers score 100. |
| Background thumping sound adjustment | SW. 15 ON | Thumping sound is ON. |
|  | SW. 15 OFF | Thumping sound is OFF. |
| Small flipper feed lanes lite adjustment | Liberal, SW. 16 ON | Invader lites are tied together. |
|  | Conservative, SW. 16 OFF | Invader lites are separate. |
| Red Invader target lites recall adjustment | Liberal, SW. 23 ON | Target lites out will not come back on. |
|  | Conservative, SW. 23 OFF | Target lites out will come back on. |
| Top Clone Chamber lite adjustment | Liberal, SW. 24 ON | Going thru center lane steps up the Clone Chamber value. |
|  | Conservative, SW. 24 OFF | Going thru center lane does not step up the Chamber value. |
| Left & Right Extra ball arrow lane adjustment | Liberal, SW. 32 ON | Both lites come on. |
|  | Conservative, SW. 32 OFF | 1 lite comes on then alternates. |

Page 8 prints "BLUE INVADER SW. 32 ON: TIED OFF: SEPARATE". Pages 12 and 17 give that function to S16 and the extra ball lanes to S32.

## PDF page 17, RECOMMENDED SETTINGS

| setting | switch | 3 BALL | 5 BALL |
| --- | --- | --- | --- |
| SPECIAL: REPLAY | SW. 6 | ON | ON |
|  | SW. 7 | ON | ON |
| FLIPPER BUTTON BLAST SOUND | SW. 8 | ON | ON |
| THUMPER BUMPER 100 or 1000 SCORE | SW. 14 | OFF | OFF |
| BACKGROUND THUMPING SOUND | SW. 15 | ON | ON |
| SMALL FLIPPER FEED LANES LITE | SW. 16 | OFF | OFF |
| INVADER TARGETS LITE RECALL | SW. 23 | ON | OFF |
| TOP CLONE CHAMBER LITE | SW. 24 | ON | OFF |
| LEFT & RIGHT EXTRA BALL ARROW LANE | SW. 32 | OFF | OFF |

Modes: REPLAY SW. 6, 7 ON, SW. 28 ON, SW. 21, 22 ON; X-BALL (5 ball) SW. 6 OFF, SW. 7 ON, SW. 28 OFF, SW. 21, 22 OFF; NOVELTY SW. 6 ON, 7 OFF, SW. 28 OFF, SW. 21, 22 OFF.
