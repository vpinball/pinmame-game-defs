# Jungle Lord — Script Bindings

## Retained v1.05 table, embedded `script.vbs` (579 lines)

- 35: `cGameName` is `jngld_l2`. 64: `vpmNudge.TiltSwitch = 1`.
- 69-78, trough: `.InitSw 42, 9, 10, 0, 0, 0, 0, 0`; `.InitKick BallRelease, 90, 7`; `.Balls = 2`.
- 84-97, magnets: `LMAG` on `Trigger50` with `.Solenoid = 21`; `RMAG` on `Trigger49` with `.Solenoid = 22`.
- 102-103, flippers: `SolCallback(sLRFlipper)` turns `RightFlipper` and `RightFlipper2`, `SolCallback(sLLFlipper)` turns `LeftFlipper` and `LeftFlipper2`.
- Magna-Save keys: left writes switch 50, right writes switch 49.
- 292-314, drop targets: `sw29, sw30, sw31` are 29, 30, 31; `sw25, sw26, sw27` are 25, 26, 27; `sw33` to `sw37` are 33 to 37. A dropped target closes its switch and a raised one opens it (322-347).
- Standups `sw17`, `sw18`, `sw19`; rollovers `sw13` to `sw16`, `sw20` to `sw24`, `sw32`, `sw43`, `sw44`: each writes the switch in its name.
- Kickers: `LowerKicker.InitSaucer Kicker1,39,306,11`; `UpperKicker.InitSaucer Kicker2,38,270,2`; `Kicker3.CreateSizedBall (16)` holds the captive mini-ball.
- 427-431, `UpperEnter_Hit`: destroys the ball in `UpperEnter`, creates one in `UpperExit` and kicks it out. No switch is involved.
- 439-453, `SolCallback`: 1 `bsTrough.SolIn`; 2 `bsTrough.SolOut`; 4 `dtLLreset` (29-31); 5 `dtLR.soldropup` (25-27); 6 `Buzz` sound; 7 `LowerKicker.SolOut`; 8 `UpperKicker.SolOut`; 9 to 13 `dtsw33` to `dtsw37`, each raising one target; 14 `dtUPreset`, dropping all five; 15 `Bell` sound; 20 `MiniKicker`.
- Solenoid 3 has no callback. The table dims its lights from the saucer hits instead.

## Pinned corpus script v2.01 (4586 lines), a rework of the same table

- 233: `cGameName="jngld_l2"`. 347: `vpmNudge.TiltSwitch = 1`.
- 243-262, `SolCallback`: 1 `SolOuthole` ("Drain", kicks `Drain`); 2 `SolBallRelease` ("Ball Ramp Thrower", kicks `BallRelease`); 3 `SolGI` ("Special relay - essentially playfield and backglass GI"); 4 `DTLeftReset`; 5 `DTRightReset`; 6 `Buzzer`; 7 `LowerKicker`; 8 `UpperKicker`; 9 to 13 `DTLeft1` to `DTLeft5`; 14 `DTUpRelease`; 15 `Bell`; 20 `MiniKicker`. 16 to 19, 21, 22 and 25 are listed as comments: lockout, the three slingshots, the two magnet relays, and game on.
- 357-360, start: 42 = 0, 9 = 1, 10 = 1, 43 = 0. `BallRelease` holds the ball on switch 9 and `Slot` the one on 10; when `BallRelease` is empty the ball in `Slot` rolls on to it.
- Slingshots pulse 28 (right), 40 (upper right) and 12 (left).
- 1073, `SolGI(enabled)`: enabled turns the illumination **off**, disabled turns it on.
- `MiniKicker` picks a kick at random; its comment gives the odds as 1: 30%, 2: 30%, 3: 20%, 4: 20%, "This seems to match the real table."
- 3854-3875, lamps: 24 drives `Light24` and `Light24a`; 32, 38, 47 and 48 one light each; 28 `Light28bulb`, "MiniPF Special". 45 drives `Light45` and `Light45a`.

Neither script writes switch 45, 46 or 47.
