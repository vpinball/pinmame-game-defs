# Retained table: runtime bindings

Source: `extracted/script.vbs` of `Amazing Spider-Man (Gottlieb 1980) Sound MOD v1.1.vpx`, SHA-256 `12d853ec7471f194d12ecbcad1d11419a3c2620b96925cf11289898b9927babb`. Line numbers
count CR, LF and CRLF each as one line end. Transcribed from the code, 2027-01-01. This records what the table does.

`cGameName = "spiderm7"` (10), `LoadVPM "01000100", "sys80.vbs", 2.31` (18), UseSolenoids on, UseLamps and UseGI off (20-22), tilt switch 57 (70).

## Solenoids (complete region, lines 324-332)

| Public address | Callback | What it does |
| --- | --- | --- |
| 1 | SolSaucerMid | kicks sw12 at 165 degrees and clears switch 12 (370) |
| 2 | SolSaucerOuter | kicks Sw2 at 180 and sw22 at 160 degrees and clears switches 2 and 22 (374, 375) |
| 5 | dtLDrop.SolDropUp | raises the left bank |
| 6 | dtRDrop.SolDropUp | raises the right bank |
| 8 | SolKnocker | sound |
| 9 | SolTrough | bsTrough.ExitSol_On (362) |
| sLLFlipper | SolLFlipper | LeftFlipper and LeftFlipper1 (339, 340) |
| sLRFlipper | SolRFlipper | RightFlipper and RightFlipper1 (352, 353) |

Angles and forces are the table's own tuning.

## Balls and targets

- `bsTrough.InitSw 0, 67, 0, ...` with one ball (77-80): a one-ball outhole on switch 67, kicked out at BallRelease in the shooter lane. `Drain_Hit` adds the ball (256).
- `dtLDrop.InitDrop Array(sw1,sw11,sw21),Array(1,11,21)` (84); hit handlers at 448, 461, 475.
- `dtRDrop.InitDrop Array(sw0,sw10,sw20,sw30,sw40),Array(0,10,20,30,40)` (88); hit handlers at 381, 394, 409, 422, 435.

## Direct switch handlers (complete, lines 477-760)

| Address | Bound object(s) | Assertion |
| --- | --- | --- |
| 2, 12, 22 | Sw2, sw12, sw22 (611, 628, 647) | on at Hit, cleared by the solenoid |
| 31 | sw31, sw31a (477, 491) | PulseSw |
| 32 | sw32a, sw32b, sw32c, sw32d (504-507) | PulseSw |
| 41 | sw41, sw41a (509, 522) | PulseSw |
| 42 | sw42a to sw42f (537-542), RightSlingShot, LeftSlingShot (735, 760) | PulseSw |
| 50 | sw50 (544) | PulseSw |
| 51 | sw51, sw51a (556, 567) | PulseSw |
| 60 | sw60, at every Spin (606) | PulseSw |
| 61 | sw61, sw61a (579, 591) | PulseSw |
| 70, 71 | sw70, sw71 (602, 603) | PulseSw |
| 72 | Bumper1, Bumper2 (702, 715) | PulseSw |

## Lamps (complete region, lines 1143-1200)

`NFadeL n, l<n>` for every n from 1 to 51, one light of the same number each. More than one light: 25 on l25, l25b and l25c; 45 on l45 and l45b; 46 on l46 and l46b; 47 on l47z and l47zb; 49 on l49 and l49b;
50 on l50 and l50b. Lights l1, l2, l4 to l11 and l48 stand on the apron. Lamp 48 therefore has a light in the table though the machine has none.

## General illumination

`GILights 1` at `Trigger1_hit` (303-305) turns on the collection GI for good; no output is asked.

## Option dialog (complete, lines 1062-1079)

Maximum credits S15 and S16 (8, 10, 15, 25), S14 chutes separate or same, S22 special replay or extra ball, S21 game mode replay or extra ball, S13 third chute adds 9, S29 tilt penalty game over or ball in play,
S25 sound when scoring, S26 replay button tune, S27 coin switch tune, S23 and S24 high game to date (not displayed; displayed; two replays; three replays), S17 3 or 5 balls, S19 one replay per game,
S20 novelty 50K for special and extra ball, S28 credits displayed, S18 match feature, S30 attract features. Sound board: S1 tone mode, S2 attract tune every 6 minutes.
All of these agree with the manual.
