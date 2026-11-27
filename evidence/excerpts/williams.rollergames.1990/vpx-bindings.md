# Rollergames VPX bindings

Local table `RollerGames (Drop Target Mod) - (Williams 1990) 1.2.vpx`, embedded script extracted with vpxtool git:v0.33.3. Quoted lines are copied from the extracted `script.vbs`; tabs and runs of spaces are collapsed to one space. The table's "Drop Target Mod" name refers to its three W-A-R drop targets; its five SKATE targets are standups.

## ROM and controller

- Line 74: `Const cGameName = "rollr_l2"`
- `LoadVPM "01120100", "S11.VBS", 3.10`; `Const UseSolenoids = 1`, `Const UseLamps = 0`, `Const HandleMech = 0`.

## Solenoid callbacks (lines 49-70, 334-335)

```
SolCallback(1) = "bsTrough.SolIn" ' ball into outhole
SolCallback(2) = "bsTrough.SolOut" ' ball into shooter lane
SolCallback(4) = "bsVuk.SolOut" ' Pit popper
SolCallback(6) = "dtDrop.SolDropUp" ' Drop "W-A-R" targets
SolCallback(7) = "vpmSolSound SoundFX(""Knocker"",DOFKnocker),"
SolCallback(8) = "vpmSolDiverter LockDiverter,true," ' 8 - Lock Diverter
SolCallback(11) = "SolGi" ' 11 - GI circuit
SolCallBack(13) = "bsULock.SolOut" ' UpperKickBack fire
SolCallback(14) = "solKickback" ' Eject balls from lock
SolCallback(20) = "SolAutoPlunge"
'SolCallBack(18) = "vpmSolgate Array(Gate, Gate3),""fx_diverter"","' 18, Ramp Diverter
SolCallBack(18) = "flipdiverters"' 18, Ramp Diverter
SolCallback(9) = "SolFlasher9" 'Flash 9B
SolCallback(26) = "SolFlasher26" 'Flash 3B
SolCallback(27) = "SolFlasher27" 'Flash 4R
SolCallback(28) = "SolFlasher28" 'Flash 5R
SolCallback(29) = "SolFlasher29" 'Flash 6R
SolCallback(30) = "SolFlasher30" 'Flash 7R
SolCallback(31) = "SolFlasher31" 'Flash 8R
SolCallback(sLRFlipper) = "SolRFlipper"
SolCallback(sLLFlipper) = "SolLFlipper"
```

No callback is bound to 3, 5, 10, 12, 15, 16, 17, 19, 21, 22, 25 or 32. `SolFlasher26` through `SolFlasher31` switch the `Flasher3`-`Flasher8` sprites and the `Flasher3a`-`Flasher8a` lights, so the table's flasher numbering runs one ahead of the manual's C-side numbering (26 is 02C, Flash 2). `SolFlasher9` switches `Flasher9` and `Flasher9a`. `Flipdiverters` rotates both `RampDiverter` and `RampDiverter2`. `SolRFlipper` rotates both `RightFlipper` and `RightFlipper1`. Magnet 22 is driven through `Iman.Solenoid = 22`, not a callback.

## Ball stacks, magnet and targets (lines 107-155)

```
.InitSw 9, 11, 12,13, 0, 0, 0, 0 (bsTrough; .InitKick BallRelease, 90, 6; .Balls = 3)
.initsw 0,53,54,0,0,0,0,0 (bslLock; .InitKick KickBack, 0, 55; .KickBalls=3)
.InitSaucer UpperKickBack, 14, 0, 50 (bsULock)
.InitMagnet imanT, 70 / .Solenoid = 22 (Iman)
.InitSaucer Sw16, 16, 0, 32 (bsVuk)
.InitDrop Array(Sw49,Sw50,Sw51),Array(49,50,51) (dtDrop)
```

`Drain_Hit` adds the ball to `bsTrough`; `KickBack_Hit` adds it to `bslLock`. The trough and the lock are virtual ball stacks, so switches 9, 11-13, 53 and 54 have no table object of their own. `SolKickBack` (14) fires `bslLock.ExitSol_On`. `SolAutoPlunge` (20) enables the `LaserKick` kicker for the left outlane kickback. `UpperKickBack_Hit` adds the ball to `bsULock` after 1500 ms.

## Switch handlers (lines 380-513)

- Set on Hit, cleared on UnHit: `sw14`, `sw18`, `sw19`, `sw20`, `sw21`, `sw22`, `sw40`, `sw44`, `sw46`, `sw47`, `sw48`, `sw52`, `sw56`.
- Pulsed: `sw25`-`sw29`, `sw30`-`sw32` and `sw41`-`sw43` on Hit (`vpmTimer.PulseSw`); `Sw23_Spin` and `Sw24_Spin`; `Sw38_Hit` and `Sw39_Hit` (`vpmTimer.PulseSwitch`); `Bumper1B_Hit` 35, `Bumper2B_Hit` 36, `Bumper3B_Hit` 37; `LeftSlingShot_Slingshot` 33 and `RightSlingShot_Slingshot` 34.
- `sw49_dropped`-`sw51_dropped` call `dtDrop.Hit 1`-`3`.
- `sw14_Hit` has no table object named `sw14`; the table reports 14 only through the `bsULock` saucer on `UpperKickBack`.
- The table has no handler for 10, 15, 17, 45 or 55.

## Lamp dispatch (lines 534-636)

`LampTimer_Timer` reads `Controller.ChangedLamps` and calls `nFadeL n, Lightn` for 9-39 and 41-64. Lamp 40 drives two lights: `NFadeLm 40, Light40` and `NFadeLm 40, Light40a`. Lines 569-576 comment out `nFadeL 1, Light1` through `nFadeL 8, Light8`. The table holds unbound lights `Light66` and `Light67`.
