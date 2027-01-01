# Teenage Mutant Ninja Turtles (Data East 1991): bindings of the retained table

Source: `script.vbs` (SHA-256 `4118228c626ed66b1ed4218e56aecc70f320e94bc6282cfffd13da55fac7d09d`) of `Teenage Mutant Ninja Turtles - Gedankekojote97.vpx`, version 1.2.2. Read from the file. `cGameName = "tmnt_104"`, `HandleMech = False`.

## Solenoid callbacks, lines 241-275 and 622-623

| Output | Callback |
| --- | --- |
| 1 | kisort: the drain kicks its ball into the trough |
| 2 | KickBallToLane |
| 4 | SolAutofire: AutoPlunger |
| 5, 6 | SetLamp 105 and 106, with no lamp behind them |
| 7 | SewerUpKick: sw41 kicks the ball up and 41 opens |
| 8 | knocker sound |
| 9 | SetLamp 109 |
| 11 | SolGi: on switches the general illumination off |
| 12, 13, 14 | SetLamp 112, 113, 114 |
| 16 | SewerOpen: the cover turns up |
| 22 | SolPizzaSpin: the disc turns |
| 25 to 32 | SetLamp 125 to 132 |
| 46, 48 | right and left flipper |

17 to 21 are commented out: bumpers and slingshots kick by themselves in the table.

## Switches, lines 331 and 2764-3505

| Switch | Object |
| --- | --- |
| 1 | vpmNudge.TiltSwitch |
| 10 | Drain |
| 11, 12, 13 | Kicker3, Kicker2, Kicker1 |
| 14, 17, 18, 19, 20, 50 | triggers, 1 while the ball is on them |
| 21, 22 | LeftSlingShot and RightSlingShot, pulsed; the right one pulses 21 as well |
| 25 to 30, 33 to 38 | targets, pulsed; a wall between two neighbours pulses both |
| 32, 40 | sw32 and sw40, the two ramp exits |
| 41 | kicker sw41 in the manhole; Kicker4, the hole at the rear, sets no switch |
| 46 | Bumper2 |
| 47 | Bumper1 |
| 48 | Bumper3 |
| 49, 55 | targets, pulsed |
| 56 | spinner, pulsed |

## Lamps, lines 3745-3940

The lights L1 to L30, L33 to L38, L41, L42, L49, L50, L52 and L55 to L61 have the number of their lamp. 31, 32, 39 and 40 are two-state objects of the sign, 43 to 48 flashers of the speaker panel. 51 has no line.

Flash lamps: f9a and f9b 109, f12a and f12b 112, f13a and f13b 113, the f14 lights 114, f25 to f28 125 to 128, FlashLight5 129, FlashLight6 130, f131 131, f132a to f132d 132. f27c, at the SPECIAL insert, hangs on 127 although the manual has drive 7B there.
