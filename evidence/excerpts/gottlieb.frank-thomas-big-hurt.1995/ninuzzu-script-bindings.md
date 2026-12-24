# Frank Thomas Big Hurt (Gottlieb 1995) LW.vpx: controller bindings

Source: the embedded script of the retained `Frank Thomas Big Hurt (Gottlieb 1995) LW.vpx`, extracted with vpxtool as
`script.vbs` (SHA-256 `68b121c54bada7cad96c965614b72a4121112a95bdca372e3f75aadf33564b63`). It is ninuzzu's VPX recreation:
the pinned `PBA_BigHurt_004.vbs` ("VPX recreation by ninuzzu / Resources from Farsight's The Pinball Arcade") is a later
revision of the same script with the same bindings. Line numbers are the extracted file's; leading whitespace is dropped
and sound arguments are shortened to `...`.

| Line | Text |
| --- | --- |
| 51, 54 | `Const cGameName= "bighurt"` · `LoadVPM "01560000", "gts3.VBS", 3.26` |
| 98, 100 | `vpmNudge.TiltSwitch = 151` · `vpmNudge.TiltObj = Array(sw10, sw11, sw12, sw13)` |
| 116-121 | `Set bsRVUK = new cvpmSaucer` · `.InitKicker Sw21, 21, 0, 65, 1.56` |
| 124-129 | `Set bsUpSaucer = new cvpmSaucer` · `.InitKicker Sw22, 22, 190, 6, 0` |
| 132-137 | `Set bsLVUK = new cvpmSaucer` · `.InitKicker Sw110, 110, 0, 45, 1.56` |
| 140-144 | `Set dtDrop = new cvpmDropTarget` · `.InitDrop Array(sw7,sw17,sw27),Array(7,17,27)` |
| 147-154 | `Set plungerIM = New cvpmImpulseP` · `.InitImpulseP sw20, 55, 0.65` · `.Switch 20` |
| 157, 161 | `CapBall.CreateSizedBallWithMass ...` · `HomeRunRamp.collidable=0` |
| 168-171 | `SolCallback(1)  = "vpmSolSound ...` 'Left Bumper; `(2)` 'Right Bumper; `(3)` 'Left Slingshot; `(4)` 'Right Slingshot |
| 172-178 | `(5) = "AutoPlungerIM"` · `(6) = "bsRVUK.SolOut"` · `(7) = "bsLVUK.SolOut"` · `(8) = "dtDrop.SolDropUp"` · `(9) = "dtDrop.SolHit 1,"` · `(10) = "dtDrop.SolHit 2,"` · `(11) = "dtDrop.SolHit 3,"` |
| 179-183 | `(12) = "CenterRampLift"` · `(13) = "bsUpSaucer.SolOut"` · `(14) = "ShooterRampLift"` · `(16) = "TopPostMove"` · `(17) = "vpmSolGate TopGate,...` |
| 184-188 | `(18) = "setlamp 148,"` 'LeftDome (Apron); `(19) = "setlamp 149,"` 'RightDome (Apron); `(20) = "setlamp 150,"` 'HomeRun (Inserts); `(21) = "setlamp 151,"` 'GrandSlam (Inserts); `(22) = "setlamp 152,"` 'PopBumpersArea |
| 189-196 | `(25) = "GloveMotor"` · `(26) = "GIRelay"` · `(27) = ""` · `(30) = "vpmSolSound ..."` 'Knocker; `(31) = "TiltRelay"` · `(32) = "vpmNudge.SolGameOn"` |
| 198-199 | `SolCallback(sLRFlipper) = "SolRFlipper"` · `SolCallback(sLLFlipper) = "SolLFlipper"` |
| 203-204 | `SolCallback(28) = "ReleaseBall"` · `SolCallback(29) = "SolOuthole"` |
| 210-245 | `InitTrough`: balls in Slot1, Slot2, Slot3 and Drain, `Controller.Switch(14) = 1`, `(24) = 1`; `Slot1_Hit`/`_UnHit` write 14; `Drain_Hit`/`_UnHit` write 24 |
| 247-260 | `SolOuthole`: `Drain.kick 60,20`; `ReleaseBall`: `Slot1.kick 60, 9` |
| 277-287 | `CenterRampLift`: on `HomeRunRamp.collidable=1`, `CenterRamp.RotX=-8`; off collidable 0, `RotX=0` |
| 290-300 | `ShooterRampLift`: on `DiverterRamp.collidable = 0`, `ShootRamp.RotX=9`; off collidable 1, `RotX=0` |
| 303-309 | `TopPostMove`: on `DropPost.IsDropped=1:TopPost.Z=-60`; off `IsDropped=0`, `TopPost.Z=0` |
| 312-332 | `SolLFlipper` moves `LeftFlipper` and `LeftFlipper1`; `SolRFlipper` moves `RightFlipper` |
| 349-364 | `GloveMotor` starts `MoveGlove`, which swings `GloveToy.rotz` between -25 and 25 degrees and makes one `Gloves` wall collidable |
| 374-379 | `StartGameKey` writes 4, the flipper keys 82 and 83, key 33 writes 5 'Tournament, key 34 writes 6 'FrontDoor (Service) |
| 400-402 | `sw7_dropped`, `sw17_dropped`, `sw27_dropped` each `vpmTimer.PulseSw` their own number |
| 405-409 | `sw10_Hit`, `sw11_Hit`, `sw12_SlingShot`, `sw13_SlingShot` each pulse their own number |
| 410-421 | `'Left Orbit Opto` `sw80_Hit` pulses 80 · `'Right Orbit Opto` 81 · `'LeftRamp Opto` 90 · `'RightRamp Opto` 91 · `'Left ScoreBoard` 87 · `'RightScoreBoard` 97 |
| 422-433 | `sw85`, `sw86`, `sw95`, `sw96` `_Hit`/`_UnHit` write 1/0 |
| 434-441 | `'Homerun Opto (under playfield)` `sw100_Hit` pulses 100 · `'Scoop Ramp Opto` 101 · `sw105_Hit`, `sw115_Hit` pulse 105, 115 |
| 443-453 | `sw106`, `sw107`, `sw116` `_Hit`/`_UnHit` write 1/0 |
| 456-468 | `Gloves_Hit`: above Z 80 `vpmTimer.PulseSw 23`, and with `BallSpeed > 15` also `vpmTimer.PulseSw 117 'Glove all the way` |
| 474-500 | `GIRelay` (26) and `TiltRelay` (31) both set the `GI` collection's lights to 0 while on and 1 while off |
| 511 | `For i=0 To 97: Execute "Lights(" & i & ")  = Array (Light" & i & ",Light" & i & "a)": Next` |
| 517-525 | `AddBurst 42, L42` ... `47, L47` · `91, L91b` · `92, L92b` · `93, L93b` |
| 527-535 | `FadeLamp 148, F18`, `F18a`, `F18b` · `149, F19`, `F19a`, `F19b` · `150, F20 'HomeRun Insert` · `151, F21 'GrandSlam Insert` · `152, F22 'PopBumpers Insert` |
| 537-551 | `AddBurst 120, F1 'Left Ramp #1` · `121, F2` · `122, F3`, `F3a`, `F3b` · `123, F4 'Right Ramp #1` · `124, F5` · `125, F6`, `F6a`, `F6b` · `126, F7 'Left Scoop` · `127, F8`, `F8a`, `F8b`, `F8c 'Right VUK Dome` |
