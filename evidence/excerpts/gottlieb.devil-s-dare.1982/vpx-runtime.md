# Devil's Dare: retained table script

Source: `script.vbs` embedded in the retained table, 689 lines. Static reading; the table was not run.

- `cGameName="dvlsdre"`, `UseSolenoids=1`, `UseLamps=1`, `UseGI=0`, `LoadVPM "01560000","SYS80.VBS",3.2` (lines 9 and 11); `HandleMechanics=0` (102). `Controller.SolMask(0)` holds all solenoids off for the first two seconds (111-112).
- Solenoid callbacks (28-39): 1 `DTT.SolDropUp`, 2 `bsKicker.SolOut`, 3 `bsHole.SolOut`, 4 `SolBallSaver`, 5 `DTL.SolDropUp`, 6 `DTR.SolDropUp`, 8 knocker, 9 `bsTrough.SolIn`, 10 `Sol10`; `sLRFlipper` drives RightFlipper and RightFlipper1 together, `sLLFlipper` drives LeftFlipper. No callback for 7.
- Tilt switch 57 (120).
- Trough: `bsTrough.InitSw 55,50,99,51`, three balls (124-128). 99 is a filler for the unswitched middle position. Lamp 12 calls `bsTrough.ExitSol_On` in `LampTimer_Timer`.
- Captures: `bsKicker.InitSaucer Kicker,5`, `bsHole.InitSaucer Hole,6` (130-136).
- Drop banks (138-148): DTT 4, 14, 24; DTL 0, 10, 20, 30, 40; DTR 1, 11, 21, 31, 41.
- Pulsed switches (177-241): bumpers 34; targets 2, 12, 22, 32, 3, 13, 23, 33, 45, 46 and 25 twice; rollunder 16; spinners 26 and 15; walls sw52a, sw52b, sw52c on 52; walls sw35a, sw35b on 35. LeftSlingShot and RightSlingShot also pulse 52 (465, 483).
- Held rollovers (216-227): 36, 54, 53, 42, 43, 44.
- Lamps: `lights(n)` binds lamp objects 3 to 47 by number, 16 to l16a, l16b, l16c, 40 to Lamp40a, Lamp40b, and 12 to L12. The backglass lines are commented out; their comments guess 9 as multi-mode, 10 as high score, 11 as game over and 13 as multi-bonus.
- Ball saver: solenoid 4 sets `BallSaverActive`, which lights BallSaveA, BallSaveB and xLBallSaver; switch 51 clears it. `BallSaveKicker` is pulled back at start (151) and no line ever fires it, so the table shows the saver but never kicks.
- DIP menu (423-446): 26 match, 15/16 maximum credits, 14 coin chutes, 22 playfield special, 30 third chute, 23/24 high score, 25 balls per game, 27 replay limit, 28 novelty, 29 game mode; sound board 3/4 attract sound, 5 background sound, 6 speech.
